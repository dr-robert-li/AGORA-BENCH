"""Dummy LoRA adapters with the planned shapes (D-12), exact offline composition (D-22) and the D-20 variant set.

Train group (torch, peft, safetensors). PEFT is used to read the real adapter key names and shapes, and as the
test oracle for cat composition (tests/test_compose.py); this module never calls PEFT's merge.
safetensors only: no torch.load of pickles (T-01-07).
"""
import argparse
import functools
import itertools
import json
import os
import sys
from pathlib import Path

import numpy as np
import torch
import yaml
from safetensors.torch import load_file, save_file

ROOT = Path(__file__).resolve().parents[3]
ART = ROOT / "artifacts" / "spike"


def candidate(name):
    cfg = yaml.safe_load((ROOT / "configs" / "serving.yaml").read_text())
    models = Path(os.environ.get("AGORA_MODELS_DIR", cfg["models_dir"])).expanduser()
    c = next(c for c in cfg["candidates"] if c["name"] == name)
    return c, models / c["local_dir"]


@functools.lru_cache
def _shapes(cand, rank, alpha):
    """({key: shape}, LoraConfig) PEFT would train for this candidate. Cached: a batch builds the model once."""
    from peft import LoraConfig, get_peft_model, get_peft_model_state_dict
    import transformers

    cand, path = candidate(cand)
    trc = cand["trust_remote_code"]
    cfg = transformers.AutoConfig.from_pretrained(path, trust_remote_code=trc)
    # The architecture named in config.json decides the key prefixes PEFT writes (Pitfall 6);
    # the Auto CausalLM mapping would silently pick a different class for the multimodal families.
    cls = getattr(transformers, cfg.architectures[0], None) or transformers.AutoModelForCausalLM
    with torch.device("meta"):  # shapes only; no weights are loaded
        model = cls._from_config(cfg) if hasattr(cls, "_from_config") else cls.from_config(cfg, trust_remote_code=trc)
    lc = LoraConfig(r=rank, lora_alpha=alpha, target_modules=cand["target_modules"], lora_dropout=0.0,
                    bias="none", use_rslora=False, base_model_name_or_path=str(path))
    return {k: tuple(v.shape) for k, v in get_peft_model_state_dict(get_peft_model(model, lc)).items()}, lc


def make_dummy(cand, out_dir, rank=32, alpha=64, seed=0, b_std=0.002):
    """Write a random adapter with the key names and shapes PEFT would train for this candidate."""
    shapes, lc = _shapes(cand, rank, alpha)
    tensors = {}
    for k, name in enumerate(sorted(shapes)):
        rng = np.random.default_rng(np.random.SeedSequence([seed, k]))
        shape = shapes[name]
        std = 1 / np.sqrt(shape[1]) if ".lora_A." in name else b_std  # A: (r, in)  B: (out, r)
        tensors[name] = torch.from_numpy(rng.normal(0, std, shape).astype(np.float32)).to(torch.bfloat16)
    out = Path(out_dir)
    out.mkdir(parents=True, exist_ok=True)
    save_file(tensors, out / "adapter_model.safetensors", metadata={"format": "pt"})
    lc.save_pretrained(out)
    return out


def _check(parts):
    keys = set(parts[0][0])
    for sd, c, _ in parts:
        if set(sd) != keys:
            raise ValueError("adapters have different tensor keys")
        if c.get("use_rslora") or c.get("use_dora") or c.get("lora_bias"):
            raise ValueError("rslora, DoRA and lora bias are not composable (vLLM rejects DoRA and lora bias)")
        if c.get("rank_pattern") or c.get("alpha_pattern"):
            raise ValueError("per-module rank/alpha patterns are not supported")
        if any(k.endswith(".bias") for k in sd):
            raise ValueError("adapter carries a bias tensor")
        if c["target_modules"] != parts[0][1]["target_modules"]:
            raise ValueError("adapters target different modules")


