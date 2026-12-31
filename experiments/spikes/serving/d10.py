"""D-10 equivalence: a served composed adapter against an fp32 HF reference with the weight deltas added directly.

The served side (server.py, vLLM) and the reference side (transformers, fp32) run one after the other: the unified
memory pool cannot hold both. The check has teeth only with its four companions, all recorded per variant:
floor (served base vs HF base), power (the composition moves the reference by >= power_factor x floor), canary
(the served adapter moves the served base by more than the floor) and negative_control (the served Tier-1-only
adapter must fail the same tolerance).
Run: uv run --group train python -m experiments.spikes.serving.d10 --candidate qwen35_9b --variant t1t2
"""
import argparse
import json
import os
import re
import sys

import numpy as np

from experiments.spikes.serving import bench, server

os.environ.setdefault("USE_HUB_KERNELS", "NO")  # as training/train_dpo.py: no unpinned kernel code from the Hub
os.environ.setdefault("HF_HUB_OFFLINE", "1")

ART, RESULTS = server.ART, server.RESULTS
# variant -> {stand-in: convex weight}. The reference adds weight * (alpha / r) * B @ A per stand-in, in fp32.
VARIANTS = {"t1t2": {"t1": 1.0, "t2": 1.0},
            "t2_only": {"t2": 1.0},                           # Tier-1 off
            "t1_soup": {"t1": 1.0, "t2a": 0.25, "t2b": 0.75}}  # Tier-1 + convex soup of two Tier-2, rank 96
SEEDS = {"t1": 0, "t2": 1, "t2a": 2, "t2b": 3}
MIN_FREE_GB = 60  # an fp32 9-12B reference is 36-48 GB; refuse to load it into less than this


def metrics(served, ref, margin):
    """served: [{"gold", "top1"}], ref: [{"gold", "top1", "margin"}], one entry per prompt, aligned positions."""
    cat = lambda rows, k: np.concatenate([np.asarray(r[k]) for r in rows])  # noqa: E731
    d = np.abs(cat(served, "gold") - cat(ref, "gold"))
    sure = cat(ref, "margin") > margin
    return {"mean_abs": float(d.mean()), "p99_abs": float(np.percentile(d, 99)), "max_abs": float(d.max()),
            "top1_agreement": float((cat(served, "top1") == cat(ref, "top1"))[sure].mean()),
            "top1_positions": int(sure.sum()), "positions": int(d.size)}


def tolerance(floor, start):
    """max(2 x measured floor, starting values); the top-1 rule is fixed."""
    return {"mean_abs": max(2 * floor["mean_abs"], start["mean_abs"]),
            "p99_abs": max(2 * floor["p99_abs"], start["p99_abs"]),
            "top1_agreement": start["top1_agreement"], "top1_margin": start["top1_margin"]}


def passes(m, tol):
    """Metrics equal to the tolerance pass (<=, >=)."""
    return bool(m["mean_abs"] <= tol["mean_abs"] and m["p99_abs"] <= tol["p99_abs"]
                and m["top1_agreement"] >= tol["top1_agreement"])


def mean_abs(a, b):
    return float(np.mean([abs(x - y) for ra, rb in zip(a, b) for x, y in zip(ra["gold"], rb["gold"])]))


def build(cand, parts, variant, b_std):
    """Stand-ins at r=32, alpha=64 (D-12) and the served adapter for the variant. Returns ({name: dir}, served name)."""
    from experiments.spikes.serving import adapters
    root = ART / "adapters" / cand / f"d10_b{b_std}"
    dirs = {n: root / n for n in {"t1", *parts}}
    for n, d in dirs.items():
        if not (d / "adapter_model.safetensors").exists():
            adapters.make_dummy(cand, d, 32, 64, SEEDS[n], b_std)
    if len(parts) == 1:
        return dirs, next(iter(parts))
    adapters.cat_merge([(dirs[n], w) for n, w in parts.items()], root / variant)
    return dict(dirs, **{variant: root / variant}), variant


def served(cand, mods, texts, cfg):
    """{model: [{"ids", "gold", "top1"}]} for base and every adapter in mods. The server is stopped on return."""
    image = server.start("vllm_primary", cand, mods, max_lora_rank=128, max_loras=2, max_cpu_loras=4)
    try:
        out = {m: server.prompt_logprobs(m, texts, cfg["top_k"], cfg["positions"], full=True) for m in ["base", *mods]}
    finally:
        server.stop()
    return image, out


