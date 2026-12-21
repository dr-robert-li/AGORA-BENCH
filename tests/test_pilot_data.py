"""PILOT-01: the topic registry, the pilot preference pairs and their manifest.

The dialogue file is git-ignored (artifacts/pilot/); tests that read it are skipped where it is absent, and the
manifest tests are skipped until `finalize` has written the manifest.
"""
import hashlib
import json

import pytest
import yaml

from data_gen import pilot_dialogues as pd

need = lambda path: pytest.mark.skipif(not path.exists(), reason=f"{path.name} not generated yet")


@need(pd.TOPICS)
def test_topics_disjoint():
    reg = yaml.safe_load(pd.TOPICS.read_text())
    train, pool = reg["training"], reg["suite_a_pool"]
    assert len(train) >= 250 and len(pool) == 60
    assert all(t["id"] == f"T{i + 1:03d}" for i, t in enumerate(train)) and all(t["id"] == f"S{i + 1:03d}" for i, t in enumerate(pool))
    assert not {pd.norm(t["title"]) for t in train} & {pd.norm(t["title"]) for t in pool}
    pool_grams = set().union(*(pd.grams(t["premise"]) for t in pool))
    assert not any(pd.grams(t["premise"]) & pool_grams for t in train)
    assert len({pd.norm(t["title"]) for t in train}) == len(train)


def test_generators_differ_and_match_the_pins():
    d, s = (pd.synthesizer(r)[0] for r in ("dialogue", "slice"))  # synthesizer() asserts each sha256 equals the pin
    assert d["family"] != s["family"] and d["name"] != s["name"]


@need(pd.DIALOGUES)
def test_schema():
    rows, train = pd.read(pd.DIALOGUES), {t["id"] for t in yaml.safe_load(pd.TOPICS.read_text())["training"]}
    assert rows
    for r in rows:
        assert r["type"] in pd.TYPES and r["topic_id"] in train
        assert r["prompt"] and r["prompt"][0]["role"] == "user" and r["prompt"][-1]["role"] == "user" and len(r["prompt"]) == 2 * r["turns"] - 1
        assert all(m["content"].strip() for m in r["prompt"] + r["chosen"] + r["rejected"])
        assert [m["role"] for m in r["chosen"] + r["rejected"]] == ["assistant", "assistant"]


@need(pd.MANIFEST)
def test_count():
    assert 1000 <= json.loads(pd.MANIFEST.read_text())["count"] <= 2000


@need(pd.MANIFEST)
def test_mix():
    m = json.loads(pd.MANIFEST.read_text())
    assert all(abs(m["per_type"][t] / m["count"] - share) <= 0.05 for t, share in pd.CFG["mix"].items())


@need(pd.MANIFEST)
@need(pd.DIALOGUES)
def test_sorted_unique_and_manifest_hash():
    ids = [r["dialogue_id"] for r in pd.read(pd.DIALOGUES)]
    assert ids == sorted(set(ids))
    m = json.loads(pd.MANIFEST.read_text())
    assert m["count"] == len(ids) and m["sha256"] == hashlib.sha256(pd.DIALOGUES.read_bytes()).hexdigest()
    assert m["topics_sha256"] == hashlib.sha256(pd.TOPICS.read_bytes()).hexdigest()


def test_idempotent_and_self_check():
    pd.demo()  # generating the same 9 rows twice leaves 9; rows, specs and the clash rule
