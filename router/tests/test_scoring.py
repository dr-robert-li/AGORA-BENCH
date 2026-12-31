import random
from fractions import Fraction

import pytest

from router.scoring import batch_skill, expected_loss, loss

RATIOS = (2, 4, 10)
# Float checks stay at p <= 0.6: at r = 10 and high p the loss gap falls below double precision.
PS = [round(0.05 * k, 2) for k in range(1, 13)]
DS = (0.05, 0.1, 0.2)
MARGIN = 1e-12


def naive_brier(q, y, a):
    """Negative control, never exported from router/: asymmetric Brier is improper."""
    return a * y * (1 - q) ** 2 + (1 - y) * q**2


def naive_expected(q, p, a):
    return p * naive_brier(q, 1, a) + (1 - p) * naive_brier(q, 0, a)


def over_claim_penalised(expected, p, d):
    """The properness check itself: reporting p + d must cost more than reporting p."""
    return expected(p + d, p) - expected(p, p) > MARGIN


@pytest.mark.parametrize("r", RATIOS)
@pytest.mark.parametrize("p", PS)
@pytest.mark.parametrize("d", DS)
def test_over_claiming_costs_more_than_truth_and_under_claiming_costs_most(r, p, d):
    if p + d > 1:
        pytest.skip("p + d above 1")
    over = expected_loss(p + d, p, r)
    assert over - expected_loss(p, p, r) > MARGIN
    if p - d >= 0:
        assert expected_loss(p - d, p, r) - over > MARGIN  # misses cost more than false alarms


@pytest.mark.parametrize("r", RATIOS)
def test_exact_properness_on_a_fraction_grid(r):
    grid = [Fraction(k, 20) for k in range(21)]
    for p in (Fraction(1, 20), Fraction(1, 5), Fraction(1, 2), Fraction(3, 5)):
        assert min(grid, key=lambda q: expected_loss(q, p, r)) == p
        for q in grid:
            if q != p:
                assert expected_loss(q, p, r) > expected_loss(p, p, r)
            # d/dq E[loss] = r (1-q)^(r-1) (q - p): same sign as q - p wherever q < 1
            if q < 1:
                h = Fraction(1, 10**6)
                slope = expected_loss(q + h, p, r) - expected_loss(q, p, r)
                assert (slope > 0) == (q >= p)  # sign flips only at q = p


@pytest.mark.parametrize("r", RATIOS + (1, 3))
def test_loss_endpoints_and_brier_special_case(r):
    assert loss(Fraction(0), 1, r) / loss(Fraction(1), 0, r) == r
    for q in (Fraction(0), Fraction(1, 4), Fraction(1, 2), Fraction(1)):
        for y in (0, 1):
            assert loss(q, y, 1) == Fraction((q - y) ** 2) / 2


def test_negative_control_naive_asymmetric_brier_rewards_over_claiming():
    a, p = 4, 0.1
    q_star = a * p / (a * p + 1 - p)  # 0.3077
    assert q_star == pytest.approx(0.3077, abs=1e-4)
    assert naive_expected(q_star, p, a) < naive_expected(p, p, a)
    # The same check that passes for the real rule fails here, so the test can fail.
    assert over_claim_penalised(lambda q, pp: expected_loss(q, pp, a), p, q_star - p)
    assert not over_claim_penalised(lambda q, pp: naive_expected(q, pp, a), p, q_star - p)


def test_batch_skill_empty_is_none():
    assert batch_skill([], []) is None


def test_batch_skill_ignores_batch_order():
    # One huge loss among small ones, the worst case for order-dependent summation.
    g = [1e16] + [1.0] * 9
    b = [3 * x for x in g]  # skill is exactly 2/3 in real arithmetic, so it is not clipped
    ref = batch_skill(g, b)
    assert ref == pytest.approx(2 / 3)
    rng = random.Random(0)
    for _ in range(50):
        rng.shuffle(g)
        rng.shuffle(b)
        assert batch_skill(g, b) == ref
