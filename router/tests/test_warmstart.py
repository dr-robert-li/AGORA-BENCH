"""ROUT-06: the warm-start stream is arm-independent per seed, and each arm scores it with its own rule."""
import pickle

import numpy as np
import pytest

from router.graphs import DOMAINS, Prediction
from router.routers import Router, anti_capture, naive
from router.warmstart import WARMUP_QUARTERS, is_outcome_quarter, routine_stream, run_warm_start

CITIZENS = list(range(6))


def outcome(p: Prediction) -> int:
    return int(p.citizen_id % 3 == 0)


class Stub:
    def __init__(self, name, y_hat_fn):
        self.name, self.fn = name, y_hat_fn

    def predict(self, bill, citizens, quarter):
        return [Prediction(self.name, d, c, self.fn(c), 1, bill.bill_id, quarter) for d in bill.domains for c in citizens]


GRAPHS = [Stub("accurate", lambda c: 0.9 if c % 3 == 0 else 0.05), Stub("cry_wolf", lambda c: 0.9)]


def test_same_seed_is_byte_identical_and_other_seed_differs():
    a = pickle.dumps(routine_stream(3, CITIZENS, 5))
    assert a == pickle.dumps(routine_stream(3, CITIZENS, 5))
    assert a != pickle.dumps(routine_stream(4, CITIZENS, 5))


def test_independent_of_other_streams_drawn_before_or_after():
    before = routine_stream(3, CITIZENS, 5)
    np.random.default_rng(np.random.SeedSequence([3, 1])).random(100)
    np.random.default_rng(np.random.SeedSequence([3, 2])).random(100)
    assert routine_stream(3, CITIZENS, 5) == before


def test_bill_shape():
    stream = routine_stream(3, CITIZENS, 12)
    assert len(stream) == WARMUP_QUARTERS
    for q, bills in enumerate(stream, start=1):
        ids = [b.bill_id for b in bills]
        assert ids == sorted(ids) == [f"W{q}-{k:02d}" for k in range(1, 13)]
        for b in bills:
            assert b.quarter == q and not b.high_novelty and not b.irreversible
            assert b.domains and set(b.domains) <= set(DOMAINS)


def test_empty_stream_leaves_every_weight_at_w0():
    stream = routine_stream(3, CITIZENS, 0)
    assert stream == [[]] * WARMUP_QUARTERS
    for router in (anti_capture(), naive()):
        run_warm_start(router, stream, GRAPHS, CITIZENS, outcome)
        assert router.weights.snapshot() == {}
        assert router.weights.get("accurate", "fiscal") == 0.5


def test_each_arm_applies_its_own_rule_to_the_same_stream():
    stream = routine_stream(3, CITIZENS, 5)
    a, n = anti_capture(), naive()
    run_warm_start(a, stream, GRAPHS, CITIZENS, outcome)
    run_warm_start(n, stream, GRAPHS, CITIZENS, outcome)
    assert a.weights.snapshot() and n.weights.snapshot()
    assert a.weights.snapshot() != n.weights.snapshot()
    assert {k for _, k in n.weights.snapshot()} == {"pooled"}
    assert {k for _, k in a.weights.snapshot()} <= set(DOMAINS)
    # Same scoping and horizon, different r: the weights differ in value, not just in key names.
    sym = Router(r=1.0, scoped=True, fixed_horizon=None)
    run_warm_start(sym, stream, GRAPHS, CITIZENS, outcome)
    assert sym.weights.snapshot().keys() == a.weights.snapshot().keys()
    assert sym.weights.get("cry_wolf", "fiscal") != pytest.approx(a.weights.get("cry_wolf", "fiscal"))


def test_warmup_quarters_are_not_outcome_quarters():
    assert [is_outcome_quarter(q) for q in range(1, WARMUP_QUARTERS + 3)] == [False] * WARMUP_QUARTERS + [True] * 2
