"""Start/stop the localhost-bound serving container and check that a LoRA changes the output.

Stdlib + yaml only (router group). The harness speaks plain HTTP so it runs unchanged on cloud GPUs (D-05).
Only the container named in configs/serving.yaml is ever stopped. Adapters load from read-only local mounts;
runtime LoRA updating and remote resolvers are never enabled.
"""
import argparse
import datetime
import json
import os
import subprocess
import sys
import time
import urllib.request
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[3]
CONFIG = ROOT / "configs" / "serving.yaml"
ART = ROOT / "artifacts" / "spike"
RESULTS = Path(__file__).resolve().parent / "results"
PORT_MAP = "127.0.0.1:18000:8000"  # T-01-04: never 0.0.0.0. Host 8000-8002 are taken by other services.
URL = "http://127.0.0.1:18000"

CANARY_PROMPTS = (
    "The city council voted on Tuesday to approve the new zoning ordinance for the eastern district.",
    "Residents of the riverside neighbourhood were told the flood barrier would be finished by spring.",
    "A household earning the median income pays about a third of its wages in rent in this city.",
    "The committee asked the transport office to publish bus reliability figures every quarter.",
    "When two guilds disagree about a bill, the clerk records both positions before the vote.",
    "Solar panels on public buildings reduced the council's electricity costs by eleven percent last year.",
    "The petition gathered four hundred signatures from tenants of the old brick apartment blocks.",
    "A forecast is only useful if it can be checked against what actually happens a year later.",
    "The housing authority proposed raising the service charge to cover repairs to the heating plant.",
    "Citizens who live far from the centre often learn about a bill only after it has passed.",
    "The treasurer explained that the new levy would fund the library, the clinic and the pool.",
    "Wetland drainage upstream changed how often the lower fields flooded in the wet season.",
    "Each delegate may speak for two minutes before the assembly moves to a written vote.",
    "The labour office reported that part-time vacancies fell while full-time vacancies rose.",
    "Grid operators warned that the tariff change could raise winter bills for older homes.",
    "A fair process lets the people most affected by a decision question the evidence behind it.",
)


def load_config():
    cfg = yaml.safe_load(CONFIG.read_text())
    assert f"{cfg['server']['host']}:{cfg['server']['port']}:8000" == PORT_MAP
    return cfg


def _docker(*args, check=True):
    r = subprocess.run(["docker", *args], capture_output=True, text=True)
    if check and r.returncode:
        raise RuntimeError(f"docker {args[0]} failed ({r.returncode}): {r.stderr.strip()[-2000:]}")
    return r


def stop():
    name = load_config()["server"]["container_name"]
    _docker("stop", name, check=False)  # only our own container; --rm removes it


WATCHDOG = r"""
log="$4"; i=0
while docker inspect "$1" >/dev/null 2>&1; do
  a=$(awk '/^MemAvailable:/{print $2}' /proc/meminfo)
  t=$(cat /sys/class/thermal/thermal_zone*/temp | sort -n | tail -1)
  why=""
  [ "$a" -lt "$2" ] && why="MemAvailable ${a} kB below $2"
  [ "$t" -ge "$3" ] && why="temperature ${t} mC at or above $3"
  if [ -n "$why" ]; then
    docker kill "$1"; echo "$(date -Is) killed $1: $why" >> "$log"; sync "$log"; break
  fi
  if [ $((i % 5)) -eq 0 ]; then  # fsynced every 5 s so the last sample survives a hard power-off
    f=$(awk '/^MemFree:/{print $2}' /proc/meminfo)
    w=$(nvidia-smi --query-gpu=power.draw,clocks.gr --format=csv,noheader,nounits 2>/dev/null | tr -d ' ')
    echo "$(date -Is) avail_kb=$a free_kb=$f max_temp_mc=$t gpu_w=${w%,*} gpu_mhz=${w#*,}" >> "$log"; sync "$log"
  fi
  i=$((i + 1)); sleep 1
done
"""


