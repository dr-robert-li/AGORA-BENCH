"""ROUT-07: the naive router (Arm 4d) is pooled, symmetric and settles at t+1, and nothing else."""
import math

import pytest

from router.admission import tau_for
from router.graphs import Bill, Prediction
from router.routers import anti_capture, naive
from router.scoring import batch_skill, loss


def pred(graph="g", domain="fiscal", citizen=0, y_hat=0.5, horizon=1, bill="B", q=1):
    return Prediction(graph, domain, citizen, y_hat, horizon, bill, q)


def test_only_pooled_key_after_settlement():
    router = naive()
    router.issue([pred(domain="fiscal"), pred(domain="labor", citizen=1), pred(graph="h", domain="housing")])
    router.settle(2, lambda p: 1)
    assert {key for _, key in router.weights.snapshot()} == {"pooled"}
    assert {g for g, _ in router.weights.snapshot()} == {"g", "h"}


def test_horizon_8_issued_q5_settles_q6_naive_q13_anti_capture():
    p = pred(horizon=8, q=5)
    for router, due in ((naive(), 6), (anti_capture(), 13)):
        router.issue([p])
        for q in range(6, due):
            router.settle(q, lambda p: 1)
            assert router.weights.snapshot() == {}, f"settled early at {q}"
        router.settle(due, lambda p: 1)
        assert len(router.weights.snapshot()) == 1, f"not settled at {due}"


def test_naive_scores_with_symmetric_rule():
    assert naive().r == 1.0 and anti_capture().r == 4.0
    # Brier / 2 in closed form, independent of scoring.loss
    router = naive(w0=0.5)
    router.issue([pred(y_hat=0.7)])
    router.settle(2, lambda p: 1)
    g, b = (0.7 - 1) ** 2 / 2, (0.1 - 1) ** 2 / 2
    assert router.weights.get("g", "pooled") == pytest.approx(0.85 * 0.5 + 0.15 * (1 - g / b))


@pytest.mark.parametrize("bill", [Bill("B", 5, ("fiscal", "labor")), Bill("B", 5, ("fiscal",), high_novelty=True)])
def test_same_union_rule_and_tau(bill):
    preds = [pred(domain="fiscal", citizen=i, y_hat=y) for i, y in enumerate((0.05, 0.12, 0.2, 0.31, 0.9))]
    a, n = anti_capture(), naive()
    a.weights._w[("g", "fiscal")] = 0.5
    n.weights._w[("g", "pooled")] = 0.5
    assert a.route(bill, preds) == n.route(bill, preds)
    assert (a.tau_blast, a.tau_low) == (n.tau_blast, n.tau_low)
    assert tau_for(bill, n.tau_blast, n.tau_low) == (0.10 if bill.high_novelty else 0.15)


def test_pooling_is_at_loss_level_not_mean_of_skills():
    # One graph, accurate in fiscal, uninformative (0.5) in ecological. Same quarter, same base prior 0.1.
    fiscal = [pred(domain="fiscal", citizen=i, y_hat=yh) for i, yh in enumerate((0.9, 0.05, 0.05, 0.05))]
    ecol = [pred(domain="ecological", citizen=10 + i, y_hat=0.5) for i in range(4)]
    truth = {**{p.citizen_id: y for p, y in zip(fiscal, (1, 0, 0, 0))}, **{p.citizen_id: y for p, y in zip(ecol, (1, 1, 0, 0))}}

    router = naive(w0=0.5)
    router.issue(fiscal + ecol)
    router.settle(2, lambda p: truth[p.citizen_id])

    def losses(preds, r=1.0):
        ys = [truth[p.citizen_id] for p in preds]
        return [loss(p.y_hat, y, r) for p, y in zip(preds, ys)], [loss(0.1, y, r) for y in ys]

    gf, bf = losses(fiscal)
    ge, be = losses(ecol)
    pooled = batch_skill(gf + ge, bf + be)
    mean_of_skills = (batch_skill(gf, bf) + batch_skill(ge, be)) / 2
    assert abs(pooled - mean_of_skills) > 0.05  # the two definitions disagree on this example
    assert router.weights.get("g", "pooled") == pytest.approx(0.85 * 0.5 + 0.15 * pooled)
    assert router.weights.get("g", "pooled") != pytest.approx(0.85 * 0.5 + 0.15 * mean_of_skills)
    assert math.isfinite(pooled)
