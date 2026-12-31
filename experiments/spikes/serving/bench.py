"""SPIKE-01 harness: persona prompts, `vllm bench serve` at fixed concurrency, GPU-hours per run, D-07 ranking.

Stdlib + numpy + yaml. Runs the benchmark inside the container that server.start launched, so the same
harness works on the GB10 and on cloud GPUs (D-05). Every GB10 figure it writes is provisional (D-18).
Run as `uv run python -m experiments.spikes.serving.bench <cmd>`.
"""
import argparse
import datetime
import json
import re
import subprocess
import sys
import time
from collections import Counter
from pathlib import Path

import numpy as np
import yaml

from experiments.spikes.serving import server

ART, RESULTS, CONFIG = server.ART, server.RESULTS, server.CONFIG
BANDWIDTH = 273e9  # GB10 memory bandwidth, bytes/s (NVIDIA DGX Spark hardware page)
WORDS_PER_TOKEN = 0.79  # calibrated once against the Ministral tokenizer (0.62 gave 1566 tokens); the measured mean is recorded per run

ZONES = ["riverside", "old town", "eastern district", "harbour", "northgate", "hill farms", "market quarter", "canal side"]
SECTORS = ["transport", "housing", "health", "retail", "farming", "energy", "education", "construction"]
TENURES = ["has rented for three years", "has owned the home for twenty years", "lodges with relatives",
           "moved here last spring", "was born in the zone", "commutes across two zones"]
BILLS = ["a levy on short-term lettings", "a new bus corridor through the zone", "a drainage works contract",
         "a rise in the heating service charge", "a ban on night deliveries", "a subsidy for solar roofs",
         "a rezoning of the market quarter", "a clinic opening-hours reform"]
MEASURES = ["rent", "bus wait time", "flood days", "vacancy", "grain price", "clinic queue", "noise complaints", "energy bills"]


def prompts(seed, n, in_tokens, path=ART / "prompts.jsonl"):
    """n deterministic persona prompts of about in_tokens tokens, one JSON object {"prompt": ...} per line."""
    rng = np.random.default_rng(np.random.SeedSequence([seed, 3]))
    pick = lambda xs: xs[rng.integers(len(xs))]  # noqa: E731
    target = int(in_tokens * WORDS_PER_TOKEN)
    Path(path).parent.mkdir(parents=True, exist_ok=True)
    with open(path, "w") as f:
        for i in range(n):
            text = (f"You are a resident of the {pick(ZONES)} zone who works in {pick(SECTORS)} and {pick(TENURES)}. "
                    f"Bill {i} proposes {pick(BILLS)}. Screen it for risks to people like you and answer in "
                    f"three short paragraphs.\nBackground notes:\n")
            while len(text.split()) < target:  # unique filler per prompt, so prefix caching cannot hide prefill
                text += (f"The {pick(SECTORS)} office in the {pick(ZONES)} zone noted that {pick(MEASURES)} changed by "
                         f"{rng.integers(1, 40)} percent over {rng.integers(2, 30)} months. ")
            f.write(json.dumps({"prompt": text}) + "\n")
    return Path(path)


def bench(candidate, adapter_names, concurrency, num_prompts, out_name, in_tokens, out_tokens):
    """Run `vllm bench serve` inside the running container and return its saved result dict."""
    cfg = server.load_config()
    cand = next(c for c in cfg["candidates"] if c["name"] == candidate)
    cmd = ["exec", cfg["server"]["container_name"], "vllm", "bench", "serve", "--backend", "vllm",
           "--host", "127.0.0.1", "--port", "8000", "--model", "base",
           "--tokenizer", f"/models/{cand['local_dir']}", "--tokenizer-mode", "hf",
           # ponytail: the pinned image's custom dataset needs pandas (not installed), and sharegpt drops prompts over
           # 1024 tokens, so the run uses random token prompts of the assumed length. prompts() is kept for a loader
           # that can read persona text (cloud re-run).
           "--dataset-name", "random", "--random-input-len", str(in_tokens), "--random-output-len", str(out_tokens),
           "--random-range-ratio", "0",
           "--ignore-eos", "--num-prompts", str(num_prompts), "--max-concurrency", str(concurrency),
           "--percentile-metrics", "e2el,ttft", "--metric-percentiles", "50,95",
           "--save-result", "--result-dir", "/out", "--result-filename", f"{out_name}.json", "--seed", "0"]
    if adapter_names:
        cmd += ["--lora-modules", *adapter_names, "--lora-assignment", "round-robin"]
    r = subprocess.run(["docker", *cmd], capture_output=True, text=True)
    if r.returncode:
        raise RuntimeError(f"vllm bench serve failed ({r.returncode}): {(r.stdout + r.stderr)[-3000:]}")
    return json.loads((ART / "bench_out" / f"{out_name}.json").read_text())


