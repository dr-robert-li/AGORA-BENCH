import random

import pytest

from router.admission import admit, tau_for
from router.graphs import HORIZONS, Bill, Prediction
from router.scoring import BaseRate, batch_skill, loss
from router.weights import Escrow, WeightBook

R = 4


def test_prediction_lifecycle():
    book, escrow, base = WeightBook(), Escrow(), BaseRate(prior=0.05)
    bill = Bill("b1", quarter=9, domains=("fiscal",))
    tau = tau_for(bill)
    pred = Prediction("G", "fiscal", citizen_id=7, y_hat=0.28, horizon=4, bill_id="b0", issued_quarter=5)
    escrow.add(pred, matures_at=pred.issued_quarter + pred.horizon)

    # Quarters 5-8: nothing matures and the weight is untouched.
    for q in range(5, 9):
        assert escrow.due(q) == []
        assert book.snapshot() == {}

    # Before settlement: 0.5 * 0.28 = 0.14 < 0.15, so the citizen is not admitted.
    assert admit(bill, [pred], book.get, tau) == frozenset()

    # Quarter 9: it matures. The event occurred (y = 1).
    (settled,) = escrow.due(9)
    assert settled == pred
    y = 1
    l_graph = loss(settled.y_hat, y, R)
    l_base = loss(base.forecast("fiscal"), y, R)  # forecast before observing
    base.observe("fiscal", y)
    skill = batch_skill([l_graph], [l_base])
    book.update("G", "fiscal", skill)

    # Hand computation: L_graph = 0.8 * 0.72^5, L_base = 0.8 * 0.95^5, skill = 0.74994,
    # w = 0.85 * 0.5 + 0.15 * skill = 0.53749, and 0.53749 * 0.28 = 0.15050 >= 0.15.
    assert skill == pytest.approx(1 - (0.8 * 0.72**5) / (0.8 * 0.95**5))
    assert book.get("G", "fiscal") == pytest.approx(0.5374909802, abs=1e-9)
    assert admit(bill, [pred], book.get, tau) == frozenset({7})
    assert escrow.due(9) == []  # popped: it cannot settle twice


def _pred(graph="G", domain="fiscal", citizen=1, bill="b0", horizon=4, issued=3):
    return Prediction(graph, domain, citizen, 0.2, horizon, bill, issued)


@pytest.mark.parametrize("h", HORIZONS)
@pytest.mark.parametrize("offset", [-1, 0, 1])
def test_prediction_matures_exactly_at_t_plus_h(h, offset):
    t = 3
    escrow = Escrow()
    pred = _pred(horizon=h, issued=t)
    escrow.add(pred, matures_at=t + h)
    assert escrow.due(t + h + offset) == ([pred] if offset == 0 else [])


def test_quarter_with_nothing_maturing_returns_empty_and_leaves_weights_alone():
    escrow, book = Escrow(), WeightBook()
    escrow.add(_pred(), matures_at=7)
    book.update("G", "fiscal", 0.9)
    before = book.snapshot()
    assert escrow.due(6) == []
    assert book.snapshot() == before
    assert Escrow().due(0) == []


def test_due_is_sorted_and_insertion_order_does_not_change_the_batch_skill():
    preds = [
        _pred("B", "fiscal", 2, "b1"),
        _pred("A", "labor", 9, "b0"),
        _pred("A", "fiscal", 5, "b2"),
        _pred("A", "fiscal", 5, "b1"),
        _pred("A", "fiscal", 1, "b9"),
    ]
    want = sorted(preds, key=lambda p: (p.graph, p.domain, p.citizen_id, p.bill_id))
    outcome = {id(p): i % 2 for i, p in enumerate(want)}
    skills = set()
    rng = random.Random(0)
    for _ in range(20):
        rng.shuffle(preds)
        escrow = Escrow()
        for p in preds:
            escrow.add(p, matures_at=9)
        got = escrow.due(9)
        assert got == want
        g = [loss(p.y_hat, outcome[id(p)], R) for p in got]
        b = [loss(0.1, outcome[id(p)], R) for p in got]
        skills.add(batch_skill(g, b))
    assert len(skills) == 1
