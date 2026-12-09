"""Domain-scoped decaying weights and the deferred-settlement escrow."""
from collections import defaultdict
from collections.abc import Hashable

from router.graphs import Prediction


class WeightBook:
    """EMA of batch skill per (graph, key). Frozen when no skill arrives."""

    def __init__(self, w0: float = 0.5, lam: float = 0.85):
        self.w0, self.lam = w0, lam
        self._w: dict[tuple[str, Hashable], float] = {}

    def get(self, graph: str, key: Hashable) -> float:
        return self._w.get((graph, key), self.w0)

    def update(self, graph: str, key: Hashable, skill: float | None) -> None:
        if skill is None:
            return
        self._w[(graph, key)] = self.lam * self.get(graph, key) + (1 - self.lam) * min(max(skill, 0.0), 1.0)

    def snapshot(self) -> dict:
        return dict(self._w)


class Escrow:
    """Predictions wait here until the quarter they mature."""

    def __init__(self):
        self._queue: dict[int, list[Prediction]] = defaultdict(list)

    def add(self, prediction: Prediction, matures_at: int) -> None:
        self._queue[matures_at].append(prediction)

    def due(self, quarter: int) -> list[Prediction]:
        matured = self._queue.pop(quarter, [])
        return sorted(matured, key=lambda p: (p.graph, p.domain, p.citizen_id, p.bill_id))