def _host_low_point(t0, t1=float("inf")):
    """Lowest MemAvailable, highest temperature and GPU clock in the watchdog samples from t0 to t1, and any kill line."""
    rows, killed = [], None
    for line in (ART / "bench_out" / "watchdog.log").read_text().splitlines():
        ts, _, rest = line.partition(" ")
        if not t0 <= datetime.datetime.fromisoformat(ts).timestamp() <= t1:
            continue
        if rest.startswith("killed"):
            killed = line
        else:
            rows.append(dict(kv.split("=") for kv in rest.split()))
    num = lambda k, f: f(float(r[k]) for r in rows if r.get(k)) if rows else None  # noqa: E731
    return {"min_mem_available_gb": num("avail_kb", min) and num("avail_kb", min) / 2**20,
            "max_temp_c": num("max_temp_mc", max) and num("max_temp_mc", max) / 1000,
            "max_gpu_mhz": num("gpu_mhz", max), "watchdog_kill": killed}


def spike02(candidate, adapters_dir, mode, max_loras):
    """One SPIKE-02 run. Every adapter under adapters_dir is served at --max-lora-rank 8 with --max-cpu-loras 512;
    `distinct` round-robins the requests over all of them, `shared` over the first 8. Two short passes over the benched
    adapters come first (cold load/swap cost), then the SPIKE-01 workload. The record, or the failure text, is merged
    into results/spike02.json under (mode, max_loras)."""
    cfg = server.load_config()
    a, name = cfg["assumptions"], cfg["server"]["container_name"]
    adapters = {d.name: d for d in sorted(Path(adapters_dir).iterdir()) if d.is_dir()}
    names = list(adapters) if mode == "distinct" else list(adapters)[:8]
    key = f"{mode}_{max_loras}"
    rec = {"mode": mode, "max_loras": max_loras, "max_lora_rank": 8, "max_cpu_loras": 512,
           "adapters_served": len(adapters), "adapters_benched": len(names), "concurrency": 500, "num_prompts": 2000,
           "failed": False, "started": datetime.datetime.now().astimezone().isoformat(timespec="seconds")}
    t0 = time.time()
    try:
        server.start("vllm_primary", candidate, adapters, 8, max_loras, 512, timeout=1800)
        rec["startup_s"] = round(time.time() - t0, 1)
        # ponytail: the cold cost is two short passes (256 tokens in, 16 out, concurrency 64), not a second full bench
        passes = [bench(candidate, names, 64, 500, f"spike02_{key}_pass{i}", 256, 16) for i in (1, 2)]
        rec["passes"] = [{"request_throughput": r["request_throughput"], "duration_s": r["duration"],
                          "completed": r["completed"], "failed": r["failed"]} for r in passes]
        rec["cold_cost_s_per_request"] = (passes[0]["duration"] - passes[1]["duration"]) / 500
        raw = bench(candidate, names, 500, 2000, f"spike02_{key}", a["prefill_tokens_per_call"], a["decode_tokens_per_call"])
        rec.update(completed=raw["completed"], failed_requests=raw["failed"], duration_s=raw["duration"],
                   request_throughput=raw["request_throughput"], output_tok_s=raw["output_throughput"],
                   e2el_p50_ms=raw["p50_e2el_ms"], e2el_p95_ms=raw["p95_e2el_ms"],
                   gpu_hours_per_run={f"guild_size_{g}": round(gpu_hours(dict(raw, n_gpus=1), a, g), 2)
                                      for g in a["guild_size_sensitivity"]})
        rec["container_memory"] = subprocess.run(["docker", "stats", "--no-stream", "--format", "{{.MemUsage}}", name],
                                                 capture_output=True, text=True).stdout.strip()
    except Exception as e:  # noqa: BLE001 - the failure text is the record
        rec.update(failed=True, error=str(e)[-2000:])
    finally:
        logs = subprocess.run(["docker", "logs", name], capture_output=True, text=True)
        log = logs.stdout + logs.stderr
        server.stop()
    (ART / "logs" / f"spike02_{key}_server.log").write_text(log)
    loads = re.findall(r"(\d\d-\d\d \d\d:\d\d:\d\d) \[\S+\] Loaded new LoRA adapter", log)
    if loads:
        secs = lambda s: datetime.datetime.strptime(s, "%m-%d %H:%M:%S").timestamp()  # noqa: E731
        rec["adapter_load"] = {"count": len(loads), "seconds": secs(loads[-1]) - secs(loads[0]), "source": "server log"}
    rec["kv_cache_line"] = next(iter(re.findall(r"GPU KV cache size: [^\n]*", log)), None)
    rec["host"] = _host_low_point(t0)
    path = _spike02_path(candidate)
    res = json.loads(path.read_text()) if path.exists() else {
        "provisional": True, "candidate": candidate, "image": cfg["images"]["vllm_primary"], "hardware": cfg["host"],
        "quantization": cfg["server"]["quantization"], "runs": [],
        "workload": "SPIKE-01: random-token prompts, 2000 in / 300 out, 2000 prompts at concurrency 500"}
    old = [r for r in res["runs"] if (r["mode"], r["max_loras"]) == (mode, max_loras)]
    rec["earlier_failed_attempts"] = [x for r in old for x in r.get("earlier_failed_attempts", []) + [r.get("error")] if x]
    res["runs"] = [r for r in res["runs"] if r not in old] + [rec]
    path.write_text(json.dumps(res, indent=2) + "\n")
    return rec