def watchdog(name, min_available_gb, max_temp_c):
    """Detached loop that kills container `name` when host MemAvailable drops below the floor or a thermal zone
    reaches the ceiling, and exits with the container. It outlives this process, so the CLI `start` is covered too.
    Samples and kills go to bench_out/watchdog.log."""
    subprocess.Popen(["sh", "-c", WATCHDOG, "watchdog", name, str(int(min_available_gb * 1024 * 1024)),
                      str(int(max_temp_c * 1000)), str(ART / "bench_out" / "watchdog.log")],
                     start_new_session=True, stdin=subprocess.DEVNULL, stdout=subprocess.DEVNULL,
                     stderr=subprocess.DEVNULL)


def start(engine, candidate, adapters, max_lora_rank=32, max_loras=2, max_cpu_loras=4, extra=(), timeout=900):
    """adapters: {served_name: host path under artifacts/spike}. Returns the image used."""
    cfg = load_config()
    srv, image = cfg["server"], cfg["images"][engine]
    cand = next(c for c in cfg["candidates"] if c["name"] == candidate)
    models = Path(os.environ.get("AGORA_MODELS_DIR", cfg["models_dir"])).expanduser()
    (ART / "bench_out").mkdir(parents=True, exist_ok=True)  # created as the user, not as root by docker
    stop()
    if srv.get("drop_caches"):  # needs root; a privileged throwaway container stands in for sudo
        _docker("run", "--rm", "--privileged", "--entrypoint", "sh", image, "-c",
                "sync; echo 3 > /proc/sys/vm/drop_caches", check=False)
    mods = [f"{n}=/work/{Path(p).resolve().relative_to(ART)}" for n, p in adapters.items()]
    cmd = ["run", "-d", "--rm", "--name", srv["container_name"], "--device", "nvidia.com/gpu=all", "--ipc=host",
           # Unified memory: --gpu-memory-utilization does not bound host-side allocations, and the GB10 hard-crashes
           # when it runs out. Equal values give the container no swap.
           "--memory", srv["memory_limit"], "--memory-swap", srv["memory_limit"],
           "-p", PORT_MAP,
           "-e", "HF_HUB_OFFLINE=1",
           "-v", f"{models / cand['local_dir']}:/models/{cand['local_dir']}:ro",
           "-v", f"{ART}:/work:ro",
           "-v", f"{ART / 'bench_out'}:/out",
           image,
           "--model", f"/models/{cand['local_dir']}", "--served-model-name", "base",
           "--enable-lora", "--max-lora-rank", str(max_lora_rank), "--max-loras", str(max_loras),
           "--max-cpu-loras", str(max_cpu_loras),
           "--gpu-memory-utilization", str(srv["gpu_memory_utilization"]),
           "--kv-cache-memory-bytes", str(srv["kv_cache_memory_bytes"]),
           "--max-num-seqs", str(srv["max_num_seqs"]),
           *(["--quantization", srv["quantization"]] if srv.get("quantization") else []),
           "--max-model-len", str(srv["max_model_len"]),
           *cfg.get("server_flags", []), *extra]
    if mods:
        cmd += ["--lora-modules", *mods]
    _docker(*cmd)
    watchdog(srv["container_name"], srv["min_available_gb"], srv["max_temp_c"])
    last_log, deadline = "", time.time() + timeout
    while time.time() < deadline:
        logs = _docker("logs", "--tail", "40", srv["container_name"], check=False)
        if logs.returncode != 0:  # container exited and --rm removed it; keep the last log we saw
            raise RuntimeError(f"container exited before /health: {last_log}")
        last_log = (logs.stdout + logs.stderr)[-3000:]
        try:
            if urllib.request.urlopen(f"{URL}/health", timeout=5).status == 200:
                return image
        except OSError:
            pass
        time.sleep(5)
    stop()
    raise RuntimeError(f"no /health within {timeout}s: {last_log}")


def _post(path, body):
    req = urllib.request.Request(URL + path, json.dumps(body).encode(), {"Content-Type": "application/json"})
    return json.load(urllib.request.urlopen(req, timeout=600))


