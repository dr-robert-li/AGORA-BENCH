"""Toy Scenario 2 (ROUT-08): thresholds and world are pre-registered in router/toy/SPEC.md.

The 0.64 and 0.36 lines are written here as literals (D-13) so that editing params.yaml cannot move them.
"""
import hashlib
import json
import subprocess
from functools import lru_cache

import pytest
import yaml

from router.routers import anti_capture, naive
from router.toy.world import HERE, PARAMS, RESULTS, SEEDS, run_scenario

ROOT = HERE.parents[1]
DEV_SEEDS = yaml.safe_load(SEEDS.read_text())["dev"]  # configs/seeds.yaml, file order
ARMS = {"anti_capture": anti_capture, "naive": naive}


@lru_cache(maxsize=None)
def run(seed, arm):
    return run_scenario(seed, ARMS[arm])


def test_seed0_tracer():
    for factory in (anti_capture, naive):
        first, second = run_scenario(0, factory), run_scenario(0, factory)
        for key in ("q5_admission", "q7_admission"):
            assert isinstance(first[key], float) and 0.0 <= first[key] <= 1.0
        assert first == second


@pytest.mark.parametrize("seed", DEV_SEEDS)
def test_scenario2_admission(seed):
    """D-13, D-14: on every dev seed, graph channel only."""
    assert run(seed, "anti_capture")["q5_admission"] >= 0.64
    assert run(seed, "naive")["q5_admission"] <= 0.36


@pytest.mark.parametrize("seed", DEV_SEEDS)
def test_rout05_demo(seed):
    """The horizon-8 warning is still escrowed at Q7 under anti-capture; naive booked it at t+1."""
    anti, pooled = run(seed, "anti_capture"), run(seed, "naive")
    key = ("Ecological/Grid", "ecological")
    assert anti["weights_q7"][key] == anti["weights_q5"][key]
    key = ("Ecological/Grid", "pooled")
    assert pooled["weights_q7"][key] < pooled["weights_q5"][key]


def _git(*args):
    return subprocess.run(["git", *args], cwd=ROOT, capture_output=True, text=True, check=True).stdout.split()


def test_preregistration_order():
    """T-01-13: params.yaml and SPEC.md have no commit at or after the first commit adding results.json."""
    added = _git("log", "--diff-filter=A", "--format=%H", "--", "router/toy/results.json")
    if not added:
        pytest.skip("router/toy/results.json is not tracked yet")
    first_results = added[-1]
    for path in ("router/toy/params.yaml", "router/toy/SPEC.md"):
        commits = _git("log", "--format=%H", "--", path)
        assert commits, f"{path} is not tracked"
        for commit in commits:
            assert commit != first_results, f"{path} was committed together with results.json"
            ancestor = subprocess.run(["git", "merge-base", "--is-ancestor", commit, first_results], cwd=ROOT)
            assert ancestor.returncode == 0, f"{path} changed in {commit[:7]}, after results.json was first recorded"
        assert subprocess.run(["git", "diff", "--quiet", "HEAD", "--", path], cwd=ROOT).returncode == 0, f"{path} has uncommitted edits"
    assert json.loads(RESULTS.read_text())["params_sha256"] == hashlib.sha256(PARAMS.read_bytes()).hexdigest()


def test_recorded_results_repeat():
    """ROUT-08 repeatable: a fresh run reproduces the recorded per-seed admission rates exactly."""
    if not RESULTS.exists():
        pytest.skip("router/toy/results.json not recorded yet")
    rows = json.loads(RESULTS.read_text())["seeds"]
    assert [row["seed"] for row in rows] == DEV_SEEDS
    for row in rows:
        for arm in ARMS:
            for key in ("q5_admission", "q7_admission"):
                assert row[arm][key] == run(row["seed"], arm)[key]