def _spike02_path(candidate):
    """spike02.json is the plan 01-07 record (qwen35_9b); any other candidate gets its own file."""
    return RESULTS / ("spike02.json" if candidate == "qwen35_9b" else f"spike02_{candidate}.json")


def spike02_verdict(adapters_dir, candidate="qwen35_9b"):
    """D-11: ratio = GPU-hours(distinct, best max_loras) / GPU-hours(shared). Practical only when ratio <= 2.0;
    above that there is no automatic label and the numbers go to the user."""
    path = _spike02_path(candidate)
    res = json.loads(path.read_text())
    ok = [r for r in res["runs"] if not r["failed"]]
    shared = next(r for r in ok if r["mode"] == "shared")
    best = max((r for r in ok if r["mode"] == "distinct"), key=lambda r: r["request_throughput"])
    ratio = shared["request_throughput"] / best["request_throughput"]  # same calls per run, so the hours ratio
    r4 = next(d for d in sorted(Path(adapters_dir).iterdir()) if d.is_dir()) / "adapter_model.safetensors"
    gb = r4.stat().st_size * 68 / 4 / 1e9  # a rank-68 file is 17 rank-4 files
    res.update(best_max_loras=best["max_loras"], ratio=ratio,
               verdict="practical" if ratio <= 2.0 else "user_ruling_required",
               ratio_definition="request throughput of the shared run / request throughput of the best distinct run",
               notes=[
                   "Shared and distinct runs use the same server settings (500 rank-4 adapters served, --max-lora-rank "
                   "8, --max-cpu-loras 512); only max_loras and the benched adapter list differ.",
                   "The shared baseline is not the SPIKE-01 figure: SPIKE-01 served 35 composed rank-64/96 adapters "
                   "in rank-128 slots.",
                   "passes are two short runs (500 requests, 256 tokens in / 16 out, concurrency 64) before the main "
                   "bench; their difference is the cold load/swap cost.",
                   "host.min_mem_available_gb is the memory figure to use; container_memory is the docker cgroup "
                   "reading, which does not include CUDA allocations on this host."],
               composed_per_citizen_note=(
                   f"Not run. With D-22 pre-merge an Arm 4e citizen adapter would be T1 + T2 + delta at about rank 68: "
                   f"{gb:.2f} GB each for this candidate (17 x the measured rank-4 file), about {gb * 500:.0f} GB for "
                   f"500, which exceeds host memory."))
    path.write_text(json.dumps(res, indent=2) + "\n")
    return res


