"""One Router class, two configurations: anti_capture() and naive() (ROUT-01, ROUT-07).

The two arms differ only in r (asymmetry), scoped (domain scoping) and fixed_horizon
(deferred vs t+1 settlement). Union rule, tau and the weight update are shared.
"""
from collections import defaultdict
from collections.abc import Callable, Sequence
from dataclasses import dataclass, field

from router.admission import admit, tau_for
from router.graphs import Bill, Prediction
from router.scoring import BaseRate, batch_skill, loss
from router.weights import Escrow, WeightBook


@dataclass
class Router:
    r: float
    scoped: bool
    fixed_horizon: int | None
    w0: float = 0.5
    lam: float = 0.85
    tau_blast: float = 0.15
    tau_low: float = 0.10
    base_prior: float = 0.1
    weights: WeightBook = field(init=False)
    escrow: Escrow = field(init=False)
    base: BaseRate = field(init=False)

    def __post_init__(self):
        self.weights = WeightBook(self.w0, self.lam)
        self.escrow = Escrow()
        self.base = BaseRate(self.base_prior)

    def key(self, domain: str) -> str:
        return domain if self.scoped else "pooled"

    def issue(self, predictions: Sequence[Prediction]) -> None:
        for p in predictions:
            self.escrow.add(p, p.issued_quarter + (self.fixed_horizon or p.horizon))

    def route(self, bill: Bill, predictions: Sequence[Prediction]) -> frozenset[int]:
        return admit(bill, predictions, lambda g, d: self.weights.get(g, self.key(d)), tau_for(bill, self.tau_blast, self.tau_low))

    def settle(self, quarter: int, outcome: Callable[[Prediction], int]) -> None:
        """Score everything maturing this quarter: one weight update per (graph, key)."""
        groups = defaultdict(list)
        for p in self.escrow.due(quarter):
            groups[(p.graph, self.key(p.domain))].append(p)
        seen = {}  # distinct (bill, citizen, domain) outcome -> (key, y), so a shared outcome is observed once
        for (graph, key), preds in groups.items():
            ys = [outcome(p) for p in preds]
            forecast = self.base.forecast(key)  # read before any observe()
            skill = batch_skill(
                [loss(p.y_hat, y, self.r) for p, y in zip(preds, ys)],
                [loss(forecast, y, self.r) for y in ys],
            )
            self.weights.update(graph, key, skill)
            for p, y in zip(preds, ys):
                seen[(p.bill_id, p.citizen_id, p.domain)] = (key, y)
        for key, y in seen.values():
            self.base.observe(key, y)


def anti_capture(**kw) -> Router:
    return Router(r=4.0, scoped=True, fixed_horizon=None, **kw)


def naive(**kw) -> Router:
    return Router(r=1.0, scoped=False, fixed_horizon=1, **kw)
