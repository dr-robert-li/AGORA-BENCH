"""Stage 0 launcher for synthesizer candidates: loads each GGUF on llama.cpp, then runs the standalone checks.py.

One model at a time in our own container (agora-llama, localhost only), under the same watchdog as the vLLM server.
The checks themselves (checks.py, checks_config.json) need none of this file. Usage: python -m experiments.spikes.synth.stage0 <candidate short name>... | all
"""
import json
import os
import re
import sys
import threading
import time
import urllib.request
from pathlib import Path

from experiments.spikes.serving.server import ART, _docker, watchdog
from experiments.spikes.synth import checks

HERE = Path(__file__).resolve().parent
IMAGE = "ghcr.io/ggml-org/llama.cpp:server-cuda13-b13186"
NAME, URL = "agora-llama", "http://127.0.0.1:18001"  # T-01-04: never 0.0.0.0 on the host
CTX = 65536           # the entry floor; every candidate is loaded at the same window
MODELS = Path.home() / "models" / "synth"
MIN_AVAILABLE_GB, MAX_TEMP_C, MEMORY_LIMIT = 16, 95, "90g"  # same guards as configs/serving.yaml


def start(gguf_dir, first_file, extra=()):
    _docker("stop", NAME, check=False)  # only our own container
    _docker("run", "--rm", "--privileged", "--entrypoint", "sh", IMAGE, "-c", "sync; echo 3 > /proc/sys/vm/drop_caches", check=False)
    (ART / "bench_out").mkdir(parents=True, exist_ok=True)
    _docker("run", "-d", "--name", NAME, "--device", "nvidia.com/gpu=all", "--memory", MEMORY_LIMIT, "--memory-swap", MEMORY_LIMIT,
            "-p", "127.0.0.1:18001:8080", "-v", f"{gguf_dir}:/models:ro", IMAGE,
            "-m", f"/models/{first_file}", "-c", str(CTX), "-ngl", "999", "-np", "1", "--jinja", "--no-webui",
            "-t", "4", "-tb", "4",  # all layers are on the GPU; idle CPU threads only add heat
            "--host", "0.0.0.0", "--port", "8080", *extra)
    watchdog(NAME, MIN_AVAILABLE_GB, MAX_TEMP_C)
    deadline = time.time() + 1500
    while time.time() < deadline:
        if _docker("inspect", "-f", "{{.State.Running}}", NAME, check=False).stdout.strip() != "true":
            return False
        try:
            if urllib.request.urlopen(URL + "/health", timeout=5).status == 200:
                return True
        except OSError:
            pass
        time.sleep(5)
    return False


def pace(name):
    """Called before every request: stop the run if the container is gone (the watchdog kills it at 95 C).
    Heat is handled by the governor, not by waiting here."""
    if _docker("inspect", "-f", "{{.State.Running}}", NAME, check=False).stdout.strip() != "true":
        raise RuntimeError(f"server container stopped before '{name}' (see bench_out/watchdog.log)")


def governor_settings():
    g = json.loads((HERE / "governor.json").read_text())
    for x in (g, g["fallback"]):
        assert x["pause_c"] <= 90 and 60 <= x["resume_c"] <= x["pause_c"] - 5 and x["pause_c"] <= MAX_TEMP_C - 5, g
    return g


def hottest():
    return max(int(p.read_text()) for p in Path("/sys/class/thermal").glob("thermal_zone*/temp")) / 1000