def calls_per_run(a, guild_size):
    members = a["guilds_per_quarter"] * guild_size * a["calls_per_guild_member"] * a["panel_depth"]
    return a["quarters"] * (a["n_citizens"] * a["screens_per_citizen_per_quarter"] + members)


def gpu_hours(result, assumptions, guild_size):
    """float64 from raw seconds; rounding happens only when a record is written. Valid because the bench workload
    uses the assumed tokens per call (prefill_tokens_per_call in, decode_tokens_per_call out)."""
    return result["n_gpus"] * calls_per_run(assumptions, guild_size) / result["request_throughput"] / 3600


def sanity(raw, concurrency, params, bytes_per_param=2):
    """Decode is memory-bound: one weight read per step. More than 2x the bound means the number is wrong."""
    bound = BANDWIDTH / (params * bytes_per_param) * concurrency
    return {"decode_bound_tok_s": bound, "within_bound": raw["output_throughput"] <= 2 * bound}


def record(candidate, raw, adapters_dir, max_lora_rank, max_loras, concurrency, num_prompts):
    cfg = server.load_config()
    a, cand = cfg["assumptions"], next(c for c in cfg["candidates"] if c["name"] == candidate)
    ranks = Counter(json.loads((d / "adapter_config.json").read_text())["r"]
                    for d in sorted(Path(adapters_dir).iterdir()) if d.is_dir())
    pct = lambda k: raw.get(f"p{k}_e2el_ms")  # noqa: E731
    rec = {"provisional": True, "candidate": candidate, "hardware": cfg["host"], "n_gpus": 1,
           "image": cfg["images"]["vllm_primary"], "concurrency": concurrency, "num_prompts": num_prompts,
           "completed": raw["completed"], "failed": raw["failed"],
           "adapters": {"count": sum(ranks.values()), "ranks": dict(ranks), "max_lora_rank": max_lora_rank,
                        "max_loras": max_loras},
           "tokens_per_s": {"output": raw["output_throughput"], "total": raw["total_token_throughput"]},
           "request_throughput": raw["request_throughput"],
           "latency_ms": {"e2el_p50": pct(50), "e2el_p95": pct(95),
                          "ttft_p50": raw.get("p50_ttft_ms"), "ttft_p95": raw.get("p95_ttft_ms")},
           "measured_tokens_per_call": {"input": raw["total_input_tokens"] / raw["completed"],
                                        "output": raw["total_output_tokens"] / raw["completed"]},
           "workload": {"dataset": "random", "persona_prompts_used": False,
                        "substitution": "custom dataset needs pandas, absent from the pinned image; random token "
                                        "prompts of the assumed input and output length were used instead"},
           "assumptions": a, "excludes": a["excludes"],
           "quantization": cfg["server"]["quantization"],
           "sanity": sanity(raw, concurrency, cand["params"], 1 if "fp8" in (cfg["server"]["quantization"] or "") else 2)}
    rec["calls_per_run"] = {f"guild_size_{g}": calls_per_run(a, g) for g in a["guild_size_sensitivity"]}
    rec["gpu_hours_per_run"] = {f"guild_size_{g}": round(gpu_hours(rec, a, g), 2) for g in a["guild_size_sensitivity"]}
    return rec


