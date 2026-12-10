"""SPIKE-01 harness: persona prompts, `vllm bench serve` at fixed concurrency, GPU-hours per run, D-07 ranking.

Stdlib + numpy + yaml. Runs the benchmark inside the container that server.start launched, so the same
harness works on the GB10 and on cloud GPUs (D-05). Every GB10 figure it writes is provisional (D-18).
Run as `uv run python -m experiments.spikes.serving.bench <cmd>`.
"""
import argparse
import json
import subprocess
import sys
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


def estimate(families, out):
    """Run-level GPU-hours for a stratified run: each family serves a third of the calls, at its own throughput."""
    a = yaml.safe_load(CONFIG.read_text())["assumptions"]
    recs = {f: json.loads((RESULTS / f"spike01_{f}.json").read_text()) for f in families}
    res = {"provisional": True, "families": list(families), "excludes": a["excludes"], "gpu_hours_per_run": {}}
    for g in a["guild_size_sensitivity"]:
        hours = sum(r["n_gpus"] * calls_per_run(a, g) / len(recs) / r["request_throughput"] / 3600 for r in recs.values())
        res["gpu_hours_per_run"][f"guild_size_{g}"] = round(hours, 2)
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
    g = sub.add_parser("gate")
    g.add_argument("--candidate", required=True)
    g.add_argument("--field", required=True)
    g.add_argument("--value", required=True, help="JSON")
    r = sub.add_parser("rank")
    r.add_argument("--rubric-commit", required=True)
    a = ap.parse_args()
    if a.cmd == "prompts":
        print(prompts(0, a.n, a.in_tokens))
    elif a.cmd == "bench":
        out = run(a.candidate, a.adapters_dir, a.concurrency, a.num_prompts, a.out_name, a.max_lora_rank, a.spike01, a.max_loras)
        print(json.dumps(out, indent=2))
    elif a.cmd == "estimate":
        print(json.dumps(estimate(a.families, a.out), indent=2))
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