def prompt_logprobs(model, prompts, k=20, positions=None, full=False):
    """Gold-token log-probability at every prompt position after the first, per prompt (prompts cut to `positions`
    tokens). full=True returns {"ids", "gold", "top1"} per prompt, top1 being the served rank-1 token id."""
    out = []
    for text in prompts:
        ids = _post("/tokenize", {"model": "base", "prompt": text})["tokens"][:positions]
        r = _post("/v1/completions", {"model": model, "prompt": ids, "max_tokens": 1, "temperature": 0,
                                      "prompt_logprobs": k})
        pl = r["choices"][0]["prompt_logprobs"]
        gold = [pl[i][str(ids[i])]["logprob"] for i in range(1, len(ids))]
        top1 = [int(min(pl[i], key=lambda t: pl[i][t]["rank"])) for i in range(1, len(ids))]
        out.append({"ids": ids, "gold": gold, "top1": top1} if full else gold)
    return out


def canary(adapter, prompts=CANARY_PROMPTS, threshold=0.01):
    base, ada = prompt_logprobs("base", prompts), prompt_logprobs(adapter, prompts)
    diffs = [abs(a - b) for pb, pa in zip(base, ada) for a, b in zip(pb, pa)]
    mean = sum(diffs) / len(diffs)
    return {"mean_abs_dlogprob": mean, "passed": mean >= threshold, "positions": len(diffs)}


def smoke(candidate, adapter_dir):
    """At most two images x three launches; the first launch that reaches /health and passes the canary wins."""
    cfg = load_config()
    rec = {"engine": None, "image": None, "attempts": [], "vllm_on_gb10": False, "canary": None,
           "model_repo": None, "model_revision": None, "date": datetime.date.today().isoformat(), "escalated": False}
    cand = next(c for c in cfg["candidates"] if c["name"] == candidate)
    rec["model_repo"], rec["model_revision"] = cand["repo"], cand["revision"]
    try:
        for engine in ("vllm_primary", "vllm_fallback"):
            for flags in ([], ["--enforce-eager"], ["--max-num-seqs", "64"]):
                attempt = {"engine": engine, "flags": flags, "image": cfg["images"][engine]}
                rec["attempts"].append(attempt)
                try:
                    start(engine, candidate, {"dummy": adapter_dir}, extra=flags)
                    attempt["canary"] = canary("dummy")
                    attempt["failure"] = None if attempt["canary"]["passed"] else "canary below threshold"
                except Exception as e:  # noqa: BLE001 - the failure text is the record
                    attempt["failure"] = str(e)[-3000:]
                finally:
                    stop()
                if attempt["failure"] is None:
                    rec.update(engine=engine, image=attempt["image"], vllm_on_gb10=True, canary=attempt["canary"])
                    return rec
    finally:
        RESULTS.mkdir(exist_ok=True)
        (RESULTS / "smoke.json").write_text(json.dumps(rec, indent=2) + "\n")
    return rec


def main():
    ap = argparse.ArgumentParser()
    sub = ap.add_subparsers(dest="cmd", required=True)
    s = sub.add_parser("start")
    s.add_argument("--engine", default="vllm_primary")
    s.add_argument("--candidate", required=True)
    s.add_argument("--adapter", action="append", default=[], help="name=path under artifacts/spike")
    s.add_argument("--max-lora-rank", type=int, default=32)
    s.add_argument("--max-loras", type=int, default=2)
    s.add_argument("--max-cpu-loras", type=int, default=4)
    s.add_argument("extra", nargs="*")
    sub.add_parser("stop")
    c = sub.add_parser("canary")
    c.add_argument("adapter")
    m = sub.add_parser("smoke")
    m.add_argument("--candidate", required=True)
    m.add_argument("--adapter-dir", required=True)
    a = ap.parse_args()
    if a.cmd == "start":
        print(start(a.engine, a.candidate, dict(x.split("=", 1) for x in a.adapter), a.max_lora_rank,
                    a.max_loras, a.max_cpu_loras, a.extra))
    elif a.cmd == "stop":
        stop()
    elif a.cmd == "canary":
        print(json.dumps(canary(a.adapter)))
    else:
        print(json.dumps(smoke(a.candidate, a.adapter_dir), indent=2))
    return 0


if __name__ == "__main__":
    sys.exit(main())