def run(candidate, adapters_dir, concurrency, num_prompts, out_name, max_lora_rank, spike01=False, max_loras=None):
    """Serve every adapter directory under adapters_dir, bench, stop the server. Raises if the server will not start."""
    cfg = server.load_config()
    a = cfg["assumptions"]
    adapters = {d.name: d for d in sorted(Path(adapters_dir).iterdir()) if d.is_dir()}
    max_loras = max_loras or len(adapters)
    if not (ART / "prompts.jsonl").exists():
        prompts(0, num_prompts, a["prefill_tokens_per_call"])
    server.start("vllm_primary", candidate, adapters, max_lora_rank, max_loras, max(64, max_loras))
    try:
        raw = bench(candidate, list(adapters), concurrency, num_prompts, out_name,
                    a["prefill_tokens_per_call"], a["decode_tokens_per_call"])
    finally:
        server.stop()
    if spike01:
        rec = record(candidate, raw, adapters_dir, max_lora_rank, max_loras, concurrency, num_prompts)
        (RESULTS / f"spike01_{candidate}.json").write_text(json.dumps(rec, indent=2) + "\n")
        return rec
    return raw


def estimate(families, out, bf16_slots=None):
    """Run-level GPU-hours for a stratified run: each family serves an equal share of the calls, at its own throughput.
    single_family_gpu_hours_per_run is a run served by that family alone (Arms 2, 3, 3b and 4b use the default base).
    With bf16_slots the throughputs are the completed BF16 runs at that many adapter slots (load_bf16.json), not the FP8 spike01 records."""
    a = yaml.safe_load(CONFIG.read_text())["assumptions"]
    if bf16_slots:
        runs = json.loads((RESULTS / "load_bf16.json").read_text())["runs"]
        done = {r["candidate"]: dict(r, n_gpus=1) for r in runs if not r["failed"] and r["quantization"] is None and r["slots"] == bf16_slots}
        recs = {f: done[f] for f in families}  # KeyError if a family has no completed run
    else:
        recs = {f: json.loads((RESULTS / f"spike01_{f}.json").read_text()) for f in families}
    res = {"provisional": True, "precision": "bf16" if bf16_slots else "fp8", "adapter_slots": bf16_slots or 20, "families": list(families), "excludes": a["excludes"], "gpu_hours_per_run": {}}
    for g in a["guild_size_sensitivity"]:
        hours = sum(r["n_gpus"] * calls_per_run(a, g) / len(recs) / r["request_throughput"] / 3600 for r in recs.values())
        res["gpu_hours_per_run"][f"guild_size_{g}"] = round(hours, 2)
    res["single_family_gpu_hours_per_run"] = {f: r["gpu_hours_per_run"] for f, r in recs.items()}
    res["assumptions"] = a
    Path(out).write_text(json.dumps(res, indent=2) + "\n")
    return res


def record_gate(candidate, field, value):
    """Merge one gate field for a candidate into results/gates.json (read by rank)."""
    path = RESULTS / "gates.json"
    gates = json.loads(path.read_text()) if path.exists() else {}
    gates.setdefault(candidate, {})[field] = value
    path.write_text(json.dumps(gates, indent=2) + "\n")


