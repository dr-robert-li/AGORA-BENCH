"""Toy Scenario 2 (ROUT-08). Two pre-registrations are on record:

- v1 (router/toy/SPEC.md, params.yaml, results.json): 4 warm-up quarters. FAILED on the naive side.
- v2 (router/toy/SPEC_v2.md, params_v2.yaml, results_v2.json): 18 warm-up quarters, nothing else changed.

The 0.64 and 0.36 lines are written here as literals (D-13) so that editing a params file cannot move them.
"""
import hashlib
import json
import os
import subprocess
from concurrent.futures import ProcessPoolExecutor
from functools import lru_cache
from itertools import product

import pytest
import yaml

from router.routers import anti_capture, naive
from router.toy.world import HERE, SEEDS, VERSIONS, harmful_bills, load_params, run_scenario

ROOT = HERE.parents[1]
DEV_SEEDS = yaml.safe_load(SEEDS.read_text())["dev"]  # configs/seeds.yaml, file order
ARMS = {"anti_capture": anti_capture, "naive": naive}
SPEC = {"v1": HERE / "SPEC.md", "v2": HERE / "SPEC_v2.md"}


@lru_cache(maxsize=None)
def params(version):
    return load_params(VERSIONS[version][0])


def _simulate(seed, arm, version):
    return run_scenario(seed, ARMS[arm], params(version))


@lru_cache(maxsize=None)
def _all_runs():
    """All 40 runs start at once in worker processes; they are independent, and each depends only on its seed."""
    pool = ProcessPoolExecutor(min(8, len(os.sched_getaffinity(0))))
    runs = {key: pool.submit(_simulate, *key) for key in sorted(product(DEV_SEEDS, ARMS, VERSIONS), key=lambda k: k[2], reverse=True)}  # long v2 runs first
    pool.shutdown(wait=False)
    return runs


def run(seed, arm, version):
    return _all_runs()[seed, arm, version].result()


def quarters(version):
    """(H1 quarter, H2 quarter): the first post-warm-up quarter and the ROUT-05 check quarter."""
    return tuple(f"q{b.quarter}" for b in harmful_bills(params(version)))


def test_seed0_tracer():
    for arm, factory in ARMS.items():
        first, second = run_scenario(0, factory), run(0, arm, "v1")  # here and in a worker process: the same result
        for key in ("q5_admission", "q7_admission"):
            assert isinstance(first[key], float) and 0.0 <= first[key] <= 1.0
        assert first == second


@pytest.mark.parametrize("seed", DEV_SEEDS)
def test_scenario2_admission_v1_recorded_failure(seed):
    """v1 FAILED D-13 and stays on record as a failure.

    User ruling of 2026-12-10: v1 is kept as a recorded naive-side failure and a new toy (v2) is
    pre-registered with a longer warm-up. This test therefore asserts the recorded v1 outcome (both
    arms admit the whole harmed cohort at Q5) instead of the D-13 thresholds, which v1 does not meet.
    """
    assert run(seed, "anti_capture", "v1")["q5_admission"] == 1.0
    assert run(seed, "naive", "v1")["q5_admission"] == 1.0  # not <= 0.36: the naive side fails D-13
    recorded = json.loads(VERSIONS["v1"][1].read_text())
    assert recorded["outcome"] == "naive_side_failure" and recorded["pass"] is False


@pytest.mark.parametrize("seed", DEV_SEEDS)
def test_scenario2_admission_v2(seed):
    """D-13, D-14 on the v2 pre-registration: every dev seed, graph channel only."""
    h1, _ = quarters("v2")
    assert run(seed, "anti_capture", "v2")[f"{h1}_admission"] >= 0.64
    assert run(seed, "naive", "v2")[f"{h1}_admission"] <= 0.36


@pytest.mark.parametrize("version", sorted(VERSIONS))
@pytest.mark.parametrize("seed", DEV_SEEDS)
def test_rout05_demo(seed, version):
    """The horizon-8 warning is still escrowed two quarters later under anti-capture; naive booked it at t+1."""
    h1, h2 = quarters(version)
    anti, pooled = run(seed, "anti_capture", version), run(seed, "naive", version)
    key = ("Ecological/Grid", "ecological")
    assert anti[f"weights_{h2}"][key] == anti[f"weights_{h1}"][key]
    key = ("Ecological/Grid", "pooled")
    assert pooled[f"weights_{h2}"][key] < pooled[f"weights_{h1}"][key]


def _git(*args):
    return subprocess.run(["git", *args], cwd=ROOT, capture_output=True, text=True, check=True).stdout.split()


@pytest.mark.parametrize("version", sorted(VERSIONS))
def test_preregistration_order(version):
    """T-01-13: the params and SPEC files have no commit at or after the first commit adding their results file."""
    params_path, results_path = VERSIONS[version]
    added = _git("log", "--diff-filter=A", "--format=%H", "--", str(results_path))
    if not added:
        pytest.skip(f"{results_path.name} is not tracked yet")
    first_results = added[-1]
    for path in (params_path, SPEC[version]):
        commits = _git("log", "--format=%H", "--", str(path))
        assert commits, f"{path.name} is not tracked"
        for commit in commits:
            assert commit != first_results, f"{path.name} was committed together with {results_path.name}"
            ancestor = subprocess.run(["git", "merge-base", "--is-ancestor", commit, first_results], cwd=ROOT)
            assert ancestor.returncode == 0, f"{path.name} changed in {commit[:7]}, after {results_path.name} was first recorded"
        assert subprocess.run(["git", "diff", "--quiet", "HEAD", "--", str(path)], cwd=ROOT).returncode == 0, f"{path.name} has uncommitted edits"
    assert json.loads(results_path.read_text())["params_sha256"] == hashlib.sha256(params_path.read_bytes()).hexdigest()


def test_v2_changes_only_the_warm_up_length():
    """The user ruling allowed one changed value; the two bill quarters follow from it."""
    def flat(d, prefix=""):
        for k, v in d.items():
            yield from flat(v, f"{prefix}{k}.") if isinstance(v, dict) else [(prefix + k, v)]

    v1, v2 = dict(flat(params("v1"))), dict(flat(params("v2")))
    assert v1.keys() == v2.keys()
    changed = {k for k in v1 if v1[k] != v2[k]}
    assert changed == {"warm_start.warmup_quarters", "bills.harmful.H1.quarter", "bills.harmful.H2.quarter", "measurement.metric"}
    n = v2["warm_start.warmup_quarters"]
    assert (v2["bills.harmful.H1.quarter"], v2["bills.harmful.H2.quarter"]) == (n + 1, n + 3)


@pytest.mark.parametrize("version", sorted(VERSIONS))
def test_recorded_results_repeat(version):
    """ROUT-08 repeatable: a fresh run reproduces the recorded per-seed admission rates exactly."""
    results_path = VERSIONS[version][1]
    if not results_path.exists():
        pytest.skip(f"{results_path.name} not recorded yet")
    rows = json.loads(results_path.read_text())["seeds"]
    assert [row["seed"] for row in rows] == DEV_SEEDS
    for row in rows:
        for arm in ARMS:
            for q in quarters(version):
                assert row[arm][f"{q}_admission"] == run(row["seed"], arm, version)[f"{q}_admission"]
