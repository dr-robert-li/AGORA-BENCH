"""PILOT-04 diagnosis: vLLM's own LoRA kernels against plain matrix multiplication, inside the serving image, no model loaded.

Real lora_A and lora_B of the pilot adapter, random inputs, for one, two and three packed slices, several token counts and both slot sizes.
slope = how much of the exact LoRA output arrives (1 = all of it); rel_err = size of the error against the exact output.
Mounted: /adapter (the pilot adapter). Prints JSON lines."""
import json

import torch
from safetensors.torch import load_file

from vllm.lora.ops.triton_ops import LoRAKernelMeta, lora_expand, lora_shrink

sd = load_file("/adapter/adapter_model.safetensors")
P = "base_model.model.model.language_model.layers.{}.{}.lora_{}.weight"
CASES = {"down_proj": ["mlp.down_proj"], "o_proj": ["self_attn.o_proj"], "gate_up": ["mlp.gate_proj", "mlp.up_proj"], "qkv": [f"self_attn.{x}_proj" for x in "qkv"]}


def stack(t, slot, dim):
    s = torch.zeros(2, 1, *((slot, t.shape[1]) if dim == 0 else (t.shape[0], slot)), dtype=torch.bfloat16, device="cuda")
    s[0, 0, : t.shape[0], : t.shape[1]] = t.to(s)
    return s


def run(case, M, slot, layer=3):
    a, b = ([sd[P.format(layer, m, x)].cuda() for m in CASES[case]] for x in "AB")
    b = [2 * x for x in b]  # alpha / r, folded in as vLLM does
    torch.manual_seed(M)
    x = torch.randn(M, a[0].shape[1], device="cuda", dtype=torch.bfloat16)
    A, B = tuple(stack(t, slot, 0) for t in a), tuple(stack(t, slot, 1) for t in b)
    meta = LoRAKernelMeta.make(2, 4096, device="cuda", captured_lora_counts=[])
    meta.prepare_tensors(torch.zeros(M, dtype=torch.int32))
    args = meta.meta_args(M, False)
    buf = torch.empty((len(a), M, slot), dtype=torch.float32, device="cuda")
    lora_shrink(x, A, buf, *args, 1.0)
    y = torch.zeros(M, sum(t.shape[0] for t in b), dtype=torch.bfloat16, device="cuda")
    lora_expand(buf, B, y, *args, offset_start=0, add_inputs=True)
    f = lambda t: t[0, 0].float()  # noqa: E731
    mid = torch.stack([x.float() @ f(t).T for t in A])
    want = torch.cat([m @ f(t).T for m, t in zip(mid, B)], 1)
    q = lambda got, ex: {"slope": round(float((got.double() * ex).sum() / (ex.double() ** 2).sum()), 4), "rel_err": round(float((got - ex).norm() / ex.norm()), 4)}  # noqa: E731
    return {"case": case, "tokens": M, "slot": slot, "shrink": q(buf, mid), "expand_alone": None, "both": q(y.float(), want)}


print(json.dumps({"device": torch.cuda.get_device_name(), "capability": torch.cuda.get_device_capability(), "torch": torch.__version__}))
for case in CASES:
    for M in (10, 127, 128, 1000, 2048):
        for slot in (32, 128):
            print(json.dumps(run(case, M, slot)), flush=True)