def cat_factors(parts):
    """parts: [(state_dict, config, weight)]. Returns merged A (concat dim 0, scaled) and B (concat dim 1).

    B_cat @ A_cat = sum_i w_i * (alpha_i / r_i) * B_i @ A_i exactly (PEFT combination_type="cat").
    """
    _check(parts)
    dt = torch.float64 if all(t.dtype == torch.float64 for t in parts[0][0].values()) else torch.float32
    out = {}
    for k in parts[0][0]:
        if ".lora_A." in k:
            out[k] = torch.cat([sd[k].to(dt) * w * c["lora_alpha"] / c["r"] for sd, c, w in parts], 0)
        else:
            out[k] = torch.cat([sd[k].to(dt) for sd, _, _ in parts], 1)
    return out


def cat_merge(parts, out_dir, dtype=torch.bfloat16):
    """parts: [(adapter_dir, weight)]. Writes one ordinary adapter of rank sum(r_i) and scaling 1."""
    loaded = [(load_file(Path(d) / "adapter_model.safetensors"), json.loads((Path(d) / "adapter_config.json").read_text()), w)
              for d, w in parts]
    merged = cat_factors(loaded)
    r = sum(c["r"] for _, c, _ in loaded)
    out = Path(out_dir)
    out.mkdir(parents=True, exist_ok=True)
    save_file({k: v.to(dtype).contiguous() for k, v in merged.items()}, out / "adapter_model.safetensors",
              metadata={"format": "pt"})
    (out / "adapter_config.json").write_text(json.dumps(dict(loaded[0][1], r=r, lora_alpha=r, use_rslora=False), indent=2))
    return out


def variants(t1_dir, t2_dirs, out_root, grid=(0.25, 0.5, 0.75), with_tier1=True):
    """D-20 set: len(t2) pure variants plus soups of every pair at each grid weight (5 + 30 = 35 for five T2)."""
    base = [(t1_dir, 1.0)] if with_tier1 else []
    out = Path(out_root)
    made = []
    for k, t2 in enumerate(t2_dirs):
        made.append(cat_merge(base + [(t2, 1.0)], out / f"v_pure_{k}"))
    for a, b in itertools.combinations(range(len(t2_dirs)), 2):
        for w in grid:
            made.append(cat_merge(base + [(t2_dirs[a], w), (t2_dirs[b], 1 - w)], out / f"v_soup_{a}_{b}_{round(w * 100)}"))
    return made


def main():
    ap = argparse.ArgumentParser()
    sub = ap.add_subparsers(dest="cmd", required=True)
    m = sub.add_parser("make")
    m.add_argument("--candidate", required=True)
    m.add_argument("--rank", type=int, default=32)
    m.add_argument("--alpha", type=int, default=64)
    m.add_argument("--count", type=int, default=1)
    m.add_argument("--seed", type=int, default=0)
    m.add_argument("--b-std", type=float, default=0.002)
    m.add_argument("--out", required=True, help="directory; adapters are written as <out>/<name>")
    m.add_argument("--name", default="a{k}", help="per-adapter directory name; 'r4_{k:03d}' gives r4_000..r4_499")
    g = sub.add_parser("merge")
    g.add_argument("--part", action="append", required=True, help="dir:weight")
    g.add_argument("--out", required=True)
    v = sub.add_parser("variants")
    v.add_argument("--t1")
    v.add_argument("--t2", nargs="+", required=True)
    v.add_argument("--out", required=True)
    a = ap.parse_args()
    if a.cmd == "make":
        for k in range(a.count):
            print(make_dummy(a.candidate, Path(a.out) / a.name.format(k=k), a.rank, a.alpha, a.seed + k, a.b_std))
    elif a.cmd == "merge":
        print(cat_merge([(p.rsplit(":", 1)[0], float(p.rsplit(":", 1)[1])) for p in a.part], a.out))
    else:
        print(len(variants(a.t1, a.t2, a.out, with_tier1=a.t1 is not None)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
