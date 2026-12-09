import random

import pytest

from router.scoring import batch_skill
from router.weights import WeightBook

LAM = 0.85


@pytest.mark.parametrize("skill,clipped", [(-0.5, 0.0), (0.0, 0.0), (1.0, 1.0), (1.5, 1.0)])
@pytest.mark.parametrize("start", [0.0, 0.5, 1.0])
def test_update_clips_skill_to_unit_interval(skill, clipped, start):
    book = WeightBook(w0=start)
    book.update("G", "fiscal", skill)
    assert book.get("G", "fiscal") == LAM * start + (1 - LAM) * clipped
    assert 0.0 <= book.get("G", "fiscal") <= 1.0


def test_default_weight_is_half():
    assert WeightBook().get("G", "fiscal") == 0.5


def test_weights_stay_in_unit_interval_under_wild_skills():
    book, rng = WeightBook(), random.Random(1)
    for _ in range(500):
        book.update("G", "fiscal", rng.uniform(-3, 3))
        assert 0.0 <= book.get("G", "fiscal") <= 1.0


def test_not_normalised_across_graphs():
    book = WeightBook()
    for _ in range(40):
        book.update("G1", "fiscal", 1.0)
    assert book.get("G2", "fiscal") == 0.5  # untouched by G1
    book.update("G2", "fiscal", 1.0)
    assert book.get("G1", "fiscal") + book.get("G2", "fiscal") > 1.0  # no sum-to-one constraint


def test_scoped_per_domain():
    book = WeightBook()
    book.update("G", "fiscal", 1.0)
    assert book.get("G", "fiscal") != 0.5
    assert book.get("G", "ecological") == 0.5


def test_frozen_when_idle():
    book = WeightBook()
    book.update("G", "fiscal", 0.9)
    last, snap = book.get("G", "fiscal"), book.snapshot()
    for _ in range(100):  # quarters with no settlement: no decay toward anything
        book.update("G", "fiscal", None)
    assert book.get("G", "fiscal") == last
    assert book.snapshot() == snap


def test_zero_base_loss_gives_a_finite_skill_in_unit_interval():
    for graph_loss in (0.0, 1e-9, 0.3):
        s = batch_skill([graph_loss], [0.0])
        assert s is not None and 0.0 <= s <= 1.0
    assert batch_skill([0.0], [0.0]) == 1.0  # nothing to beat and nothing lost
    assert batch_skill([0.3], [0.0]) == 0.0


def test_none_skill_leaves_weight_unchanged():
    book = WeightBook()
    book.update("G", "fiscal", batch_skill([], []))
    assert book.snapshot() == {}
