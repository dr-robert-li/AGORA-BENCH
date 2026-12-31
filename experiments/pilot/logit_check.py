"""PILOT-04: the D-10 comparison (experiments/spikes/serving/d10.py) on the trained pilot adapter: served FP8 against an fp32 reference.

Same prompts, positions and tolerance as D-10, one trained adapter in place of random stand-ins. A second prompt set, the adapter's own debate replies
from the real test, is reported beside it, because the adapter was trained on debates and may hardly move the neutral prompts. Recorded, gates nothing.
Fixed before the run: `pass` is D-10's rule on its own prompts; power and the negative control (the bare served base against the adapter's reference,
which must fail) say whether that pass or fail means anything.
Second run: the first (logit_check_no_bos.json) sent raw text without <bos>, which Gemma's tokenizer does not add by itself. Only the input changed.
`delta` was added before the second run and has no pass rule: does the served adapter move each token as the reference does (correlation, slope)?
Run (under gpu.lock): uv run --group train python -m experiments.pilot.logit_check [--skip-served]
"""
import argparse
import hashlib
import json
from pathlib import Path

import numpy as np

from experiments.spikes.serving import d10, server

CAND, ADAPTER = "gemma4_e4b", Path("artifacts/spike/pilot/tier1_rev1_adj")
REPLIES, CACHE = Path("artifacts/pilot/remeasure_3/pilot.jsonl"), Path("artifacts/spike/d10/pilot_tier1_bos_served.json")
OUT = Path("experiments/pilot/logit_check.json")


def delta(served, ref):
    d = lambda x: np.concatenate([np.subtract(p["gold"], b["gold"]) for p, b in zip(x["pilot"], x["base"])])  # noqa: E731
    s, r = d(served), d(ref)
    return {"correlation": float(np.corrcoef(s, r)[0, 1]), "slope": float(np.polyfit(r, s, 1)[0]), "served_mean_abs": float(np.abs(s).mean())}


def report(served, ref, cfg):
    """served, ref: {"base", "pilot"} -> rows. The D-10 record for one prompt set."""
    start = cfg["start_tolerance"]
    m1 = start["top1_margin"]
    floor = d10.metrics(served["base"], ref["base"], m1)
    tol, m, neg = d10.tolerance(floor, start), d10.metrics(served["pilot"], ref["pilot"], m1), d10.metrics(served["base"], ref["pilot"], m1)
    effect, wide = d10.mean_abs(ref["pilot"], ref["base"]), max(m1, 2 * floor["p99_abs"])
    return {"delta": delta(served, ref), "floor": floor, "tolerance": tol, "metrics": m, "pass": d10.passes(m, tol),
            "power": {"effect_mean_abs": effect, "required": cfg["power_factor"] * floor["mean_abs"], "ok": effect >= cfg["power_factor"] * floor["mean_abs"]},
            "negative_control": {"expected": False, "passed": d10.passes(neg, tol), "metrics": neg},
            "top1_wide_margin": {"margin": wide, "floor": d10.metrics(served["base"], ref["base"], wide)["top1_agreement"],
                                 "adapter": d10.metrics(served["pilot"], ref["pilot"], wide)["top1_agreement"]}}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--skip-served", action="store_true")
    skip = ap.parse_args().skip_served
    full = server.load_config()
    cfg = full["d10"]
    n = cfg["n_prompts"]
    neutral = [json.loads(x)["prompt"] for x in (server.ART / "d10_prompts.jsonl").read_text().splitlines()][:n]
    rows = [json.loads(x) for x in REPLIES.read_text().splitlines()]
    debates = ["\n\n".join(r["replies"]) for r in rows[::len(rows) // n]][:n]
    assert len(neutral) == len(debates) == n
    if not (skip and CACHE.exists()):
        image, out = d10.served(CAND, {"pilot": ADAPTER}, ["<bos>" + x for x in neutral + debates], cfg)
        CACHE.write_text(json.dumps({"image": image, "out": out}))
    c = json.loads(CACHE.read_text())
    s, ids = c["out"], [r["ids"] for r in c["out"]["base"]]
    assert all(len(x) == cfg["positions"] for x in ids), "a prompt is shorter than d10.positions tokens"
    assert all(x[0] == 2 and x[1] != 2 for x in ids), "every prompt must start with one <bos>"
    base, pilot = d10.reference(CAND, ids, [(ADAPTER, 1.0)])
    CACHE.with_name("pilot_tier1_bos_reference.json").write_text(json.dumps({"base": base, "pilot": pilot}))
    cut = lambda sl: report({k: v[sl] for k, v in s.items()}, {"base": base[sl], "pilot": pilot[sl]}, cfg)  # noqa: E731
    rec = {"candidate": CAND, "revision": next(x["revision"] for x in full["candidates"] if x["name"] == CAND), "image": c["image"],
           "adapter_sha256": hashlib.sha256((ADAPTER / "adapter_model.safetensors").read_bytes()).hexdigest(),
           "served_quantization": full["server"]["quantization"], "reference": "transformers fp32, delta added in fp32",
           "positions_per_prompt": cfg["positions"], "n_prompts": n, "d10_prompts": cut(slice(0, n)), "debate_replies": cut(slice(n, 2 * n))}
    OUT.write_text(json.dumps(rec, indent=1) + "\n")
    print(json.dumps(rec, indent=1))


def demo():
    r = lambda g, t=1: [{"gold": [g * (1 + i / 50) for i in range(50)], "top1": [t] * 50, "margin": [9.0] * 50}] * 2  # noqa: E731
    cfg = {"power_factor": 10, "start_tolerance": {"mean_abs": 0.02, "p99_abs": 0.1, "top1_agreement": 0.99, "top1_margin": 0.1}}
    x = report({"base": r(-1.01), "pilot": r(-2.01, 2)}, {"base": r(-1.0), "pilot": r(-2.0, 2)}, cfg)
    assert x["pass"] and x["power"]["ok"] and not x["negative_control"]["passed"]
    assert not report({"base": r(-1.01), "pilot": r(-1.5, 2)}, {"base": r(-1.0), "pilot": r(-2.0, 2)}, cfg)["pass"]


if __name__ == "__main__":
    demo()
    main()
