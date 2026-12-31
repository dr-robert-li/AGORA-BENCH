"""PILOT-02: the pilot config copies the pinned pilot family, and the trained adapter is what the config asked for."""
import hashlib
import json
import os
import re
import struct
from pathlib import Path

import pytest
import yaml

ROOT = Path(__file__).resolve().parents[1]
CFG = yaml.safe_load((ROOT / "configs/train/pilot_tier1.yaml").read_text())
PILOT = next(c for c in yaml.safe_load((ROOT / "configs/models.lock.yaml").read_text())["citizens"] if c.get("pilot"))
ADAPTER = ROOT / os.environ.get("PILOT_ADAPTER_DIR", "artifacts/spike/pilot/tier1_adapter")
MANIFEST = ROOT / "experiments/pilot/adapter_manifest.json"
sha = lambda p: hashlib.sha256(Path(p).read_bytes()).hexdigest()


def test_config_copies_the_pinned_pilot_family():
    b = CFG["base"]
    assert (b["name"], b["repo"], b["revision"], b["local_dir"], b["trust_remote_code"]) == (
        PILOT["name"], PILOT["repo"], PILOT["revision"], PILOT["local_dir"], PILOT["trust_remote_code"])
    assert b["target_modules"] == PILOT["lora_target_modules"]
    assert CFG["lora"] == {"r": 32, "lora_alpha": 64, "dropout": 0.0} and CFG["dpo"]["beta"] == 0.1 and CFG["method"] == "DPO"
    assert CFG["dpo"]["max_length"] >= 2048 and CFG["dpo"]["max_length"] % 512 == 0
    assert CFG["data"]["sha256"] == json.loads((ROOT / "experiments/pilot/data_manifest.json").read_text())["sha256"]


def test_target_pattern_takes_projections_and_no_vision_or_audio_module():
    pat = re.compile(PILOT["lora_target_modules"])
    assert pat.fullmatch("model.language_model.layers.0.self_attn.q_proj") and pat.fullmatch("model.language_model.layers.3.mlp.up_proj")
    for name in ("model.vision_tower.encoder.layers.0.self_attn.q_proj", "model.audio_tower.layers.0.self_attn.k_proj",
                 "model.multi_modal_projector.up_proj"):
        assert not pat.fullmatch(name)


@pytest.mark.skipif(not (ADAPTER / "adapter_config.json").exists(), reason="adapter weights live in git-ignored artifacts/")
def test_adapter_is_what_the_config_asked_for():
    ac = json.loads((ADAPTER / "adapter_config.json").read_text())
    assert (ac["r"], ac["lora_alpha"], ac["use_rslora"], ac["bias"]) == (32, 64, False, "none") and not ac.get("use_dora")
    assert ac["target_modules"] == PILOT["lora_target_modules"]
    raw = (ADAPTER / "adapter_model.safetensors").open("rb")  # safetensors: 8-byte header length, then a JSON header
    keys = [k for k in json.loads(raw.read(struct.unpack("<Q", raw.read(8))[0])) if k != "__metadata__"]
    assert keys and not [k for k in keys if re.search("vision|audio|visual|multi_modal", k)]
    if MANIFEST.exists() and ADAPTER.name == Path(json.loads(MANIFEST.read_text())["adapter_dir"]).name:
        m = json.loads(MANIFEST.read_text())
        assert m["files"] == {f: sha(ADAPTER / f) for f in ("adapter_model.safetensors", "adapter_config.json")}
        assert m["config_sha256"] == sha(ROOT / "configs/train/pilot_tier1.yaml") and m["data_sha256"] == CFG["data"]["sha256"]
        assert m["method"] == "DPO" and m["canary"]["passed"] and m["gpu_hours"] > 0
