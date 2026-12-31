"""Cost-weighted strictly proper scoring rule (Schervish mixture, Beta(1, r) weight).

r = alpha_FN / alpha_FP. At r = 1 the loss is Brier / 2. Written with plain
arithmetic so fractions.Fraction q and integer r give exact results.
"""
import math
from collections import defaultdict
from collections.abc import Hashable, Sequence


def loss(q, y: int, r):
    s = 1 - q
    if y:
        return r * s ** (r + 1) / (r + 1)
    return (1 - (r + 1) * s**r + r * s ** (r + 1)) / (r + 1)


def expected_loss(q, p, r):
    return p * loss(q, 1, r) + (1 - p) * loss(q, 0, r)


def batch_skill(graph_losses: Sequence[float], base_losses: Sequence[float], eps: float = 1e-12) -> float | None:
    """clip(1 - mean(graph) / max(mean(base), eps), 0, 1); None for an empty batch.

    fsum is exactly rounded, so the result does not depend on the order of the batch.
    """
    if not graph_losses:
        return None
    g = math.fsum(graph_losses) / len(graph_losses)
    b = math.fsum(base_losses) / len(base_losses)
    return min(max(1 - g / max(b, eps), 0.0), 1.0)


class BaseRate:
    """Trailing settled frequency per key; the prior before any settlement."""

    def __init__(self, prior: float):
        self.prior = prior
        self._n = defaultdict(int)
        self._hits = defaultdict(int)

    def forecast(self, key: Hashable) -> float:
        n = self._n[key]
        return self._hits[key] / n if n else self.prior

    def observe(self, key: Hashable, y: int) -> None:
        self._n[key] += 1
        self._hits[key] += y
