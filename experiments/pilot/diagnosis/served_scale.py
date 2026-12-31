"""PILOT-04 diagnosis: is the hand-made fp32 reference right, and is the served adapter simply scaled down? (after served_layers.py: no missing layers)

16 replies, saved BF16 rows. (a) the adapter loaded by PEFT, as in training, against the reference made by d10.add_deltas; (b) the reference with the
adapter at 1.0, 0.9, 0.8, 0.7 of its strength. Fixed before the run: the reference is right iff PEFT's slope on it is 0.98 to 1.02; the served adapter is a scaled one
iff some strength brings its token gap to at most 0.035 (the BF16 base has 0.024).

    under gpu.lock: uv run --group train python -m experiments.pilot.diagnosis.served_scale"""
import json
from pathlib import Path

from experiments.pilot import logit_check as lc
from experiments.pilot.diagnosis import served_gain as sg
from experiments.spikes.serving import d10


def main():
    import peft
    import torch
    rows, bf16 = json.loads(sg.CACHE.read_text()), json.loads(Path("artifacts/spike/d10/pilot_tier1_bf16_served.json").read_text())["replies"]
    for i, r in enumerate(rows):
        r["served"] = {m: bf16[m][i]["gold"][r["n"] - 1:] for m in bf16}
    rows = [r for i in range(0, 48, 6) for r in rows[i:i + 2]]
    model, _ = d10.load(lc.CAND)
    out = {}

    @torch.no_grad()
    def score(m, r):
        ids, k = torch.tensor([r["ids"]], device="cuda"), len(r["ids"]) - r["n"]
        lp = torch.log_softmax(m(input_ids=ids, logits_to_keep=k + 1).logits[0, :-1].float(), -1)
        return lp[torch.arange(k), ids[0, -k:]].tolist()

    def line(name, served, ref):
        c = sg.compare([{"side": r["side"], "served": {"base": r["served" if served is None else "ref"]["base"], "pilot": r["served"]["pilot"] if served is None else served[i]},
                         "ref": {"base": r["ref"]["base"], "pilot": ref[i]}} for i, r in enumerate(rows)])
        out[name] = {"slope": round(c["slope"], 4), "token_gap": round(c["per_token"]["gap_adapter"], 4), "token_correlation": round(c["per_token"]["correlation"], 4)}
        print(name, out[name], flush=True)
    saved = [r["ref"]["pilot"] for r in rows]
    at = 0.0
    for s in (1.0, 0.9, 0.8, 0.7):
        d10.add_deltas(model, [(lc.ADAPTER, s - at)])
        at = s
        line(f"served BF16 on reference at {s}", None, [score(model, r) for r in rows])
    d10.add_deltas(model, [(lc.ADAPTER, -at)])
    pm = peft.PeftModel.from_pretrained(model, lc.ADAPTER).eval()
    p = [score(pm, r) for r in rows]
    line("PEFT on the hand-made reference", p, saved)
    line("served BF16 on PEFT", None, p)
    n = [k for k, _ in pm.named_modules() if k.endswith(".lora_A")]
    out["peft_lora_modules"] = len(n)
    print(len(n), n[:2])
    Path(__file__).with_suffix(".json").write_text(json.dumps(out, indent=1) + "\n")


if __name__ == "__main__":
    main()