def rank(rubric, gates, candidates):
    """Order the candidates that pass every gate by rubric rank_by, apply the licence tie rule, pick families."""
    rows = []
    for c in candidates:
        g = gates.get(c["name"], {})
        ok = all(g.get(k, {}).get("passed") is True for k in rubric["gate"])
        rows.append({"name": c["name"], "gate": {k: g.get(k, {"passed": None, "error": "not run"}) for k in rubric["gate"]},
                     "passed": ok, "tok_s_c64_8a": g.get("tok_s_c64_8a"), "licence": c["licence"],
                     "lineage": c["lineage"], "params": c["params"], "module_list_used": g.get("module_list_used"),
                     "caveats": g.get("caveats", [])})
    ranked = sorted((r for r in rows if r["passed"] and r["tok_s_c64_8a"] is not None),
                    key=lambda r: -r["tok_s_c64_8a"])
    band = rubric["tie_band"]
    for i in range(len(ranked) - 1):  # one pass: within the tie band an Apache-2.0 model goes first
        x, y = ranked[i], ranked[i + 1]
        if y["tok_s_c64_8a"] >= x["tok_s_c64_8a"] * (1 - band) and y["licence"] == "Apache-2.0" != x["licence"]:
            ranked[i], ranked[i + 1] = y, x
    families, seen = [], set()
    for r in ranked:
        if r["lineage"] not in seen and len(families) < 3:
            families.append(r["name"])
            seen.add(r["lineage"])
    for i, r in enumerate(ranked):
        r["rank"] = i + 1
    return {"candidates": rows, "ranking": [r["name"] for r in ranked], "proposed_families": families,
            "proposed_default_base": families[0] if families else None,
            "proposed_pilot_family": families[0] if families else None,
            "note": None if len(families) == 3 else f"only {len(families)} candidate(s) passed the gate; the rubric was not lowered"}


def main():
    ap = argparse.ArgumentParser()
    sub = ap.add_subparsers(dest="cmd", required=True)
    p = sub.add_parser("prompts")
    p.add_argument("--n", type=int, default=2000)
    p.add_argument("--in-tokens", type=int, default=2000)
    b = sub.add_parser("bench")
    b.add_argument("--candidate", required=True)
    b.add_argument("--adapters-dir", required=True)
    b.add_argument("--concurrency", type=int, required=True)
    b.add_argument("--num-prompts", type=int, required=True)
    b.add_argument("--out-name", required=True)
    b.add_argument("--max-lora-rank", type=int, default=32)
    b.add_argument("--spike01", action="store_true")
    b.add_argument("--max-loras", type=int, help="GPU adapter slots; default is one per adapter (unified memory: lower it, never raise it)")
    e = sub.add_parser("estimate")
    e.add_argument("--families", nargs="+", required=True)
    e.add_argument("--out", required=True)
    e.add_argument("--bf16-slots", type=int)
    g = sub.add_parser("gate")
    g.add_argument("--candidate", required=True)
    g.add_argument("--field", required=True)
    g.add_argument("--value", required=True, help="JSON")
    s = sub.add_parser("spike02")
    s.add_argument("--candidate", required=True)
    s.add_argument("--adapters-dir", required=True)
    s.add_argument("--mode", choices=["distinct", "shared"])
    s.add_argument("--max-loras", type=int)
    s.add_argument("--verdict", action="store_true", help="compute ratio and verdict from the recorded runs")
    r = sub.add_parser("rank")
    r.add_argument("--rubric-commit", required=True)
    a = ap.parse_args()
    if a.cmd == "prompts":
        print(prompts(0, a.n, a.in_tokens))
    elif a.cmd == "bench":
        out = run(a.candidate, a.adapters_dir, a.concurrency, a.num_prompts, a.out_name, a.max_lora_rank, a.spike01, a.max_loras)
        print(json.dumps(out, indent=2))
    elif a.cmd == "estimate":
        print(json.dumps(estimate(a.families, a.out, a.bf16_slots), indent=2))
    elif a.cmd == "spike02":
        out = spike02_verdict(a.adapters_dir, a.candidate) if a.verdict else spike02(a.candidate, a.adapters_dir, a.mode, a.max_loras)
        print(json.dumps(out, indent=2))
    elif a.cmd == "gate":
        record_gate(a.candidate, a.field, json.loads(a.value))
    else:
        cfg = server.load_config()
        out = rank(cfg["comparison_rubric"], json.loads((RESULTS / "gates.json").read_text()), cfg["candidates"])
        out["rubric_commit"] = a.rubric_commit
        (RESULTS / "comparison.json").write_text(json.dumps(out, indent=2) + "\n")
        print(json.dumps(out, indent=2))
    return 0


if __name__ == "__main__":
    sys.exit(main())