def thermal_profile(t0, t1):
    """The model's thermal profile from the governor's samples between two local ISO times (to the second)."""
    peaks, paused = [], 0
    for ln in open(ART / "bench_out" / "governor.log"):
        m = re.search(r"zones_c=\[([^\]]+)\].* paused=(\d)", ln)
        if m and t0 <= ln[:19] <= t1:
            peaks.append(max(map(float, m.group(1).split(","))))
            paused += int(m.group(2))
    if not peaks:
        return {"from": t0, "to": t1, "samples": 0}
    q = sorted(peaks)
    return {"from": t0, "to": t1, "samples": len(q), "peak_c": q[-1], "median_c": q[len(q) // 2], "p99_c": q[int(len(q) * 0.99)],
            "share_paused": round(paused / len(q), 3), **{f"samples_at_or_above_{c}": sum(x >= c for x in q) for c in (85, 88, 90, 93)}}


def watchdog_heat_kill(t0):
    """True if the watchdog killed our container for temperature since t0."""
    f = ART / "bench_out" / "watchdog.log"
    return f.exists() and any(ln[:19] >= t0 and NAME in ln and "temperature" in ln for ln in f.read_text().splitlines())


def governor(g, events, stop):
    """Thermal duty cycle, inside the watchdog's 95 C kill: freeze the container (docker pause) at pause_c and resume
    it at resume_c. 2026-12-12: prefill of a long prompt draws about 70 W and goes from 56 C to 95 C in about 22 s, so
    no long request can finish without pauses. Every sample (all zones, free memory) is fsynced to
    bench_out/governor.log so an unlogged power-off leaves its last readings. Speed figures include the paused time."""
    paused = False
    with open(ART / "bench_out" / "governor.log", "a") as log:
        while not stop.is_set():
            zones = sorted(int(p.read_text()) // 100 / 10 for p in Path("/sys/class/thermal").glob("thermal_zone*/temp"))
            t = zones[-1]
            if not paused and t >= g["pause_c"]:
                paused = _docker("pause", NAME, check=False).returncode == 0
                events.append({"at": time.strftime("%H:%M:%S"), "paused_at_c": t})
            elif paused and t <= g["resume_c"]:
                _docker("unpause", NAME, check=False)
                paused = False
                events[-1]["resumed"] = time.strftime("%H:%M:%S")
            avail = next(ln.split()[1] for ln in open("/proc/meminfo") if ln.startswith("MemAvailable"))
            log.write(f"{time.strftime('%Y-%m-%dT%H:%M:%S')} zones_c={zones} avail_kb={avail} paused={int(paused)}\n")
            log.flush()
            os.fsync(log.fileno())
            stop.wait(g["poll_s"])
    if paused:
        _docker("unpause", NAME, check=False)


def load_facts(log):
    """Lines of the load log worth keeping: architecture, trained context, template, KV size, offload, errors."""
    keep = re.compile(r"general\.architecture|n_ctx_train|n_ctx_seq|n_ctx +=|chat template|thinking|KV self size|offloaded|"
                      r"model size|model params|file type|error|failed|unknown|unsupported|build:|version", re.I)
    return [ln[-300:] for ln in log.splitlines() if keep.search(ln)][:60]


def run(entry, fallback=False):
    cfg = json.loads(checks.DEFAULT_CONFIG.read_text())
    g = entry["gguf"]
    name = entry["base"].split("/")[1]
    gdir = MODELS / g["repo"].replace("/", "__")
    files = sorted(f["name"] for f in g["files"])
    rec = {"candidate": entry["base"], "base_sha": entry["base_sha"], "gguf_repo": g["repo"], "gguf_sha": g["sha"], "files": files,
           "image": IMAGE, "image_digest": _docker("image", "inspect", IMAGE, "--format", "{{index .RepoDigests 0}}").stdout.strip(),
           "ctx": CTX, "config": cfg, "date": time.strftime("%Y-%m-%d %H:%M"), "checks": {}}
    c = rec["checks"]
    rec["governor"], rec["thermal_pauses"], stop = governor_settings(), [], threading.Event()
    if fallback:  # only after the watchdog killed this model's run on the normal setting
        rec["governor"] = {**rec["governor"], **rec["governor"]["fallback"], "fallback_after_watchdog_kill": True}
    t0 = time.strftime("%Y-%m-%dT%H:%M:%S")
    try:
        rec["server_args"] = g.get("server_args", [])  # per-model launcher flags from the manifest, recorded
        ok = start(gdir, files[0], rec["server_args"])
        log = _docker("logs", NAME, check=False)
        rec["load_log"] = load_facts(log.stdout + log.stderr)
        c["load"] = {"pass": ok}
        if not ok:
            rec["load_log_tail"] = (log.stdout + log.stderr)[-3000:]
            return rec
        props = json.load(urllib.request.urlopen(URL + "/props", timeout=30))
        rec["chat_template_head"] = (props.get("chat_template") or "")[:400]
        models = json.load(urllib.request.urlopen(URL + "/v1/models", timeout=30))  # trained context, parameter count, size
        rec["model_meta"] = (models.get("data") or [{}])[0].get("meta")

        threading.Thread(target=governor, args=(rec["governor"], rec["thermal_pauses"], stop), daemon=True).start()
        checks.run(URL, cfg, before=pace, out=c)
        pace("end")  # a kill during the last request must also abort
        smi = _docker("exec", NAME, "nvidia-smi", "--query-gpu=memory.used,clocks.gr", "--format=csv,noheader", check=False).stdout.strip()
        rec["gpu_at_end"] = smi
    except RuntimeError as e:
        rec["aborted"] = str(e)
    finally:
        stop.set()
        time.sleep(2)  # let the governor unpause before the container is stopped
        full = _docker("logs", NAME, check=False)
        (ART / "logs" / f"llama_{name}.log").write_text(full.stdout + full.stderr)
        rec.setdefault("load_log", load_facts(full.stdout + full.stderr))
        _docker("stop", NAME, check=False)
        _docker("rm", "-f", NAME, check=False)
        rec["thermal"] = thermal_profile(t0, time.strftime("%Y-%m-%dT%H:%M:%S"))
        rec["watchdog_heat_kill"] = watchdog_heat_kill(t0)
        (HERE / "results").mkdir(exist_ok=True)
        (HERE / "results" / f"stage0_{name}.json").write_text(json.dumps(rec, indent=1, ensure_ascii=False) + "\n")
    return rec


if __name__ == "__main__":
    manifest = json.loads((HERE / "gguf_manifest.json").read_text())
    for e in manifest:
        short = e["base"].split("/")[1]
        if "all" in sys.argv[1:] or short in sys.argv[1:]:
            rec = run(e)
            if rec.get("watchdog_heat_kill") and not rec["governor"].get("fallback_after_watchdog_kill"):
                res = HERE / "results" / f"stage0_{short}.json"  # keep the killed run, then retry this model only on the fallback
                res.rename(res.with_name(f"watchdog_killed_{short}.json"))
                print("watchdog kill", short, "peak", rec["thermal"].get("peak_c"), "-> retry on fallback governor", flush=True)
                time.sleep(300)
                while hottest() >= 56:
                    time.sleep(30)
                rec = run(e, fallback=True)
            ch = rec["checks"]
            print("stage0", short, checks.summary(ch), f"{len(rec['thermal_pauses'])} thermal pauses", rec.get("aborted", ""), flush=True)