def load(cand):
    """The fp32 HF model and a scorer giving rows {"gold", "top1", "margin"} for token-id sequences."""
    import torch
    import transformers

    from experiments.spikes.serving import adapters

    name = server.load_config()["server"]["container_name"]
    assert not server._docker("ps", "-q", "--filter", f"name={name}").stdout.strip(), "the server is still running"
    free = int(next(x for x in open("/proc/meminfo") if x.startswith("MemAvailable")).split()[1]) / 2**20
    assert free >= MIN_FREE_GB, f"only {free:.0f} GiB available; the fp32 reference needs {MIN_FREE_GB}"
    _, path = adapters.candidate(cand)
    cls = getattr(transformers, transformers.AutoConfig.from_pretrained(path).architectures[0])  # as make_dummy
    model = cls.from_pretrained(path, dtype=torch.float32, device_map="cuda").eval()

    @torch.no_grad()
    def score(ids):
        rows = []
        for seq in ids:
            lp = torch.log_softmax(model(input_ids=torch.tensor([seq], device="cuda")).logits[0, :-1].float(), -1)
            top = lp.topk(2, -1)
            rows.append({"gold": lp[torch.arange(len(seq) - 1), torch.tensor(seq[1:], device="cuda")].tolist(),
                         "top1": top.indices[:, 0].tolist(), "margin": (top.values[:, 0] - top.values[:, 1]).tolist()})
        return rows

    return model, score


def add_deltas(model, deltas, sign=1.0, only=None):
    """weight += sign * w * (alpha / r) * B @ A in fp32 for every (adapter dir, w); `only` is a module-name regex."""
    import torch
    from safetensors.torch import load_file

    with torch.no_grad():
        for d, w in deltas:
            sd, c = load_file(d / "adapter_model.safetensors"), json.loads((d / "adapter_config.json").read_text())
            for k in (k for k in sd if ".lora_A." in k):
                module = k.removeprefix("base_model.model.").split(".lora_A.")[0]
                if only and not re.search(only, module):
                    continue
                weight = model.get_submodule(module).weight
                delta = sd[k.replace(".lora_A.", ".lora_B.")].to("cuda", torch.float32) @ sd[k].to("cuda", torch.float32)
                assert weight.dtype == torch.float32 and weight.shape == delta.shape, k
                weight += sign * w * c["lora_alpha"] / c["r"] * delta


def reference(cand, ids, deltas):
    """fp32 HF rows for the base, then for the base with every delta added in fp32 (never rounded to bf16)."""
    model, score = load(cand)
    base = score(ids)
    add_deltas(model, deltas)
    return base, score(ids)


GROUPS = {"attention": r"\.(q_proj|k_proj|v_proj|o_proj)$", "mlp": r"\.(gate_proj|up_proj|down_proj)$",
          "gdn_in_proj_qkv": r"\.in_proj_qkv$", "gdn_in_proj_z": r"\.in_proj_z$", "gdn_out_proj": r"\.out_proj$"}


def diagnose(candidate, variant, b_std):
    """Not part of the pass rule. Reads the cached served rows and asks whether the server skipped a module group:
    a reference that leaves the skipped group out would sit closer to the served adapter than the full reference.
    Also compares the served Tier-1-only adapter with a Tier-1-only reference (no composition involved)."""
    cfg = server.load_config()["d10"]
    s = json.loads((ART / "d10" / f"{variant}_b{b_std}_n{cfg['n_prompts']}_served.json").read_text())["out"]
    parts, root, margin = VARIANTS[variant], ART / "adapters" / candidate / f"d10_b{b_std}", cfg["start_tolerance"]["top1_margin"]
    name = variant if len(parts) > 1 else next(iter(parts))
    deltas, ids = [(root / p, w) for p, w in parts.items()], [r["ids"] for r in s["base"]]
    model, score = load(candidate)
    add_deltas(model, deltas)
    out = {"candidate": candidate, "variant": variant, "b_std": b_std, "served_vs_full_reference": metrics(s[name], score(ids), margin),
           "served_vs_reference_without": {}}
    for g, rx in GROUPS.items():
        add_deltas(model, deltas, -1.0, rx)
        out["served_vs_reference_without"][g] = metrics(s[name], score(ids), margin)
        add_deltas(model, deltas, 1.0, rx)
    add_deltas(model, [d for d in deltas if d[0].name != "t1"], -1.0)
    out["served_t1_vs_t1_only_reference"] = metrics(s["t1"], score(ids), margin)
    (ART / "d10" / f"diagnose_{variant}_b{b_std}.json").write_text(json.dumps(out, indent=2) + "\n")
    return out


