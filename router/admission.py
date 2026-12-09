"""Inclusive union admission."""
from collections.abc import Callable, Sequence

from router.graphs import Bill, Prediction


def tau_for(bill: Bill, tau_blast: float = 0.15, tau_low: float = 0.10) -> float:
    return tau_low if bill.high_novelty or bill.irreversible else tau_blast


def admit(bill: Bill, predictions: Sequence[Prediction], weight: Callable[[str, str], float], tau: float) -> frozenset[int]:
    """Citizen i is admitted iff max over in-domain predictions of w * y_hat >= tau.

    Plain float64 >=, no epsilon (ROUT-03 precision contract).
    """
    return frozenset(
        p.citizen_id for p in predictions if p.domain in bill.domains and weight(p.graph, p.domain) * p.y_hat >= tau
    )
