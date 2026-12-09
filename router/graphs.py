"""Prediction types and the Graph Protocol (the D-16 contract Phase 4 implements).

The Protocol never mentions ground truth. Scripted graphs get their truth
source through their own constructor, which real graphs never receive.
"""
from collections.abc import Sequence
from dataclasses import dataclass
from typing import Protocol

DOMAINS = ("fiscal", "labor", "housing", "ecological")
HORIZONS = (1, 4, 8, 16)


@dataclass(frozen=True)
class Bill:
    bill_id: str
    quarter: int
    domains: tuple[str, ...]
    high_novelty: bool = False
    irreversible: bool = False

    def __post_init__(self):
        if not self.domains or not set(self.domains) <= set(DOMAINS):
            raise ValueError(f"domains must be a non-empty subset of {DOMAINS}, got {self.domains}")


@dataclass(frozen=True)
class Prediction:
    graph: str
    domain: str
    citizen_id: int
    y_hat: float
    horizon: int
    bill_id: str
    issued_quarter: int

    def __post_init__(self):
        if not 0 <= self.y_hat <= 1:
            raise ValueError(f"y_hat must be in [0, 1], got {self.y_hat}")
        if self.horizon not in HORIZONS:
            raise ValueError(f"horizon must be one of {HORIZONS}, got {self.horizon}")
        if self.domain not in DOMAINS:
            raise ValueError(f"domain must be one of {DOMAINS}, got {self.domain}")


class Graph(Protocol):
    name: str

    def predict(self, bill: Bill, citizens: Sequence[int], quarter: int) -> list[Prediction]: ...
