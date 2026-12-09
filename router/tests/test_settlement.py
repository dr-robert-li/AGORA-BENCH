import pytest

from router.admission import admit, tau_for
from router.graphs import Bill, Prediction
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
