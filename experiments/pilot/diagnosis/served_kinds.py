"""PILOT-04 diagnosis: where does the server lose adapter strength? (after served_scale.py: about 0.87 everywhere, the reference equals PEFT)

One FP8 server with rank-32 slots (the runs so far had max_lora_rank 128, room for merged adapters). (a) the full adapter on the 48 replies: does the slot size
matter? (b) copies of the adapter with every lora_B set to zero except one kind of module, on 8 replies, each against its own fp32 reference: a kind at
full strength has slope about 1, a weakened one shows by itself. No pass rule; a kind is named only if its slope is under 0.9 with the others above it.

    under gpu.lock: uv run --group train python -m experiments.pilot.diagnosis.served_kinds"""
import json
import shutil
from pathlib import Path

from experiments.pilot import logit_check as lc
from experiments.pilot.diagnosis import served_gain as sg
from experiments.pilot.diagnosis.served_bf16 import score
from experiments.spikes.serving import d10, server

KINDS = ("q_proj", "k_proj", "v_proj", "o_proj", "gate_proj", "up_proj", "down_proj")
ROOT = Path("artifacts/spike/pilot/kinds")


def make():
    from safetensors.torch import load_file, save_file
    sd = load_file(lc.ADAPTER / "adapter_model.safetensors")
    for k in KINDS:
        (ROOT / k).mkdir(parents=True, exist_ok=True)
        shutil.copy(lc.ADAPTER / "adapter_config.json", ROOT / k)
        save_file({n: t if ".lora_A." in n or f".{k}." in n else t * 0 for n, t in sd.items()}, ROOT / k / "adapter_model.safetensors")


def main():
    import torch
    make()
    rows = json.loads(sg.CACHE.read_text())
    few = [r for i in range(0, 48, 12) for r in rows[i:i + 2]]
    server.start("vllm_primary", lc.CAND, {"pilot": lc.ADAPTER, **{k: ROOT / k for k in KINDS}}, max_lora_rank=32, max_loras=2, max_cpu_loras=10)
    try:
        g = {m: [score(m, r["ids"], 1)["gold"][r["n"] - 1:] for r in rows] for m in ("base", "pilot")}
        s = {k: [score(k, r["ids"], 1)["gold"][r["n"] - 1:] for r in few] for k in KINDS}
    finally:
        server.stop()
    out = {}

    def line(name, rs, base, pilot, ref):
        c = sg.compare([{"side": r["side"], "served": {"base": b, "pilot": p}, "ref": {"base": r["ref"]["base"], "pilot": f}} for r, b, p, f in zip(rs, base, pilot, ref)])
        out[name] = {"slope": round(c["slope"], 4), "slope_95": [round(x, 3) for x in c["slope_95_over_pairs"]], "token_slope": round(c["per_token"]["slope"], 4),
                     "token_correlation": round(c["per_token"]["correlation"], 4), "effect": round(c["per_token"]["adapter_effect_in_reference"], 4)}
        print(name, out[name], flush=True)
    line("full adapter, rank-32 slots", rows, g["base"], g["pilot"], [r["ref"]["pilot"] for r in rows])
    model, _ = d10.load(lc.CAND)

    @torch.no_grad()
    def ref(r):
        ids, k = torch.tensor([r["ids"]], device="cuda"), len(r["ids"]) - r["n"]
        lp = torch.log_softmax(model(input_ids=ids, logits_to_keep=k + 1).logits[0, :-1].float(), -1)
        return lp[torch.arange(k), ids[0, -k:]].tolist()
    base = [g["base"][rows.index(r)] for r in few]
    for k in KINDS:
        d10.add_deltas(model, [(ROOT / k, 1.0)])
        line(k, few, base, s[k], [ref(r) for r in few])
        d10.add_deltas(model, [(ROOT / k, -1.0)])
    Path(__file__).with_suffix(".json").write_text(json.dumps(out, indent=1) + "\n")
    shutil.rmtree(ROOT)  # made above from the adapter, 2 GB


if __name__ == "__main__":
    main()
