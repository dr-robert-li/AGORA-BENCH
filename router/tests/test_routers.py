"""Tracer: stub graphs -> Router (issue, route, settle) over two quarters."""
import pytest

from router.graphs import Bill, Prediction
from router.routers import anti_capture

CITIZENS = [0, 1, 2, 3]
HARMED = {0}  # one in four is harmed


def outcome(p: Prediction) -> int:
    return int(p.citizen_id in HARMED)


class Accurate:
    name = "accurate"

    def predict(self, bill, citizens, quarter):
        return [
            Prediction(self.name, d, c, 0.9 if c in HARMED else 0.02, 1, bill.bill_id, quarter)
            for d in bill.domains
            for c in citizens
        ]


class CryWolf:
    name = "cry_wolf"

    def predict(self, bill, citizens, quarter):
        return [Prediction(self.name, d, c, 0.9, 1, bill.bill_id, quarter) for d in bill.domains for c in citizens]


def predictions(bill, quarter):
    return [p for g in (Accurate(), CryWolf()) for p in g.predict(bill, CITIZENS, quarter)]


def test_two_quarters_weights_move_and_routing_follows():
    # w0 0.17 puts 0.9 * w0 = 0.153 just above tau 0.15, so one update can flip admission.
    router = anti_capture(w0=0.17)
    b1, b2 = Bill("B1", 1, ("fiscal",)), Bill("B2", 2, ("fiscal",))

    p1 = predictions(b1, 1)
    router.issue(p1)
    assert router.route(b1, p1) == frozenset(CITIZENS)  # cry wolf admits everyone

    router.settle(2, outcome)  # horizon 1 matures at Q2
    w = router.weights
    assert w.get("accurate", "fiscal") > 0.17
    # one update from skill 0 (cry wolf is worse than the base rate): 0.85 * 0.17 + 0.15 * 0
    assert w.get("cry_wolf", "fiscal") == pytest.approx(0.1445)
    assert router.base.forecast("fiscal") == 0.25  # four distinct outcomes, not eight

    assert router.route(b2, predictions(b2, 2)) == frozenset(HARMED)  # cry wolf now below tau
