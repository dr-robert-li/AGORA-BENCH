"""Toy Scenario 2 (ROUT-08): thresholds and world are pre-registered in router/toy/SPEC.md."""
from router.routers import anti_capture, naive
from router.toy.world import run_scenario


def test_seed0_tracer():
    for factory in (anti_capture, naive):
        first, second = run_scenario(0, factory), run_scenario(0, factory)
        for key in ("q5_admission", "q7_admission"):
            assert isinstance(first[key], float) and 0.0 <= first[key] <= 1.0
        assert first == second
