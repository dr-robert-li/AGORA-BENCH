"""PILOT-04 follow-up (exploratory, 2026-12-29): on raw text the served adapter moved tokens about 0.7 as far as the fp32 reference. Does it on the
conversations it was trained for?

48 replies (chosen and rejected of 24 training pairs, evenly spaced as in served_margin.py), chat template, same token ids on both sides. Gain of a reply =
its log-probability under the adapter minus under the base, summed over the reply's tokens; served FP8 against transformers fp32.
Reading rule, fixed before the run (served_margin.py's 25%): the adapter is carried in serving iff the slope of served on reference gain, through the
origin over the 48 replies, lies in 0.75 to 1.25. Token-level figures are reported beside it, without a rule.

    under gpu.lock: uv run --group train python -m experiments.pilot.diagnosis.served_gain"""
import json
from pathlib import Path

import numpy as np

from experiments.pilot.logit_check import ADAPTER, CAND
from experiments.spikes.serving import d10, server

PAIRS, CACHE = Path("artifacts/pilot/rev1/pairs_adj.jsonl"), Path("artifacts/spike/d10/served_gain_rows.json")


def slope(ref, srv):
    return float((ref * srv).sum() / (ref * ref).sum())


def compare(rows):
    """rows: [{"side", "served": {base, pilot}, "ref": {base, pilot}}], log-probabilities of the reply's tokens."""
    d = {k: [np.subtract(r[k]["pilot"], r[k]["base"]) for r in rows] for k in ("served", "ref")}
    s, f = (np.array([x.sum() for x in d[k]]) for k in ("served", "ref"))
    ts, tf, side = np.concatenate(d["served"]), np.concatenate(d["ref"]), np.array([r["side"] for r in rows])
    rng = np.random.default_rng(0)
    boot = [slope(f[i], s[i]) for i in (rng.integers(0, len(s) // 2, len(s) // 2) for _ in range(4000)) for i in [np.concatenate([2 * i, 2 * i + 1])]]
    gap = lambda m: float(np.abs(np.concatenate([np.subtract(r["served"][m], r["ref"][m]) for r in rows])).mean())  # noqa: E731
    k = slope(f, s)
    return {"replies": len(rows), "tokens": len(ts), "slope": k, "slope_95_over_pairs": [float(x) for x in np.percentile(boot, (2.5, 97.5))],
            "correlation": float(np.corrcoef(f, s)[0, 1]), "carried": 0.75 <= k <= 1.25,
            "mean_gain": {x: {"served": float(s[side == x].mean()), "reference": float(f[side == x].mean())} for x in ("chosen", "rejected")},
            "per_token": {"slope": slope(tf, ts), "correlation": float(np.corrcoef(tf, ts)[0, 1]), "gap_base": gap("base"), "gap_adapter": gap("pilot"),
                          "adapter_effect_in_reference": float(np.abs(tf).mean())}}


def main():
    from experiments.pilot.diagnosis.served_margin import toks
    D = [json.loads(x) for x in PAIRS.read_text().splitlines()]
    D = [D[i * len(D) // 24] for i in range(24)]
    server.start("vllm_primary", CAND, {"pilot": ADAPTER}, max_lora_rank=128, max_loras=2, max_cpu_loras=4)
    try:
        rows = []
        for d in D:
            for side in ("chosen", "rejected"):
                head, ids = toks(d["prompt"], True), toks(d["prompt"] + d[side], False)
                n = next((i for i, (a, b) in enumerate(zip(head, ids)) if a != b), len(head))  # as served_margin.py
                assert len(head) - n <= 6 and ids[0] == 2, (len(head), n)
                srv = {}
                for m in ("base", "pilot"):
                    pl = server._post("/v1/completions", {"model": m, "prompt": ids, "max_tokens": 1, "temperature": 0, "prompt_logprobs": 1})["choices"][0]["prompt_logprobs"]
                    srv[m] = [pl[i][str(ids[i])]["logprob"] for i in range(n, len(ids))]
                rows.append({"side": side, "n": n, "ids": ids, "served": srv})
    finally:
        server.stop()
    base, pilot = d10.reference(CAND, [r["ids"] for r in rows], [(ADAPTER, 1.0)])
    for r, b, p in zip(rows, base, pilot):
        r["ref"] = {"base": b["gold"][r["n"] - 1:], "pilot": p["gold"][r["n"] - 1:]}  # gold[i] belongs to token i + 1
        assert len(r["ref"]["base"]) == len(r["served"]["base"])
    CACHE.write_text(json.dumps(rows))
    out = compare(rows)
    Path(__file__).with_suffix(".json").write_text(json.dumps(out, indent=1) + "\n")
    print(json.dumps(out, indent=1))


def demo():
    rng = np.random.default_rng(1)
    rows = [{"side": s, "ref": {"base": [0.0] * 9, "pilot": g}, "served": {"base": [0.0] * 9, "pilot": [x / 2 for x in g]}}
            for _ in range(4) for s in ("chosen", "rejected") for g in [list(rng.normal(size=9))]]
    c = compare(rows)
    assert abs(c["slope"] - 0.5) < 1e-9 and not c["carried"] and c["correlation"] > 0.999


if __name__ == "__main__":
    demo()
    main()
