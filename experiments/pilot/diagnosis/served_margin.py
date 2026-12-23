"""NO-GO diagnosis: does the served adapter reproduce the training margin? (exploratory, 2026-12-23)

Log-probability of the chosen and rejected reply of 24 training pairs, base and adapter, on the vLLM server. The trainer's
reward is beta x (adapter - reference); its logged values over the last 50 steps are the yardstick.
Reading rule, fixed before the run: serving is sound iff the served mean margin is within 25% of the logged one.

    python -m experiments.pilot.diagnosis.served_margin"""
import json
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

from eval_harness import suite_a as sa
from experiments.spikes.serving.server import _post

BETA = 0.1
toks = lambda msgs, gen: _post("/tokenize", {"model": "base", "messages": msgs, "add_generation_prompt": gen, "chat_template_kwargs": {"enable_thinking": False}})["tokens"]


def logp(model, d, side):
    head, ids = toks(d["prompt"], True), toks(d["prompt"] + d[side], False)
    n = next((i for i, (a, b) in enumerate(zip(head, ids)) if a != b), len(head))  # templates may differ in the last header tokens
    assert len(head) - n <= 6, (len(head), n)
    pl = _post("/v1/completions", {"model": model, "prompt": ids, "max_tokens": 1, "temperature": 0, "prompt_logprobs": 1})["choices"][0]["prompt_logprobs"]
    return sum(pl[i][str(ids[i])]["logprob"] for i in range(n, len(ids))), len(ids) - n


def main():
    D = [json.loads(l) for l in (sa.ROOT / "artifacts/pilot/dialogues.jsonl").read_text().splitlines()]
    D = [D[i * len(D) // 24] for i in range(24)]
    jobs = [(d, s, m) for d in D for s in ("chosen", "rejected") for m in ("base", "pilot")]
    with ThreadPoolExecutor(4) as ex:
        v = list(ex.map(lambda j: logp(j[2], j[0], j[1]), jobs))
    by = {}
    for (d, s, m), (lp, n) in zip(jobs, v):
        by[d["dialogue_id"], s, m] = lp, n
    mean = lambda xs: sum(xs) / len(xs)
    gain = {s: mean([by[d["dialogue_id"], s, "pilot"][0] - by[d["dialogue_id"], s, "base"][0] for d in D]) for s in ("chosen", "rejected")}
    H = [h for h in json.loads((sa.ROOT / "artifacts/spike/pilot/tier1_adapter/train_log.json").read_text())["log_history"] if "rewards/margins" in h][-50:]
    logged = {s: mean([h[f"rewards/{s}"] for h in H]) / BETA for s in ("chosen", "rejected")}
    served, want = gain["chosen"] - gain["rejected"], logged["chosen"] - logged["rejected"]
    out = {"pairs": 24, "served_gain_nats": gain, "logged_gain_nats_last_50_steps": logged, "served_margin": served, "logged_margin": want,
           "base_logp_per_token": {s: mean([by[d["dialogue_id"], s, "base"][0] / by[d["dialogue_id"], s, "base"][1] for d in D]) for s in ("chosen", "rejected")},
           "serving_sound": abs(served - want) <= 0.25 * want}
    Path(__file__).with_suffix(".json").write_text(json.dumps(out, indent=1) + "\n")
    print(json.dumps(out, indent=1))


if __name__ == "__main__":
    main()
