"""Scripted 18-quarter warm start (ROUT-06): the same stream for every arm of a seed."""
from collections.abc import Callable, Sequence

import numpy as np

from router.graphs import DOMAINS, Bill, Graph, Prediction

WARMUP_QUARTERS = 18


def routine_stream(seed: int, citizens: Sequence[int], bills_per_quarter: int, quarters: int = WARMUP_QUARTERS) -> list[list[Bill]]:
    """Routine bills per warm-up quarter, sorted by bill_id.

    Stream id 0 is reserved for the warm start (1 scenario, 2 graph noise). It takes no router,
    so it cannot depend on the arm. `citizens` is accepted for the call signature; bills are
    population-wide, so it does not enter the draw.
    """
    rng = np.random.default_rng(np.random.SeedSequence([seed, 0]))
    stream = []
    for q in range(1, quarters + 1):
        bills = []
        for k in range(1, bills_per_quarter + 1):
            idx = sorted(rng.choice(len(DOMAINS), size=rng.integers(1, len(DOMAINS) + 1), replace=False))
            bills.append(Bill(f"W{q}-{k:02d}", q, tuple(DOMAINS[i] for i in idx)))
        stream.append(sorted(bills, key=lambda b: b.bill_id))
    return stream


def run_warm_start(
    router, stream: list[list[Bill]], graphs: Sequence[Graph], citizens: Sequence[int], outcome: Callable[[Prediction], int]
) -> None:
    for q, bills in enumerate(stream, start=1):
        for bill in bills:
            predictions = [p for g in graphs for p in g.predict(bill, citizens, q)]
            router.issue(predictions)
            router.route(bill, predictions)  # no deliberation in the warm start; result discarded
        router.settle(q, outcome)


def is_outcome_quarter(q: int) -> bool:
    return q > WARMUP_QUARTERS
