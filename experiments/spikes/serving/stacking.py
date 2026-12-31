"""Runtime LoRA stacking record (D-09, D-22): llama.cpp per-request `lora` against the pre-merged adapter.

vLLM and SGLang take one adapter per request, so this is the reference path only. The server is the digest-pinned
llama.cpp image, published on 127.0.0.1 only, with the GGUF files mounted read-only (T-01-15) and the same memory
and temperature watchdog as the vLLM container. GGUF conversion uses the local llama.cpp checkout (T-01-SC).
Run: uv run --group train python -m experiments.spikes.serving.stacking convert --candidate qwen35_9b --adapters <dir>
     uv run python -m experiments.spikes.serving.stacking run --candidate qwen35_9b
"""
import argparse
import json
import subprocess
import sys
import time
import urllib.request
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

from experiments.spikes.serving import server

ART = server.ART
LLAMA = Path.home() / "src" / "llama.cpp"
NAME, URL = "agora-llama", "http://127.0.0.1:18001"
ADAPTERS = ["t1", "t2", "t1t2"]  # llama-server adapter ids 0, 1, 2
STACKED, MERGED = [{"id": 0, "scale": 1.0}, {"id": 1, "scale": 1.0}], [{"id": 2, "scale": 1.0}]
MIXED = [STACKED, MERGED, [{"id": 0, "scale": 1.0}], [{"id": 1, "scale": 1.0}]]
# An empty `lora` list means "server default" (every loaded adapter at scale 1), not the base model.
BASE = [{"id": i, "scale": 0.0} for i in range(len(ADAPTERS))]


def convert(candidate, src):
    """Base (bf16) and the three adapters (f32) to GGUF under artifacts/spike/gguf/<candidate>."""
    cfg = server.load_config()
    cand = next(c for c in cfg["candidates"] if c["name"] == candidate)
    model = Path(cfg["models_dir"]).expanduser() / cand["local_dir"]
    out = ART / "gguf" / candidate
    out.mkdir(parents=True, exist_ok=True)
    if not (out / "base.gguf").exists():
        subprocess.run([sys.executable, LLAMA / "convert_hf_to_gguf.py", model, "--outfile", out / "base.gguf",
                        "--outtype", "bf16"], check=True)
    for n in ADAPTERS:
        subprocess.run([sys.executable, LLAMA / "convert_lora_to_gguf.py", "--base", model, "--outfile",
                        out / f"{n}.gguf", "--outtype", "f32", Path(src) / n], check=True)
    return out


def start(candidate, parallel=16, ctx=512, timeout=600):
    cfg = server.load_config()
    srv = cfg["server"]
    subprocess.run(["docker", "stop", NAME], capture_output=True)  # only our own container
    cmd = ["docker", "run", "-d", "--rm", "--name", NAME, "--device", "nvidia.com/gpu=all",
           "--memory", "60g", "--memory-swap", "60g", "-p", "127.0.0.1:18001:8080",  # never 0.0.0.0 on the host
           "-v", f"{ART / 'gguf' / candidate}:/gguf:ro", cfg["images"]["llamacpp"],
           "-m", "/gguf/base.gguf", "--lora", ",".join(f"/gguf/{n}.gguf" for n in ADAPTERS),
           "--lora-init-without-apply", "--host", "0.0.0.0", "--port", "8080", "-ngl", "all",
           "-np", str(parallel), "-c", str(parallel * ctx)]
    r = subprocess.run(cmd, capture_output=True, text=True)
    if r.returncode:
        raise RuntimeError(f"docker run failed: {r.stderr.strip()[-2000:]}")
    server.watchdog(NAME, srv["min_available_gb"], srv["max_temp_c"])
    last, deadline = "", time.time() + timeout
    while time.time() < deadline:
        logs = subprocess.run(["docker", "logs", "--tail", "40", NAME], capture_output=True, text=True)
        if logs.returncode:
            raise RuntimeError(f"llama-server exited before /health: {last}")
        last = (logs.stdout + logs.stderr)[-3000:]
        try:
            if urllib.request.urlopen(f"{URL}/health", timeout=5).status == 200:
                loaded = [Path(a["path"]).stem for a in json.load(urllib.request.urlopen(f"{URL}/lora-adapters"))]
                assert loaded == ADAPTERS, f"adapters loaded: {loaded}"
                return cfg["images"]["llamacpp"]
        except OSError:
            pass
        time.sleep(3)
    subprocess.run(["docker", "stop", NAME], capture_output=True)
    raise RuntimeError(f"no /health within {timeout}s: {last}")


def complete(prompt, lora, n_predict, n_probs=0):
    body = {"prompt": prompt, "n_predict": n_predict, "temperature": 0, "n_probs": n_probs, "lora": lora,
            "cache_prompt": False}
    req = urllib.request.Request(URL + "/completion", json.dumps(body).encode(), {"Content-Type": "application/json"})
    return json.load(urllib.request.urlopen(req, timeout=900))


