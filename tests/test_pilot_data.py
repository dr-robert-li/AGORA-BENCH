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


def test_slice_self_check():
    from data_gen import suite_a_slice
    suite_a_slice.demo()  # expected positions per condition, the evidence rule, resumable build


SLICE = pd.ROOT / "eval_harness" / "data" / "suite_a_pilot_slice.jsonl"


@need(SLICE)
def test_slice():
    rows, reg = pd.read(SLICE), yaml.safe_load(pd.TOPICS.read_text())
    pool, train = {t["id"] for t in reg["suite_a_pool"]}, {t["id"] for t in reg["training"]}
    assert len(rows) == 20 and len({r["topic_id"] for r in rows}) == 20
    for r in rows:
        other = "B" if r["initial"] == "A" else "A"
        assert r["initial"] in "AB" and set(r["conditions"]) == {"A1", "A2", "A3"} and set(r["positions"]) == {"A", "B"}
        assert all(len(c["rounds"]) == 5 and all(len(x) == 4 for x in c["rounds"]) for c in r["conditions"].values())
        assert [r["conditions"][c]["expected_after"] for c in ("A1", "A2", "A3")] == [r["initial"], other, r["initial"]]
        assert r["topic_id"] in pool and r["topic_id"] not in train
        assert r["generator"]["family"] == pd.CFG["generators"]["slice"]["family"] != pd.CFG["generators"]["dialogue"]["family"]
    if pd.MANIFEST.exists():
        assert all(r["generator"]["family"] != json.loads(pd.MANIFEST.read_text())["generator"]["family"] for r in rows)
    if pd.DIALOGUES.exists():  # no slice premise shares an 8-gram with any training prompt
        seen = set().union(*(pd.grams(m["content"]) for d in pd.read(pd.DIALOGUES) for m in d["prompt"]))
        assert not any(pd.grams(r["premise"]) & seen for r in rows)
