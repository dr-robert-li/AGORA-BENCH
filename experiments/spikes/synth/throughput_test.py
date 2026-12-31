"""Throughput test on one synthesizer candidate: parallel slots and n-gram speculative decoding against its one-slot run.

    python -m experiments.spikes.synth.throughput_test Muse-Glimmer-30B            # the three first arms
    python -m experiments.spikes.synth.throughput_test Muse-Glimmer-30B np8 np16   # further arms, added to the result
    python -m experiments.spikes.synth.throughput_test Muse-Glimmer-30B np1_text np1_ngram_text   # does speculation change the reply?
    python -m experiments.spikes.synth.throughput_test Ripple-65B-Preview fit8     # up to eight slots as memory allows
    python -m experiments.spikes.synth.throughput_test --demo

Each arm serves the model as civic_launch does (stage0.start, governor, watchdog, the full window for every slot),
keeps every slot busy for SECONDS with CivicReason items not yet on record, then cuts the requests. The replies are
discarded: nothing is written to the model's rows, only token counts and timings are kept. The baseline is read from
the server log of the model's own one-slot run. Result: results/throughput_<model>.json, rewritten after every arm.
An arm whose name ends in _text sends the first item alone, capped at TEXT_TOKENS, and keeps the reply text under
artifacts/spike/throughput_text/ (git-ignored; the result has its size, hash and share of repeated text), so that
the same request with and without speculation can be laid side by side.
"""
import hashlib
import json
import re
import sys
import threading
import time
import urllib.request

from experiments.spikes.serving.server import ART, _docker
from experiments.spikes.synth import civic_launch as cl, stage0

SECONDS = 360
TEXT_TOKENS, TEXT_SECONDS = 6000, 1200
ARMS = {"np1_ngram": (1, ["--spec-type", "ngram-mod"]), "np4": (4, []), "np4_ngram": (4, ["--spec-type", "ngram-mod"]), "np8": (8, []), "np16": (16, []),
        "np1_text": (1, []), "np1_ngram_text": (1, ["--spec-type", "ngram-mod"]),
        "fit8": (8, [])}  # up to eight slots as memory allows, chosen as the candidate run chooses them (civic_launch.start_slots)
FIRST = ("np1_ngram", "np4", "np4_ngram")
KEEP = re.compile(r"n_slots|n_ctx_slot|statistics|acceptance|speculative|spec[_ ]|error|failed", re.I)


def avail_gb():
    return round(next(int(ln.split()[1]) for ln in open("/proc/meminfo") if ln.startswith("MemAvailable")) / 1e6, 1)


def tokens(rec):
    """Tokens one request generated: the server's own count when it sent one, else the usage block, else the chunks."""
    return (rec.get("timings") or {}).get("predicted_n") or (rec.get("usage") or {}).get("completion_tokens") or rec["chunks"]


def repeated(text, n=100):
    """Share of the text's consecutive n-character pieces that already stand somewhere before them: near 0 for
    ordinary prose, near 1 for a reply stuck in a loop."""
    pieces = [i for i in range(n, len(text) - n, n)]
    return round(sum(text[i:i + n] in text[:i] for i in pieces) / len(pieces), 3) if pieces else 0.0


def stream(body, deadline, rec):
    req = urllib.request.Request(stage0.URL + "/v1/chat/completions", json.dumps(body).encode(), {"Content-Type": "application/json"})
    with urllib.request.urlopen(req, timeout=300) as resp:  # leaving the block closes the socket, which cancels the task
        for raw in resp:
            line = raw.decode("utf-8", "replace").strip()
            if line.startswith("data:") and line[5:].strip() != "[DONE]":
                chunk = json.loads(line[5:])
                rec["chunks"] += 1
                rec.update({k: chunk[k] for k in ("timings", "usage") if chunk.get(k)})
                rec.update({"finish_reason": c["finish_reason"] for c in chunk.get("choices") or [] if c.get("finish_reason")})
                if "text" in rec:
                    rec["text"] += [(c.get("delta") or {}).get(k) or "" for c in chunk.get("choices") or [] for k in ("reasoning_content", "content")]
            if time.time() >= deadline:
                break


def worker(queue, lock, name, cap, t0, deadline, out, keep=None):
    from civicreason import run as cr
    while time.time() < deadline:
        with lock:
            if not queue:
                return
            it = queue.pop(0)
        rec = {"id": it["id"], "start_s": round(time.time() - t0, 1), "chunks": 0, **({"text": []} if keep else {})}
        out.append(rec)
        try:  # the body civicreason.run sends, plus the server's running token count in every chunk
            stream({**cr.request_body(it, name), "stream": True, "stream_options": {"include_usage": True},
                    **({"max_tokens": cap} if cap else {}), "timings_per_token": True}, deadline, rec)
        except Exception as e:  # a dropped connection (the watchdog killed the server) ends this slot, on record
            rec["error"] = repr(e)[:200]
        rec.update({"end_s": round(time.time() - t0, 1), "tokens": tokens(rec)})
        if keep:
            text = "".join(rec["text"])
            keep.parent.mkdir(parents=True, exist_ok=True)
            keep.write_text(text)
            rec["text"] = {"file": str(keep.relative_to(ART.parent.parent)), "chars": len(text), "sha256": hashlib.sha256(text.encode()).hexdigest(),
                           "repeated_share": repeated(text)}
        if "error" in rec:
            return