def run(candidate, variant, n_prompts=None, b_std=None, write=True, skip_served=False):
    full = server.load_config()
    cfg = full["d10"]
    cand = next(c for c in full["candidates"] if c["name"] == candidate)
    n, b_std, parts, start = n_prompts or cfg["n_prompts"], b_std or cfg["b_std"], VARIANTS[variant], cfg["start_tolerance"]
    # 1.5x the words: a tokenizer that packs more words per token than the calibrated one still fills every position
    path = bench.prompts(cfg["seed"], cfg["n_prompts"], int(cfg["positions"] * 1.5), ART / "d10_prompts.jsonl")
    texts = [json.loads(x)["prompt"] for x in path.read_text().splitlines()][:n]
    dirs, name = build(candidate, parts, variant, b_std)
    cache = ART / "d10" / f"{variant}_b{b_std}_n{n}_served.json"
    if not (skip_served and cache.exists()):
        image, out = served(candidate, {"t1": dirs["t1"], name: dirs[name]}, texts, cfg)
        cache.parent.mkdir(parents=True, exist_ok=True)
        cache.write_text(json.dumps({"image": image, "out": out}))
    image, s = (lambda c: (c["image"], c["out"]))(json.loads(cache.read_text()))
    ids = [r["ids"] for r in s["base"]]
    assert all(len(x) == cfg["positions"] for x in ids), "a prompt is shorter than d10.positions tokens"
    hf_base, hf_comp = reference(candidate, ids, [(dirs[p], w) for p, w in parts.items()])
    cache.with_name(cache.name.replace("_served", "_reference")).write_text(json.dumps({"base": hf_base, "composed": hf_comp}))

    floor = metrics(s["base"], hf_base, start["top1_margin"])
    tol = tolerance(floor, start)
    m = metrics(s[name], hf_comp, start["top1_margin"])
    neg = metrics(s["t1"], hf_comp, start["top1_margin"])
    effect, wide = mean_abs(hf_comp, hf_base), max(start["top1_margin"], 2 * floor["p99_abs"])
    rec = {"provisional": True, "candidate": candidate, "revision": cand["revision"], "image": image,
           "served_quantization": full["server"]["quantization"], "reference": "transformers fp32, deltas added in fp32",
           "parts": parts, "served_adapter": name, "served_rank": 32 * len(parts), "max_lora_rank": 128, "b_std": b_std,
           "n_prompts": n, "positions_per_prompt": cfg["positions"],
           "floor": floor, "tolerance": tol, "metrics": m, "pass": passes(m, tol),
           "power": {"effect_mean_abs": effect, "required": cfg["power_factor"] * floor["mean_abs"],
                     "ok": effect >= cfg["power_factor"] * floor["mean_abs"]},
           "canary": mean_abs(s[name], s["base"]) > floor["mean_abs"], "canary_mean_abs": mean_abs(s[name], s["base"]),
           "negative_control": {"served": "t1", "expected": False, "passed": passes(neg, tol), "metrics": neg},
           # Diagnostic only, fixed before any run and never part of `pass`: the same top-1 rule on positions whose
           # reference margin exceeds 2 x floor p99, where serving noise alone cannot flip the top token.
           "diagnostic_top1_wide_margin": {"margin": wide, "floor": metrics(s["base"], hf_base, wide)["top1_agreement"],
                                           "composed": metrics(s[name], hf_comp, wide)["top1_agreement"]}}
    if write:
        out_path = RESULTS / "d10.json"
        res = json.loads(out_path.read_text()) if out_path.exists() else {}
        old = res.get(variant)
        if old:  # every earlier attempt stays on record: the plan raises b_std after a failed power check
            rec["earlier_attempts"] = old.get("earlier_attempts", []) + [
                {k: old[k] for k in ("b_std", "floor", "power", "metrics", "pass", "canary_mean_abs")}]
        res[variant] = rec
        out_path.write_text(json.dumps(res, indent=2) + "\n")
    return rec


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--candidate", required=True)
    ap.add_argument("--variant", required=True, choices=sorted(VARIANTS))
    ap.add_argument("--n-prompts", type=int)
    ap.add_argument("--b-std", type=float, help="overrides d10.b_std after a failed power check")
    ap.add_argument("--skip-served", action="store_true", help="reuse the cached served log-probabilities")
    ap.add_argument("--diagnose", action="store_true", help="leave-one-module-group-out references; no server, no result file")
    a = ap.parse_args()
    if a.diagnose:
        print(json.dumps(diagnose(a.candidate, a.variant, a.b_std or server.load_config()["d10"]["b_std"]), indent=2))
        return 0
    print(json.dumps(run(a.candidate, a.variant, a.n_prompts, a.b_std, skip_served=a.skip_served), indent=2))
    return 0


if __name__ == "__main__":
    sys.exit(main())
