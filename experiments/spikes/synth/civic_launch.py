"""CivicReason launcher for the synthesizer candidates: one GGUF at a time on llama.cpp, served exactly as stage0 serves it.

    python -m experiments.spikes.synth.civic_launch gpt-oss-20b --tiers dilemmas --levels 4,5 --per-cell 1   # a pilot on one model
    python -m experiments.spikes.synth.civic_launch --all             # the 12 locked candidates, in order
    python -m experiments.spikes.synth.civic_launch --all --dry-run   # the plan, item counts and paths; nothing is started or written
    python -m experiments.spikes.synth.civic_launch --all --slots 8   # eight requests in flight, each slot with the whole window

The benchmark is imported from the checkout named in configs/civicreason.lock.json (`local_path`, or CIVICREASON_PATH).
The pin there is a record, not a lock: another commit or uncommitted changes are warned about and written into the result.
Server start, pacing, thermal governor, watchdog and their limits are stage0's, imported. One thing is set here: the
window, WINDOW tokens as CivicReason requires and not stage0's 65,536, or the model's own if it is trained for less.
With --slots N the server gets up to N slots of that window each and the runner keeps as many requests in flight
(measured on Muse-Glimmer-30B, results/throughput_Muse-Glimmer-30B.json: 11 tokens/s on one slot, 43 on four, 68 on
eight). N is a ceiling: every model is first loaded with one slot, and it gets only as many slots as leave FLOOR_GB
of memory available, counting each further window at what the first slot took beyond the model file.
Rows and traces go to artifacts/spike/civicreason/<model>/ (git-ignored); experiments/spikes/synth/results/civic_<model>.json
is the tracked record. Resumable: the same command carries on from the rows on record. A model the watchdog killed for
heat is cooled and resumed once on the fallback governor row, as in stage0, and keeps that row in later runs.
"""
import argparse
import hashlib
import json
import os
import subprocess
import sys
import threading
import time
from pathlib import Path

from experiments.spikes.serving.server import ART, ROOT, _docker
from experiments.spikes.synth import stage0

LOCK = ROOT / "configs" / "civicreason.lock.json"
RESULTS = stage0.HERE / "results"
LOCKED = ("Muse-Glimmer-30B", "gpt-oss-20b", "Inkling-2-Mini", "Olmo-3.1-32B-Instruct", "AI21-Jamba2-Mini", "Trinity-Mini", "Ripple-65B-Preview",
          "Falcon-H1-34B-Instruct", "Seed-OSS-36B-Instruct", "K2-Horizon-32B", "Xing4.0-29B-A4B", "Nanbeige4.3-33B")  # SELECTION.md Addendum 4, in its order
ADDED = ("Apertus-v1.5-8B", "Apertus-v1.5-70B", "Qwen4-35B-A3B")  # SELECTION.md Addendum 5 (user ruling 2026-12-18): run by name, not part of --all
WINDOW = 128000  # CivicReason's rule (SPEC, output cap): the served window holds the 64,000 cap and any prompt (user ruling 2026-12-15: 128,000, not 96,000)
COOL_S, COOL_C = 300, 56  # between models and before the fallback retry: stage0's wait before its retry
FLOOR_GB = 40  # --slots: memory to leave available once the server is loaded (the watchdog kills the server at 16; user ruling 2026-12-16: be conservative)
now = lambda: time.strftime("%Y-%m-%dT%H:%M:%S")  # the form stage0's thermal_profile and watchdog_heat_kill compare with


def checkout(lock_path=None):
    """-> (path of the CivicReason checkout, what the result records about it). Warns on stderr, never refuses, when
    the commit is not the pinned one or civicreason/ has uncommitted changes."""
    lock = json.loads(Path(lock_path or LOCK).read_text())
    path = Path(os.environ.get("CIVICREASON_PATH") or ROOT / lock["local_path"]).resolve()
    if not (path / "civicreason" / "run.py").exists():
        sys.exit(f"no CivicReason checkout at {path}: clone {lock['repository']} there, or set CIVICREASON_PATH")
    git = lambda *a: subprocess.run(["git", "-C", str(path), *a], capture_output=True, text=True).stdout.strip()
    commit = git("rev-parse", "HEAD") or None
    info = {"repository": lock["repository"], "path": os.path.relpath(path, ROOT), "commit": commit,
            "dirty": bool(git("status", "--porcelain", "--", "civicreason")) if commit else None,
            "pinned_commit": lock["commit"], "matches_pin": commit == lock["commit"]}
    if not info["matches_pin"]:
        print(f"warning: CivicReason at {path} is at commit {commit}, not the pinned {lock['commit']}; results compare only within one benchmark version", file=sys.stderr)
    if info["dirty"]:
        print(f"warning: CivicReason at {path} has uncommitted changes under civicreason/, so the commit recorded does not describe the code that runs", file=sys.stderr)
    return path, info


