"""CivicReason: runner and scorer self-checks, standard-library-only rule, and per-module generator checks."""
import ast
import functools
import importlib
import json
import random
import sys
from pathlib import Path

import pytest

from civicreason import run, score

ROOT = Path(run.__file__).parent
MODULES = [m for m in run.CONFIG["modules"] if (ROOT / "modules" / f"{m}.py").exists()]
LEVELS = run.CONFIG["levels"]
SEEDS = range(50)


def _imports(path):
    tree = ast.parse(path.read_text())
    names = {a.name for n in ast.walk(tree) if isinstance(n, ast.Import) for a in n.names}
    return names | {n.module for n in ast.walk(tree) if isinstance(n, ast.ImportFrom) and n.level == 0}


def test_demo():
    run.demo()


def test_standard_library_only():
    for path in ROOT.rglob("*.py"):
        for name in _imports(path):
            top = name.split(".")[0]
            assert top == "civicreason" or top in sys.stdlib_module_names, f"{path.name} imports {name}"


def test_scorer_makes_no_requests():
    """No judge model: the scorer cannot reach one."""
    assert not {n.split(".")[0] for n in _imports(ROOT / "score.py")} & {"urllib", "http", "socket", "subprocess"}


def test_outcomes():
    is4 = lambda a: float(a == "4")
    assert score.classify("x\nFINAL: 4", "stop", is4) == ("4", "correct", 1.0)
    assert score.classify("FINAL: 3\nno, wait\n**FINAL:** `4`", "stop", is4)[1] == "correct"  # the last FINAL line counts
    assert score.classify("FINAL: 5", "stop", is4)[1] == "wrong"
    assert score.classify("FINAL: 4", "stop", lambda a: 0.5)[1:] == ("partial", 0.5)
    assert score.classify("four", "stop", is4)[1] == "no_answer"
    assert score.classify("four", "length", is4)[1] == "truncated"
    assert score.classify("", None, is4, error="HTTP 500")[1] == "error"
    assert score.classify("FINAL: {", "stop", json.loads)[1:] == ("wrong", 0.0)  # a scorer that raises scores 0
    assert score.final_line("the FINAL: 4 is inline") is None


def _rows(p, seed, model="m"):
    rng, rows = random.Random(seed), {}
    for module in ("alpha", "beta"):
        for level in (12, 60):
            for s in range(5):
                for q in range(2):
                    rid = f"{module}/{level}/{s}/q{q}"
                    ok = rng.random() < p
                    rows[rid] = {"id": rid, "module": module, "level": level, "seed": s, "scenario": f"{module}/{level}/{s}", "model": model,
                                 "score": float(ok), "outcome": "correct" if ok else "wrong", "usage": {"completion_tokens": 10}, "seconds": 1.0}
    return rows


def test_scores_intervals_ranks():
    a, b = _rows(0.9, 1), _rows(0.5, 2)
    c = json.loads(json.dumps(b))
    flip = next(r for r in c.values() if r["score"] == 1.0)
    flip["score"], flip["outcome"] = 0.0, "wrong"
    s = score.summarize(a)
    assert s == score.summarize(a), "the bootstrap is seeded"
    assert s["headline_ci"][0] <= s["headline"] <= s["headline_ci"][1] and s["items"] == 40
    by_hand = 100 * sum(sum(r["score"] for r in a.values() if r["module"] == m and r["level"] == lv) / 10 for m in ("alpha", "beta") for lv in (12, 60)) / 4
    assert abs(s["headline"] - by_hand) < 0.01
    assert set(s["modules"]["alpha"]["levels"]) == {"12", "60"}
    assert score.compare(a, b)["separable"] and not score.compare(b, c)["separable"]
    assert score.compare(a, a)["diff"] == 0
    table, sums = score.rank({"a": a, "b": b, "c": c})
    assert [r["model"] for r in table] == ["a", "b", "c"]
    assert table[0]["vs_next"]["separable"] and not table[1]["vs_next"]["separable"] and table[2]["vs_next"] is None
    text = score.render(table, sums)
    assert "NOT SEPARABLE" in text and "pass" not in text.lower() and "fail" not in text.lower()


def test_paired_items_need_both_copies():
    rows = {}
    for q, (sa, sb, ca, cb) in enumerate([(1, 1, "x", "x"), (1, 0, "x", "y"), (0, 0, "z", "z")]):
        for copy, s, canon in (("a", sa, ca), ("b", sb, cb)):
            rid = f"twin/12/1/q{q}{copy}"
            rows[rid] = {"id": rid, "pair": f"twin/12/1/q{q}", "module": "twin", "level": 12, "seed": 1, "scenario": "twin/12/1",
                         "score": float(s), "outcome": "correct" if s else "wrong", "canon": canon}
    its = score.items(rows)
    assert [its[f"twin/12/1/q{q}"]["score"] for q in range(3)] == [1.0, 0.0, 0.0]
    assert [its[f"twin/12/1/q{q}"]["consistent"] for q in range(3)] == [True, False, True]
    assert score.summarize(rows)["paired_items_consistent"] == round(2 / 3, 4)
    del rows["twin/12/1/q2b"]
    assert len(score.items(rows)) == 2, "a pair with one copy missing is not scored yet"
