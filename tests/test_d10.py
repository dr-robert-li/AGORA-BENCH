"""D-10: the recorded equivalence results, the tolerance boundary, and an optional GPU re-run."""
import fcntl
import json
import urllib.request
from pathlib import Path

import pytest

from experiments.spikes.serving import d10, server

PATH = Path(__file__).resolve().parents[1] / "experiments" / "spikes" / "serving" / "results" / "d10.json"


def test_d10_results():
    res = json.loads(PATH.read_text())
    assert res, "no D-10 variant recorded"
    for name, r in res.items():
        assert r["provisional"] is True
        # D-10 came out negative and was accepted by user ruling (spike03.json user_ruling); the record must stay as measured
        assert r["pass"] is d10.passes(r["metrics"], r["tolerance"]), name
        assert r["canary"] is True, name
        assert r["power"]["ok"] is True, name
        assert r["negative_control"]["passed"] is False, name  # the Tier-1-only adapter must fail the same tolerance
        for k in ("mean_abs", "p99_abs"):
            assert r["tolerance"][k] >= 2 * r["floor"][k], (name, k)


def test_tolerance_boundary():
    start = {"mean_abs": 0.02, "p99_abs": 0.1, "top1_agreement": 0.99, "top1_margin": 0.1}
    tol = d10.tolerance({"mean_abs": 0.05, "p99_abs": 0.01}, start)
    assert (tol["mean_abs"], tol["p99_abs"]) == (0.1, 0.1)  # 2 x floor where it exceeds the start value, else start
    at = {"mean_abs": 0.1, "p99_abs": 0.1, "top1_agreement": 0.99}
    assert d10.passes(at, tol)  # equal to the tolerance passes
    assert not d10.passes(dict(at, mean_abs=0.1001), tol)
    assert not d10.passes(dict(at, p99_abs=0.1001), tol)
    assert not d10.passes(dict(at, top1_agreement=0.9899), tol)


def test_metrics_respect_the_margin():
    served = [{"gold": [-1.0, -2.0], "top1": [5, 6]}]
    ref = [{"gold": [-1.5, -2.0], "top1": [5, 7], "margin": [0.5, 0.05]}]
    m = d10.metrics(served, ref, 0.1)
    assert m["mean_abs"] == pytest.approx(0.25) and m["positions"] == 2
    assert m["top1_positions"] == 1 and m["top1_agreement"] == 1.0  # the disagreement sits below the margin


@pytest.mark.gpu
def test_d10_rerun():
    pytest.importorskip("torch")
    try:
        urllib.request.urlopen(server.URL + "/health", timeout=2)
    except OSError:
        pytest.skip(f"nothing serving on {server.URL}")
    lock = open(server.ART / "gpu.lock", "a")  # d10.run restarts the server, which would end a job that is using it
    try:
        fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
    except OSError:
        pytest.skip("another GPU job holds gpu.lock")
    assert d10.run("qwen35_9b", "t1t2", n_prompts=8, write=False)["pass"]