def window(name, items):
    """-> (the window to serve this model at, the output cap to send or None for the benchmark's own). A model trained
    for a shorter window than WINDOW is served at its own and sent a cap that leaves room for the longest prompt here,
    which CivicReason's summary then flags as a run below the benchmark cap."""
    trained = json.loads((stage0.HERE / "results" / f"stage0_{name}.json").read_text())["model_meta"]["n_ctx_train"]
    if trained >= WINDOW:
        return WINDOW, None
    # ponytail: prompt tokens taken as characters / 3 (measured 3.7 on the largest prompt); ask the server's /tokenize if a cut by the window shows up
    return trained, trained - max(len(i["prompt"]) for i in items) // 3


def avail_gb():
    return next(int(ln.split()[1]) for ln in open("/proc/meminfo") if ln.startswith("MemAvailable")) / 1e6


def start_slots(gdir, files, args, want):
    """Start the server with as many slots, up to `want`, as leave FLOOR_GB available -> (loaded, slots, what was
    measured). The model is loaded with one slot first; a further window is counted at what that slot took beyond the
    model file, which is more than it takes (the compute buffers are in it), so the choice errs towards fewer slots.
    If the load with several slots still ends under the floor, or fails, the number is halved and loaded again."""
    before = avail_gb()
    if not stage0.start(gdir, files[0], args):
        return False, 1, {"available_gb_before": round(before, 1)}
    one = avail_gb()
    file_gb = sum((gdir / f).stat().st_size for f in files if (gdir / f).exists()) / 1e9
    window = max(before - one - file_gb, 0.5)
    n = max(1, min(want, 1 + int((one - FLOOR_GB) / window)))
    mem = {"available_gb_before": round(before, 1), "available_gb_one_slot": round(one, 1), "model_file_gb": round(file_gb, 1),
           "window_gb_upper_bound": round(window, 1), "floor_gb": FLOOR_GB, "slots_asked": want, "slots_tried": []}
    ok = True
    while n > 1:
        _docker("rm", "-f", stage0.NAME, check=False)
        time.sleep(3)  # the watchdog of the container just removed sees it gone and exits
        ok = stage0.start(gdir, files[0], [*args, "-np", str(n), "-c", str(stage0.CTX * n)])
        got = avail_gb()
        mem["slots_tried"].append({"slots": n, "loaded": ok, "available_gb": round(got, 1)})
        if ok and got >= FLOOR_GB:
            break
        n //= 2
        if n == 1:  # back to the one slot that is known to fit
            _docker("rm", "-f", stage0.NAME, check=False)
            time.sleep(3)
            ok = stage0.start(gdir, files[0], args)
    return ok, n, mem


RESAMPLE = None  # --sampling-seed: same items, another sampling seed, kept in its own rows and result files


def tag(name):
    return name if RESAMPLE is None else f"{name}-s{RESAMPLE}"


def rows_file(name):
    return ART / "civicreason" / tag(name) / f"{tag(name)}.jsonl"


def _file(path):
    """A git-ignored file as the tracked result names it: path, size and sha256. None when there is no such file."""
    if not path.exists():
        return None
    with path.open("rb") as f:
        return {"path": os.path.relpath(path, ROOT), "bytes": path.stat().st_size, "sha256": hashlib.file_digest(f, "sha256").hexdigest()}


def write_result(entry, bench, opts, items, full, runs):
    """Rebuild the tracked result of one model from the rows on disk and the record of its runs."""
    from civicreason import run as cr, score, trace
    name, g = entry["base"].split("/")[1], entry["gguf"]
    out, ids = rows_file(name), {i["id"] for i in items}
    rows = {i: r for i, r in (score.load(out) if out.exists() else {}).items() if i in ids}
    done = cr.done_ids(out) & ids
    rec = {"candidate": entry["base"], "base_sha": entry["base_sha"], "gguf_repo": g["repo"], "gguf_sha": g["sha"],
           "image": stage0.IMAGE, "ctx": stage0.CTX, "server_args": g.get("server_args", []),
           "benchmark": {**bench, "spec_version": cr.CONFIG["spec_version"]}, "subset": opts,
           "items": {"benchmark": len(full), "selected": len(items), "on_record": len(done)}, "complete": len(done) == len(items),
           "wall_s": round(sum(r.get("wall_s", 0) for r in runs), 1), "watchdog_heat_kill": any(r.get("watchdog_heat_kill") for r in runs),
           "runs": runs,  # one entry per server start: governor settings used, thermal profile, heat kill. No `to`: it died with the process
           "rows": _file(out), "traces": _file(trace.path_for(out)), "summary": score.summarize(rows) if rows else None}
    RESULTS.mkdir(exist_ok=True)
    (RESULTS / f"civic_{tag(name)}.json").write_text(json.dumps(rec, indent=1, ensure_ascii=False) + "\n")


