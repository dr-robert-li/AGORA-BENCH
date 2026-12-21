"""SETUP-01: schema and invariants of the two model lock files. Local files are checked by verify_pins, not here."""
import re
from pathlib import Path

import yaml

CONFIGS = Path(__file__).resolve().parents[1] / "configs"
LOCK = yaml.safe_load((CONFIGS / "models.lock.yaml").read_text())
SYNTH = yaml.safe_load((CONFIGS / "synthesizers.yaml").read_text())
HEX40, HEX64 = re.compile(r"^[0-9a-f]{40}$"), re.compile(r"^[0-9a-f]{64}$")


def test_seven_citizens_of_distinct_lineage_with_one_default_base_and_one_pilot():
    cit = LOCK["citizens"]
    assert len(cit) == 7 and len({c["lineage"] for c in cit}) == 7 and len({c["repo"] for c in cit}) == 7
    assert [c["name"] for c in cit if c["default_base"]] == ["gemma4_e4b"]
    assert [c["name"] for c in cit if c["pilot"]] == ["gemma4_e4b"]
    assert [c["name"] for c in cit if c["fallback_base"]] == ["qwen35_9b"]


def test_every_citizen_pins_revision_weights_tokenizer_and_target_modules():
    for c in LOCK["citizens"]:
        assert HEX40.match(c["revision"]) and c["lora_target_modules"]
        names = {f["name"] for f in c["files"]}
        assert {"tokenizer.json", "tokenizer_config.json", "config.json"} <= names, c["name"]
        weights = {n for n in names if n.endswith(".safetensors")}
        assert weights and weights <= set(c["hub_checked_files"]), c["name"]
        assert all(HEX64.match(f["sha256"]) and f["size"] > 0 for f in c["files"])
    assert set(LOCK["libs"]) == {"transformers", "tokenizers"}


def test_three_synthesizers_pinned_and_none_is_a_citizen_repo():
    syn = SYNTH["synthesizers"]
    assert len(syn) == 3 and (CONFIGS.parent / LOCK["synthesizers_lock"]).samefile(CONFIGS / "synthesizers.yaml")
    for s in syn:
        assert HEX40.match(s["revision"]) and HEX40.match(s["gguf_revision"])
        assert s["files"] and all(HEX64.match(f["sha256"]) for f in s["files"])
    # No synthesizer repository is a citizen repository. Qwen4 shares a lab with Qwen3.5 and not a lineage
    # (SELECTION.md Addendum 8); lineage itself is a ruling on record, not something this test can derive.
    assert not {s["repo"] for s in syn} & {c["repo"] for c in LOCK["citizens"]}
