"""PILOT-04 follow-up (user ruling 2026-12-29: one exception to FP8-only serving): is FP8 the reason why the served adapter is 82% as strong as trained?

Gemma E4B and the pilot adapter served in BF16 on the token ids of logit_check.py and served_gain.py, against the same saved fp32 references. Nothing else
changes: image, flags, memory limits, watchdog and clock cap are those of configs/serving.yaml, which stays FP8.
Fixed before the run:
- Slope of the reply gains (FP8: 0.82, 0.79 to 0.86). 0.95 to 1.05: FP8 is the cause. 0.86 or less: it is not, find the cause. Between: FP8 is a part of it, find the rest.
- Point 1 (the D-10 rule, neutral prompts) is resolved iff the rule passes in BF16; power and the negative control are reported with it. If it does not
  pass, combined adapters are tested before any ruling.

    under gpu.lock: uv run --group train python -m experiments.pilot.diagnosis.served_bf16"""
import json
from pathlib import Path

from experiments.pilot import logit_check as lc
from experiments.pilot.diagnosis import served_gain as sg
from experiments.spikes.serving import server

RAW, OUT = Path("artifacts/spike/d10/pilot_tier1_bf16_served.json"), Path(__file__).with_suffix(".json")


def score(model, ids, k=20):
    """As server.prompt_logprobs(full=True), from token ids."""
    pl = server._post("/v1/completions", {"model": model, "prompt": ids, "max_tokens": 1, "temperature": 0, "prompt_logprobs": k})["choices"][0]["prompt_logprobs"]
    return {"gold": [pl[i][str(ids[i])]["logprob"] for i in range(1, len(ids))], "top1": [int(min(pl[i], key=lambda t: pl[i][t]["rank"])) for i in range(1, len(ids))]}


def verdict(slope):
    return "FP8 is the cause" if 0.95 <= slope <= 1.05 else "FP8 is not the cause" if slope <= 0.86 else "FP8 is a part of it" if slope < 0.95 else "stronger than the reference: unexplained"


def main():
    cfg = server.load_config()
    texts = [r["ids"] for r in json.loads(lc.CACHE.read_text())["out"]["base"]]
    rows = json.loads(sg.CACHE.read_text())
    cfg["server"]["quantization"] = None
    server.load_config = lambda: cfg  # this process only
    server.start("vllm_primary", lc.CAND, {"pilot": lc.ADAPTER}, max_lora_rank=128, max_loras=2, max_cpu_loras=4)
    try:
        flags = server._docker("inspect", "-f", "{{json .Args}}", cfg["server"]["container_name"]).stdout
        assert "quantization" not in flags, flags
        s = {m: [score(m, x) for x in texts] for m in ("base", "pilot")}
        g = {m: [score(m, r["ids"]) for r in rows] for m in ("base", "pilot")}
        log = server._docker("logs", cfg["server"]["container_name"], check=False)
        Path("artifacts/spike/logs/pilot_bf16_server.log").write_text(log.stdout + log.stderr)
    finally:
        server.stop()
    RAW.write_text(json.dumps({"texts": s, "replies": g}))
    ref, n = json.loads(lc.CACHE.with_name("pilot_tier1_bos_reference.json").read_text()), cfg["d10"]["n_prompts"]
    cut = lambda sl: lc.report({k: v[sl] for k, v in s.items()}, {k: v[sl] for k, v in ref.items()}, cfg["d10"])  # noqa: E731
    for i, r in enumerate(rows):
        r["served"] = {m: g[m][i]["gold"][r["n"] - 1:] for m in g}
    gain = sg.compare(rows)
    out = {"served": "bf16", "d10_prompts": cut(slice(0, n)), "debate_replies": cut(slice(n, 2 * n)), "gain": gain, "verdict": verdict(gain["slope"])}
    out["point_1_resolved"] = out["d10_prompts"]["pass"]
    OUT.write_text(json.dumps(out, indent=1) + "\n")
    print(json.dumps(out, indent=1))


if __name__ == "__main__":
    assert [verdict(x)[-5:] for x in (1.0, 0.82, 0.9)] == ["cause", "cause", "of it"] and "not" in verdict(0.82)
    main()
