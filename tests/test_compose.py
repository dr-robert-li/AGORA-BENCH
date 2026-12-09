"""cat_merge composes LoRA adapters exactly; PEFT's own cat method is the oracle (CPU only)."""
import json

import pytest

torch = pytest.importorskip("torch")
peft = pytest.importorskip("peft")
from safetensors.torch import load_file  # noqa: E402
from transformers import LlamaConfig, LlamaForCausalLM  # noqa: E402

from experiments.spikes.serving.adapters import cat_factors, cat_merge, variants  # noqa: E402

TARGETS = ["q_proj", "k_proj", "v_proj", "o_proj", "gate_proj", "up_proj", "down_proj"]
CFG = LlamaConfig(hidden_size=32, intermediate_size=64, num_hidden_layers=2, num_attention_heads=4,
                  num_key_value_heads=4, vocab_size=128)


def tiny_adapters(tmp_path, specs):
    """specs: [(rank, alpha)]. Returns the PEFT model holding them as adapters a0, a1, ... and their dirs."""
    torch.manual_seed(0)
    model = None
    for i, (r, alpha) in enumerate(specs):
        lc = peft.LoraConfig(r=r, lora_alpha=alpha, target_modules=TARGETS, init_lora_weights=False)
        if model is None:
            model = peft.get_peft_model(LlamaForCausalLM(CFG), lc, adapter_name=f"a{i}")
        else:
            model.add_adapter(f"a{i}", lc)
    model.save_pretrained(tmp_path, selected_adapters=[f"a{i}" for i in range(len(specs))])
    return model, [tmp_path / f"a{i}" for i in range(len(specs))]


def peft_deltas(model, name):
    return {n: m.lora_B[name].weight @ m.lora_A[name].weight * m.scaling[name]
            for n, m in model.named_modules() if hasattr(m, "lora_A") and name in m.lora_A}


def merged_deltas(out_dir):
    sd = load_file(out_dir / "adapter_model.safetensors")
    cfg = json.loads((out_dir / "adapter_config.json").read_text())
    scale = cfg["lora_alpha"] / cfg["r"]
    return {k.removesuffix(".lora_A.weight"): sd[k.replace("lora_A", "lora_B")] @ sd[k] * scale
            for k in sd if ".lora_A." in k}


@pytest.mark.parametrize("weights", [(1.0, 1.0), (1.0, 0.25, 0.75)])
def test_cat_factors_equals_weighted_sum(weights):
    g = torch.Generator().manual_seed(1)
    ranks, alphas = (32, 32, 16)[: len(weights)], (64, 32, 8)[: len(weights)]
    parts = []
    for r, a, w in zip(ranks, alphas, weights):
        sd = {"m.lora_A.weight": torch.randn(r, 40, dtype=torch.float64, generator=g),
              "m.lora_B.weight": torch.randn(24, r, dtype=torch.float64, generator=g)}
        parts.append((sd, {"r": r, "lora_alpha": a, "target_modules": ["m"]}, w))
    out = cat_factors(parts)
    want = sum(w * (c["lora_alpha"] / c["r"]) * sd["m.lora_B.weight"] @ sd["m.lora_A.weight"] for sd, c, w in parts)
    got = out["m.lora_B.weight"] @ out["m.lora_A.weight"]
    assert out["m.lora_A.weight"].dtype == torch.float64
    assert torch.linalg.norm(got - want) / torch.linalg.norm(want) < 1e-6


@pytest.mark.parametrize("weights", [[1.0, 1.0], [0.25, 0.75]])
def test_cat_merge_matches_peft_cat_and_not_linear(tmp_path, weights):
    model, dirs = tiny_adapters(tmp_path / "src", [(4, 8), (4, 6)])
    model.add_weighted_adapter(["a0", "a1"], weights, "cat", combination_type="cat")
    model.add_weighted_adapter(["a0", "a1"], weights, "lin", combination_type="linear")
    cat_merge(list(zip(dirs, weights)), tmp_path / "out", dtype=torch.float32)
    mine, oracle, linear = merged_deltas(tmp_path / "out"), peft_deltas(model, "cat"), peft_deltas(model, "lin")
    assert mine and set(mine) == set(oracle)
    for n in mine:
        assert torch.allclose(mine[n], oracle[n], rtol=1e-6, atol=1e-7)
    # negative control (linear needs equal ranks, hence 4 and 4): linear is a rough approximation, so the comparison can fail
    assert any(not torch.allclose(mine[n], linear[n], rtol=1e-3, atol=1e-6) for n in mine)
    assert json.loads((tmp_path / "out" / "adapter_config.json").read_text())["r"] == 8


def test_cat_merge_rejects_unsafe_inputs():
    sd = {"m.lora_A.weight": torch.zeros(2, 4), "m.lora_B.weight": torch.zeros(4, 2)}
    cfg = {"r": 2, "lora_alpha": 4, "target_modules": ["m"]}
    ok = (sd, cfg, 1.0)
    cat_factors([ok, ok])
    other = {"n.lora_A.weight": torch.zeros(2, 4), "n.lora_B.weight": torch.zeros(4, 2)}
    for bad in [(other, cfg, 1.0), (sd, dict(cfg, use_rslora=True), 1.0), (sd, dict(cfg, use_dora=True), 1.0),
                (sd, dict(cfg, lora_bias=True), 1.0)]:
        with pytest.raises(ValueError):
            cat_factors([ok, bad])


@pytest.mark.parametrize("with_tier1,ranks", [(True, {2 + 2, 2 + 2 + 2}), (False, {2, 2 + 2})])
def test_variants_count_and_ranks(tmp_path, with_tier1, ranks):
    _, dirs = tiny_adapters(tmp_path / "src", [(2, 4)] * 6)  # T1 + five T2
    made = variants(dirs[0], dirs[1:], tmp_path / "v", with_tier1=with_tier1)
    assert len(made) == 35
    assert {json.loads((d / "adapter_config.json").read_text())["r"] for d in made} == ranks
    assert {d.name for d in made} >= {"v_pure_0", "v_soup_0_1_25", "v_soup_3_4_75"}
