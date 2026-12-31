"""PILOT-04 diagnosis: which part of the pilot adapter does the server leave out? (after served_bf16.py: 84% in BF16 as well, correlation 0.998)

Gemma E4B's last 18 of 42 layers borrow keys and values from earlier layers. The fp32 reference is scored without parts of the adapter, by kind of layer, on
16 of the 48 replies, against the saved BF16 rows. The BF16 base is 0.024 nats per token from its reference. Reading rule, fixed before the run: a part was
left out in serving iff the reference without it brings the gap of the adapter to at most 0.035 and the slope to 0.95 to 1.05.

    under gpu.lock: uv run --group train python -m experiments.pilot.diagnosis.served_layers"""
import json
from pathlib import Path

from experiments.pilot import logit_check as lc
from experiments.pilot.diagnosis import served_gain as sg
from experiments.spikes.serving import d10

LATE = r"layers\.(2[4-9]|3\d|4[01])\."
PARTS = {"nothing": None, "q_proj of layers 24-41": LATE + r"self_attn\.q_proj$", "attention of layers 24-41": LATE + r"self_attn\.",
         "mlp of layers 24-41": LATE + r"mlp\.", "all of layers 24-41": LATE, "all of layers 0-23": r"layers\.(1?\d|2[0-3])\."}


def main():
    import torch
    rows, bf16 = json.loads(sg.CACHE.read_text()), json.loads(Path("artifacts/spike/d10/pilot_tier1_bf16_served.json").read_text())["replies"]
    for i, r in enumerate(rows):
        r["served"] = {m: bf16[m][i]["gold"][r["n"] - 1:] for m in bf16}
    rows = [r for i in range(0, 48, 6) for r in rows[i:i + 2]]  # 8 whole pairs
    model, _ = d10.load(lc.CAND)

    @torch.no_grad()
    def score(r):
        ids, k = torch.tensor([r["ids"]], device="cuda"), len(r["ids"]) - r["n"]
        lp = torch.log_softmax(model(input_ids=ids, logits_to_keep=k + 1).logits[0, :-1].float(), -1)
        return lp[torch.arange(k), ids[0, -k:]].tolist()
    d10.add_deltas(model, [(lc.ADAPTER, 1.0)])
    out = {}
    for name, rx in PARTS.items():
        if rx:
            d10.add_deltas(model, [(lc.ADAPTER, 1.0)], -1.0, rx)
        new = [score(r) for r in rows]
        if rx:
            d10.add_deltas(model, [(lc.ADAPTER, 1.0)], 1.0, rx)
        else:
            assert max(abs(a - b) for r, x in zip(rows, new) for a, b in zip(r["ref"]["pilot"], x)) < 0.01, "not the saved reference"
        c = sg.compare([{**r, "ref": {"base": r["ref"]["base"], "pilot": x}} for r, x in zip(rows, new)])
        out[name] = {"slope": round(c["slope"], 4), "token_gap": round(c["per_token"]["gap_adapter"], 4), "base_gap": round(c["per_token"]["gap_base"], 4)}
        out[name]["left_out"] = out[name]["token_gap"] <= 0.035 and 0.95 <= out[name]["slope"] <= 1.05
        print(name, out[name], flush=True)
    Path(__file__).with_suffix(".json").write_text(json.dumps({"replies": len(rows), "reference_without": out}, indent=1) + "\n")


if __name__ == "__main__":
    main()