def next_token(prompts, lora):
    """Per prompt: {token id: logprob} for the top 20 next tokens."""
    return [{t["id"]: t["logprob"] for t in complete(p, lora, 1, 20)["completion_probabilities"][0]["top_logprobs"]}
            for p in prompts]


def agreement(a, b):
    """Mean and max |dlogprob| over tokens in both top-20 lists, and top-1 agreement."""
    d = [abs(x[t] - y[t]) for x, y in zip(a, b) for t in x if t in y]
    top = [max(x, key=x.get) == max(y, key=y.get) for x, y in zip(a, b)]
    return {"mean_abs": sum(d) / len(d), "max_abs": max(d), "compared": len(d), "top1_agreement": sum(top) / len(top),
            "prompts": len(top)}


def throughput(prompts, configs, concurrency=16, n_predict=64):
    """Requests cycle through `configs`; llama.cpp does not batch requests whose lora configs differ."""
    t0 = time.time()
    with ThreadPoolExecutor(concurrency) as ex:
        out = list(ex.map(lambda ip: complete(ip[1], configs[ip[0] % len(configs)], n_predict), enumerate(prompts)))
    secs, toks = time.time() - t0, sum(r["tokens_predicted"] for r in out)
    return {"requests": len(out), "concurrency": concurrency, "lora_configs": len(configs), "seconds": secs,
            "output_tok_s": toks / secs, "request_throughput": len(out) / secs}


def run(candidate):
    prompts = [json.loads(x)["prompt"] for x in (ART / "d10_prompts.jsonl").read_text().splitlines()]
    image = start(candidate)
    try:
        base, stacked, merged = (next_token(prompts, c) for c in (BASE, STACKED, MERGED))
        rec = {"engine": "llama.cpp", "image": image, "candidate": candidate, "batched": False,
               "per_request_lora": STACKED, "premerged_lora": MERGED,
               "logprob_agreement_stacked_vs_premerged": agreement(stacked, merged),
               "adapter_effect_stacked_vs_base": agreement(stacked, base),  # canary: the stack must move the base
               "throughput_uniform": throughput(prompts, [STACKED]),
               "throughput_mixed": throughput(prompts, MIXED)}
    finally:
        logs = subprocess.run(["docker", "logs", NAME], capture_output=True, text=True)
        (ART / "logs" / "stacking_server.log").write_text(logs.stdout + logs.stderr)
        subprocess.run(["docker", "stop", NAME], capture_output=True)
    (ART / "bench_out" / "stacking.json").write_text(json.dumps(rec, indent=2) + "\n")
    return rec