def run_model(entry, bench, opts, items, full, cool_s=0, dry=False, slots=1):
    """Run what is left of `items` on one model -> the record of this run, or None when nothing was started."""
    from civicreason import run as cr, trace
    name, g = entry["base"].split("/")[1], entry["gguf"]
    out, res = rows_file(name), RESULTS / f"civic_{tag(name)}.json"
    runs = json.loads(res.read_text())["runs"] if res.exists() else []
    left = len({i["id"] for i in items} - cr.done_ids(out))
    stage0.CTX, cap = window(name, items)  # stage0.start and write_result read it there
    gov = stage0.governor_settings()
    if any(r.get("watchdog_heat_kill") for r in runs):  # only after the watchdog killed this model's run, as in stage0
        gov = {**gov, **gov["fallback"], "fallback_after_watchdog_kill": True}
    gdir, files, args = stage0.MODELS / g["repo"].replace("/", "__"), sorted(f["name"] for f in g["files"]), g.get("server_args", [])
    print(f"{name}: {len(items)} of {len(full)} items selected, {len(items) - left} on record, {left} to send\n"
          f"  model    {gdir / files[0]}{'' if (gdir / files[0]).exists() else '  (MISSING)'}  server args {args}\n"
          f"  window   {stage0.CTX} tokens a slot, {'one slot' if slots == 1 else f'up to {slots} slots as memory allows'}, output cap {cap or cr.CONFIG['max_tokens']}{' (the model is trained for a shorter window than ' + str(WINDOW) + ')' if cap else ''}\n"
          f"  governor pause {gov['pause_c']} C, resume {gov['resume_c']} C{' (fallback after a watchdog kill)' if 'fallback_after_watchdog_kill' in gov else ''};"
          f" first wait {cool_s} s, then until under {COOL_C} C\n"
          f"  rows     {out}\n  traces   {trace.path_for(out)}\n  result   {res}", flush=True)
    if dry:
        return None
    if not left:
        write_result(entry, bench, opts, items, full, runs)  # the summary is current even if the last run died before writing it
        return None
    time.sleep(cool_s)
    while stage0.hottest() >= COOL_C:
        time.sleep(30)
    run = {"from": now(), "commit": bench["commit"], "dirty": bench["dirty"], "governor": gov, "to_send": left, "ctx": stage0.CTX,
           "max_tokens": cap or cr.CONFIG["max_tokens"]}
    runs.append(run)
    write_result(entry, bench, opts, items, full, runs)
    (ART / "logs").mkdir(parents=True, exist_ok=True)
    events, stop, t0 = [], threading.Event(), time.time()
    try:
        run["image_digest"] = _docker("image", "inspect", stage0.IMAGE, "--format", "{{index .RepoDigests 0}}", check=False).stdout.strip()
        if slots > 1:  # llama.cpp divides -c among its -np slots, so every slot gets the whole window; later flags win over stage0's own
            run["load"], slots, run["memory"] = start_slots(gdir, files, args, slots)
            print(f"  slots    {slots} of {run['memory'].get('slots_asked', slots)} asked; memory {run['memory']}", flush=True)
        else:
            run["load"] = stage0.start(gdir, files[0], args)
        run["slots"] = slots
        if run["load"]:
            threading.Thread(target=stage0.governor, args=(gov, events, stop), daemon=True).start()
            run["sent"] = cr.run(items, stage0.URL + "/v1", name, out, before=stage0.pace, **({"extra": x} if (x := {**({"max_tokens": cap} if cap else {}), **({} if RESAMPLE is None else {"seed": RESAMPLE})}) else {}),
                                 **({"concurrency": slots} if slots > 1 else {}))
            stage0.pace("end")  # a kill during the last request must also be recorded as one
    except RuntimeError as e:
        run["aborted"] = str(e)
    finally:  # the same teardown as stage0.run
        stop.set()
        time.sleep(2)  # let the governor unpause before the container is stopped
        logs = _docker("logs", stage0.NAME, check=False)
        with (ART / "logs" / f"civic_llama_{name}.log").open("a") as f:
            f.write(logs.stdout + logs.stderr)
        _docker("stop", stage0.NAME, check=False)
        _docker("rm", "-f", stage0.NAME, check=False)
        run.update({"to": now(), "wall_s": round(time.time() - t0, 1), "thermal_pauses": len(events),
                    "thermal": stage0.thermal_profile(run["from"], now()), "watchdog_heat_kill": stage0.watchdog_heat_kill(run["from"])})
        write_result(entry, bench, opts, items, full, runs)
    return run


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("models", nargs="*", help="candidate short names, run in the order given")
    ap.add_argument("--all", action="store_true", help="the 12 locked candidates, in the order of SELECTION.md Addendum 4")
    ap.add_argument("--dry-run", action="store_true", help="print the plan, item counts and paths; start nothing, send nothing, write nothing")
    ap.add_argument("--tiers", help="comma-separated tiers, as civicreason.run takes them")
    ap.add_argument("--modules", help="comma-separated modules or question types")
    ap.add_argument("--levels", help="comma-separated levels")
    ap.add_argument("--per-cell", type=int, metavar="N", help="at most N scenarios per module and level")
    ap.add_argument("--slots", type=int, default=1, metavar="N", help="server slots, each with the whole window, and requests in flight at once (default 1)")
    ap.add_argument("--sampling-seed", type=int, metavar="N", help="send N as the sampling seed for every item, not the item's own; rows and result go to <name>-sN")
    args = ap.parse_args(argv)
    global RESAMPLE
    RESAMPLE = args.sampling_seed
    names = list(LOCKED) if args.all else args.models
    if args.slots < 1:
        ap.error("--slots is 1 or more")
    if not names or set(names) - set(LOCKED) - set(ADDED):
        ap.error(f"name one or more of the locked candidates, or --all: {', '.join(LOCKED)}")
    path, bench = checkout()
    sys.path.insert(0, str(path))
    from civicreason import run as cr, score

    part = lambda text: text.split(",") if text else None
    opts = {"tiers": part(args.tiers), "modules": part(args.modules), "levels": [int(x) for x in part(args.levels) or []] or None, "per_cell": args.per_cell}
    full = cr.build_items()
    items = cr.subset(full, **opts)
    if not items:
        ap.error("the subset options leave no items to run")
    manifest = {e["base"].split("/")[1]: e for e in json.loads((stage0.HERE / "gguf_manifest.json").read_text())}
    for name in names:  # rows of another benchmark version would be skipped as done and scored as if they were this one's
        rows = score.load(rows_file(name)) if rows_file(name).exists() else {}
        stale = [i["id"] for i in items if i["id"] in rows and rows[i["id"]].get("prompt_sha256") != hashlib.sha256(i["prompt"].encode()).hexdigest()]
        if stale:
            sys.exit(f"{name}: {len(stale)} rows in {rows_file(name)} were written for other prompts (another benchmark version), first {stale[0]}. "
                     f"Move that directory and {RESULTS / f'civic_{tag(name)}.json'} aside to run this model afresh.")
    print(f"CivicReason {bench['path']} at {bench['commit']}{' with uncommitted changes' if bench['dirty'] else ''}; subset {opts}; {len(names)} model(s)", flush=True)
    started = 0
    for name in names:
        run = run_model(manifest[name], bench, opts, items, full, COOL_S if started else 0, args.dry_run, args.slots)
        if run and run["watchdog_heat_kill"] and "fallback_after_watchdog_kill" not in run["governor"]:
            print("watchdog kill", name, "peak", run["thermal"].get("peak_c"), "-> cool down and resume on the fallback governor", flush=True)
            run = run_model(manifest[name], bench, opts, items, full, COOL_S, slots=args.slots)  # its record now has the kill, so it takes the fallback row
        if run:
            started += 1
            print("civic", name, {k: run.get(k) for k in ("sent", "wall_s", "thermal_pauses", "watchdog_heat_kill", "aborted")}, flush=True)
    if args.dry_run:
        return
    left = {name: n for name in names if (n := len({i["id"] for i in items} - cr.done_ids(rows_file(name))))}
    print("all selected items are on record" if not left else f"items still to run (same command resumes): {left}", flush=True)
    sys.exit(1 if left else 0)


if __name__ == "__main__":
    main(sys.argv[1:])