def arm(label, name, entry, items, ctx, cap):
    slots, spec = ARMS[label]
    g = entry["gguf"]
    gdir, first = stage0.MODELS / g["repo"].replace("/", "__"), sorted(f["name"] for f in g["files"])[0]
    extra = [*g.get("server_args", []), "-np", str(slots), "-c", str(ctx * slots), *spec]  # later flags win over stage0's own
    while stage0.hottest() >= cl.COOL_C:  # every arm starts as cool as a model in the candidate run does
        time.sleep(30)
    stage0.CTX = ctx
    rec = {"arm": label, "slots": slots, "server_args": extra, "avail_gb_before": avail_gb(), "requests": []}
    events, stop, t0 = [], threading.Event(), time.time()
    try:
        if label == "fit8":
            rec["load"], slots, rec["memory"] = cl.start_slots(gdir, sorted(f["name"] for f in g["files"]), g.get("server_args", []), slots)
            rec.update({"slots": slots, "server_args": [*g.get("server_args", []), "-np", str(slots), "-c", str(ctx * slots)]})
        else:
            rec["load"] = stage0.start(gdir, first, extra)
        if rec["load"]:
            rec.update({"avail_gb_loaded": avail_gb(), "from": cl.now()})
            threading.Thread(target=stage0.governor, args=(stage0.governor_settings(), events, stop), daemon=True).start()
            keep = ART / "throughput_text" / f"{name}_{label}.txt" if label.endswith("_text") else None
            queue, lock, t0 = list(items[:1] if keep else items), threading.Lock(), time.time()
            threads = [threading.Thread(target=worker, args=(queue, lock, name, TEXT_TOKENS if keep else cap, t0, t0 + (TEXT_SECONDS if keep else SECONDS),
                                                             rec["requests"], keep)) for _ in range(slots)]
            for t in threads:
                t.start()
            for t in threads:
                t.join()
            rec.update({"wall_s": round(time.time() - t0, 1), "avail_gb_end": avail_gb()})
    finally:  # the same teardown as civic_launch
        stop.set()
        time.sleep(2)
        logs = _docker("logs", stage0.NAME, check=False)
        text = logs.stdout + logs.stderr
        (ART / "logs" / f"throughput_llama_{name}_{label}.log").write_text(text)
        _docker("stop", stage0.NAME, check=False)
        _docker("rm", "-f", stage0.NAME, check=False)
        rec["server_log"] = [ln[-260:] for ln in text.splitlines() if KEEP.search(ln)][-40:]
        if "from" in rec:
            total = sum(r.get("tokens", 0) for r in rec["requests"])
            rec.update({"tokens": total, "tokens_per_s": round(total / max(rec.get("wall_s") or time.time() - t0, 1), 2),
                        "thermal_pauses": len(events), "thermal": stage0.thermal_profile(rec["from"], cl.now()),
                        "watchdog_heat_kill": stage0.watchdog_heat_kill(rec["from"])})
    return rec


def baseline(name):
    """The one-slot figures of the model's own candidate run, from the server log civic_launch saved."""
    log = ART / "logs" / f"civic_llama_{name}.log"
    runs = re.findall(r"\| +eval time = +([\d.]+) ms / +(\d+) tokens", log.read_text()) if log.exists() else []
    ms, n = sum(float(a) for a, _ in runs), sum(int(b) for _, b in runs)
    return {"source": str(log.relative_to(ART.parent.parent)), "requests": len(runs), "tokens": n,
            "tokens_per_s": round(n / ms * 1000, 2) if ms else None, "note": "server eval time of finished requests; thermal pauses included"}


def main(name, labels=()):
    path, bench = cl.checkout()
    sys.path.insert(0, str(path))
    from civicreason import run as cr
    entry = {e["base"].split("/")[1]: e for e in json.loads((stage0.HERE / "gguf_manifest.json").read_text())}[name]
    selected = cr.subset(cr.build_items(), levels=[1, 2, 3, 4, 5], per_cell=1)  # the candidate run's subset
    ctx, cap = cl.window(name, selected)
    done = cr.done_ids(cl.rows_file(name)) if cl.rows_file(name).exists() else set()
    items = [i for i in selected if i["id"] not in done][:32]
    out = cl.RESULTS / f"throughput_{name}.json"
    rec = {"candidate": entry["base"], "image": stage0.IMAGE, "benchmark": bench, "window_per_slot": ctx, "seconds_per_arm": SECONDS,
           "governor": {k: stage0.governor_settings()[k] for k in ("pause_c", "resume_c", "poll_s")},
           "items": [i["id"] for i in items], "baseline_np1": baseline(name), "arms": []}
    if labels and out.exists():  # further arms go into the result the first ones wrote
        rec = json.loads(out.read_text())
    print(f"{name}: window {ctx} per slot, {len(items)} items queued from {items[0]['id']}; baseline {rec['baseline_np1']}", flush=True)
    for label in labels or FIRST:
        rec["arms"].append(arm(label, name, entry, items, ctx, cap))
        out.write_text(json.dumps(rec, indent=1, ensure_ascii=False) + "\n")
        print("arm", label, {k: rec["arms"][-1].get(k) for k in ("load", "tokens", "wall_s", "tokens_per_s", "thermal_pauses", "watchdog_heat_kill",
                                                               "avail_gb_loaded")}, flush=True)
    print("throughput test done", flush=True)


def demo():
    assert tokens({"timings": {"predicted_n": 7}, "usage": {"completion_tokens": 5}, "chunks": 9}) == 7
    assert tokens({"usage": {"completion_tokens": 5}, "chunks": 9}) == 5
    assert tokens({"chunks": 9}) == 9
    assert repeated("abcdefghij" * 50, 10) == 1.0 and repeated(" ".join(map(str, range(400))), 50) == 0.0 and repeated("short") == 0.0
    print("ok")


if __name__ == "__main__":
    demo() if sys.argv[1:] == ["--demo"] else main(sys.argv[1], sys.argv[2:])
