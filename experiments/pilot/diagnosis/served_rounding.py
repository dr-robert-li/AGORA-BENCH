"""PILOT-04 diagnosis: is the lost adapter strength the BF16 addition? (vLLM's kernels are exact, lora_kernel.py)

The server adds the adapter's output to a layer output that is already rounded to BF16, and stores the sum in BF16. A change smaller than half a rounding step
then vanishes entirely; it does not average out, because the base output already lies on the grid. Training ran in BF16 as well. 16 replies, transformers:
  add:     fp32 model, but each LoRA layer returns BF16(base) + BF16(delta) in BF16         -> expected about as weak as the server
  control: fp32 model, each LoRA layer returns BF16(base), then the delta in fp32           -> same rounding of the base, nothing vanishes: expected about 1
  bf16:    the whole model in BF16 with PEFT, as in training                                -> expected to match the served BF16 adapter
Reading rule, fixed before the run: the addition is the cause iff add has slope 0.78 to 0.90 on the fp32 reference and control 0.95 to 1.05. Serving equals the
trained adapter iff the served BF16 gains have slope 0.95 to 1.05 on `bf16`.

    under gpu.lock: uv run --group train python -m experiments.pilot.diagnosis.served_rounding"""
import json
from pathlib import Path

from experiments.pilot import logit_check as lc
from experiments.pilot.diagnosis import served_gain as sg
from experiments.spikes.serving import d10


def main():
    import peft
    import torch
    rows, served = json.loads(sg.CACHE.read_text()), json.loads(Path("artifacts/spike/d10/pilot_tier1_bf16_served.json").read_text())["replies"]
    for i, r in enumerate(rows):
        r["bf16"] = {m: served[m][i]["gold"][r["n"] - 1:] for m in served}
    rows = [r for i in range(0, 48, 6) for r in rows[i:i + 2]]
    model, _ = d10.load(lc.CAND)
    pm, mode, B = peft.PeftModel.from_pretrained(model, lc.ADAPTER).eval(), {"m": "base"}, torch.bfloat16

    def patched(mod):
        def forward(x, *a, **k):
            y = mod.base_layer(x).to(B)
            if mode["m"] == "base":
                return y.float()
            d = mod.lora_B["default"](mod.lora_A["default"](x)) * mod.scaling["default"]
            if mode["m"] == "add":
                lost.append(((y + d.to(B)) == y).float().mean().item())
                return (y + d.to(B)).float()
            return y.float() + d
        return forward
    layers, lost = [m for m in pm.modules() if hasattr(m, "lora_A") and hasattr(m, "base_layer")], []
    assert len(layers) == 258
    old = [m.forward for m in layers]
    for m in layers:
        m.forward = patched(m)

    @torch.no_grad()
    def score():
        out = []
        for r in rows:
            ids, k = torch.tensor([r["ids"]], device="cuda"), len(r["ids"]) - r["n"]
            lp = torch.log_softmax(pm(input_ids=ids, logits_to_keep=k + 1).logits[0, :-1].float(), -1)
            out.append(lp[torch.arange(k), ids[0, -k:]].tolist())
        return out
    S = {}
    for mode["m"] in ("base", "add", "control"):
        S[mode["m"]] = score()
    for m, f in zip(layers, old):
        m.forward = f
    pm.to(B)
    S["bf16"] = score()
    with pm.disable_adapter():
        S["bf16_base"] = score()
    out = {"share_of_outputs_the_adapter_leaves_unchanged_in_add": round(sum(lost) / len(lost), 4)}

    def line(name, sb, sp, rb, rp):
        c = sg.compare([{"side": r["side"], "served": {"base": a, "pilot": b}, "ref": {"base": x, "pilot": y}} for r, a, b, x, y in zip(rows, sb, sp, rb, rp)])
        out[name] = {"slope": round(c["slope"], 4), "slope_95": [round(x, 3) for x in c["slope_95_over_pairs"]], "token_correlation": round(c["per_token"]["correlation"], 4),
                     "gap_adapter": round(c["per_token"]["gap_adapter"], 4), "gap_base": round(c["per_token"]["gap_base"], 4)}
        print(name, out[name], flush=True)
    fb, fp, vb, vp = ([r[k][m] for r in rows] for k, m in (("ref", "base"), ("ref", "pilot"), ("bf16", "base"), ("bf16", "pilot")))
    line("add on fp32", S["base"], S["add"], fb, fp)
    line("control on fp32", S["base"], S["control"], fb, fp)
    line("PEFT in BF16 on fp32", S["bf16_base"], S["bf16"], fb, fp)
    line("served BF16 on PEFT in BF16", vb, vp, S["bf16_base"], S["bf16"])
    line("served BF16 on add", vb, vp, S["base"], S["add"])
    out["addition_is_the_cause"] = 0.78 <= out["add on fp32"]["slope"] <= 0.90 and 0.95 <= out["control on fp32"]["slope"] <= 1.05
    out["served_equals_trained"] = 0.95 <= out["served BF16 on PEFT in BF16"]["slope"] <= 1.05
    print(json.dumps({k: v for k, v in out.items() if not isinstance(v, dict)}))
    Path(__file__).with_suffix(".json").write_text(json.dumps(out, indent=1) + "\n")


if __name__ == "__main__":
    main()