def record(candidate, stacking_error=None):
    """results/spike03.json from the measured pieces: d10.json, the D-10 diagnostic, stacking.json, rank-slot benches."""
    from experiments.spikes.serving import bench

    cfg = server.load_config()
    d10 = json.loads((server.RESULTS / "d10.json").read_text())
    diag = json.loads((ART / "d10" / f"diagnose_t1t2_b{d10['t1t2']['b_std']}.json").read_text())
    pick = lambda m: {k: m[k] for k in ("mean_abs", "p99_abs", "top1_agreement")}  # noqa: E731
    slots = {}
    for r in (64, 128):
        raw = json.loads((ART / "bench_out" / f"rank_slot_r{r}.json").read_text())
        t0, t1 = (float((ART / "logs" / f"rank_slot_r{r}.{k}").read_text()) for k in ("start", "end"))
        slots[f"max_lora_rank_{r}"] = {
            "output_tok_s": raw["output_throughput"], "request_throughput": raw["request_throughput"],
            "completed": raw["completed"], "failed": raw["failed"], "e2el_p50_ms": raw["p50_e2el_ms"],
            "min_mem_available_gb": bench._host_low_point(t0, t1)["min_mem_available_gb"]}
    stack = {"engine": "llama.cpp", "batched": False, "measured": False, "error": stacking_error} if stacking_error \
        else dict(json.loads((ART / "bench_out" / "stacking.json").read_text()), measured=True)
    rec = {
        "provisional": True, "candidate": candidate,
        "images": {"vllm": cfg["images"]["vllm_primary"], "llamacpp": cfg["images"]["llamacpp"]},
        "mechanism": "offline exact cat pre-merge (adapters.cat_merge), one composed adapter per request, served by vLLM",
        "vllm_sglang_one_adapter_per_request": True,
        "one_adapter_source": "01-RESEARCH.md, vLLM adapter semantics, verified against the v0.35.0 source: LoRARequest "
                              "holds one lora_name / lora_int_id / lora_path and the config note says 'we currently only "
                              "support one lora adapter per prompt'; SGLang docs: one adapter per sequence",
        "d10_summary": {v: {"pass": r["pass"], "b_std": r["b_std"], "served_rank": r["served_rank"],
                            "effect_mean_abs": r["power"]["effect_mean_abs"], "power_ok": r["power"]["ok"],
                            "canary": r["canary"], "negative_control_passed": r["negative_control"]["passed"],
                            "metrics": pick(r["metrics"]), "tolerance": r["tolerance"],
                            "earlier_attempts": len(r.get("earlier_attempts", []))} for v, r in d10.items()},
        "d10_verdict": "demonstrated" if all(r["pass"] for r in d10.values()) else "negative",
        "needs_user_ruling": not all(r["pass"] for r in d10.values()),
        "d10_notes": [  # facts as measured on 2026-12-10; they describe the numbers in this file
            "All three variants fail the plan's rule: mean |dlogprob| is 2 to 15 percent above 2 x floor and top-1 "
            "agreement is 0.89 to 0.91 against the required 0.99. p99 is within 2 x floor for all three.",
            "The served base itself agrees with the fp32 base on only 0.971 of top-1 tokens at margin 0.1, so no "
            "adapter can meet the top-1 rule under this serving configuration.",
            "t2_only is one adapter with no composition and misses by the same amount, so the miss is not specific "
            "to the cat pre-merge.",
            "Leaving any module group out of the reference moves it away from the served adapter, so the server "
            "skips no group.",
            "The server ran FP8 (host-safety rule). A bf16-served floor was not measured, so FP8 error and "
            "vLLM-vs-transformers differences are not separated.",
            "Served-vs-reference error grows with the stand-in size: 0.146 at b_std 0.01, 0.253 at 0.016, 1.94 at "
            "0.03 (t1t2 attempts), against a floor of 0.116.",
            "In llama.cpp (bf16, not quantized) per-request stacking and the pre-merged adapter agree to 0.023 nats "
            "mean on the top-20 next tokens, with 64 of 64 top-1 matches.",
        ],
        "d10_floor": dict(d10["t1t2"]["floor"], definition="served base (vLLM, " + str(cfg["server"]["quantization"])
                          + ") vs transformers fp32 base; the plan assumed a bf16-served floor"),
        "d10_diagnostics": {
            "note": "not part of the pass rule",
            "served_t1t2_vs_reference_without_group": {g: pick(m) for g, m in diag["served_vs_reference_without"].items()},
            "served_t1t2_vs_full_reference": pick(diag["served_vs_full_reference"]),
            "served_t1_vs_t1_only_reference": pick(diag["served_t1_vs_t1_only_reference"]),
            "top1_agreement_where_margin_exceeds_2x_floor_p99": {
                v: r["diagnostic_top1_wide_margin"] for v, r in d10.items()}},
        "variant_count": {
            "grid": [0.25, 0.5, 0.75], "pure_variants": 5, "pairs": 10,
            "per_family_per_tier1_setting": 35, "per_run": 105, "project_wide": 210,
            "arithmetic": "5 pure + 10 pairs x 3 grid weights = 35; x 3 families = 105 per run (Tier-1 fixed by the "
                          "arm); x 2 Tier-1 settings = 210",
            "built_for_candidate": len([d for d in (ART / "adapters" / candidate / "variants").iterdir() if d.is_dir()]),
            "continuous_alternative": "one merged adapter per citizen: about 167 per family, up to 500 per run; "
                                      "rejected by D-20"},
        "runtime_stacking": stack,
        "rank_slot_cost": dict(slots, workload="8 rank-64 composed adapters, 8 GPU slots, concurrency 64, 256 prompts, "
                                               "2000 tokens in / 300 out"),
        "option_b": "not_measured",
        "option_b_reason": "the rank-96 soup loads and serves at --max-lora-rank 128 with gpu_memory_utilization 0.35 "
                           "(D-10 t1_soup run), so merging Tier-1 into a second base copy was not needed",
    }
    (server.RESULTS / "spike03.json").write_text(json.dumps(rec, indent=2) + "\n")
    return rec


def main():
    ap = argparse.ArgumentParser()
    sub = ap.add_subparsers(dest="cmd", required=True)
    c = sub.add_parser("convert")
    c.add_argument("--candidate", required=True)
    c.add_argument("--adapters", required=True, help="directory holding t1, t2 and t1t2")
    r = sub.add_parser("run")
    r.add_argument("--candidate", required=True)
    w = sub.add_parser("record")
    w.add_argument("--candidate", required=True)
    w.add_argument("--stacking-error", help="record the stacking measurement as failed with this text")
    a = ap.parse_args()
    if a.cmd == "convert":
        print(convert(a.candidate, a.adapters))
    else:
        print(json.dumps(run(a.candidate) if a.cmd == "run" else record(a.candidate, a.stacking_error), indent=2))
    return 0


if __name__ == "__main__":
    sys.exit(main())
