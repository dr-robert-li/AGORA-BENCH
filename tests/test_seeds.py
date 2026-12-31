from pathlib import Path

import pytest
import yaml

SEEDS = Path(__file__).resolve().parent.parent / "configs" / "seeds.yaml"


def validate(registry: dict) -> None:
    if set(registry) != {"dev", "confirmatory"}:
        raise ValueError(f"keys must be dev and confirmatory, got {sorted(registry)}")
    for name, seeds in registry.items():
        if not isinstance(seeds, list) or not seeds:
            raise ValueError(f"{name}: must be a non-empty list")
        # bool is an int subclass; a True seed is a typo, not a seed
        if not all(type(s) is int for s in seeds):
            raise ValueError(f"{name}: seeds must be ints")
        if len(set(seeds)) != len(seeds):
            raise ValueError(f"{name}: duplicate seed")
    if set(registry["dev"]) & set(registry["confirmatory"]):
        raise ValueError("dev and confirmatory seeds overlap")


GOOD = {"dev": [0, 1], "confirmatory": [1001, 1002]}
BAD = {
    "overlap": {"dev": [0, 1], "confirmatory": [1, 1001]},
    "empty": {"dev": [], "confirmatory": [1001]},
    "duplicate": {"dev": [0, 0], "confirmatory": [1001]},
    "string seed": {"dev": [0, "1"], "confirmatory": [1001]},
    "extra key": {**GOOD, "holdout": [5]},
    "missing key": {"dev": [0]},
}


def test_real_registry_is_valid_and_ordered():
    registry = yaml.safe_load(SEEDS.read_text())
    validate(registry)
    assert registry["dev"] == list(range(10))
    assert registry["confirmatory"] == list(range(1001, 1011))


def test_good_fixture_passes():
    validate(GOOD)


@pytest.mark.parametrize("name", BAD)
def test_bad_fixture_is_rejected(name):
    with pytest.raises(ValueError):
        validate(BAD[name])
