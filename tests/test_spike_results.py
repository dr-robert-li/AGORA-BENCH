"""Schema checks for the SPIKE-01 result files, and the GPU-hours formula against a hand-computed value."""
import json
from pathlib import Path

import pytest
import yaml

from experiments.spikes.serving import bench

RESULTS = Path(__file__).resolve().parents[1] / "experiments" / "spikes" / "serving" / "results"
FILES = sorted(RESULTS.glob("spike01_*.json"))
ASSUMPTION_KEYS = {"n_citizens", "quarters", "guilds_per_quarter", "guild_size", "guild_size_sensitivity",
                   "screens_per_citizen_per_quarter", "calls_per_guild_member", "panel_depth",
                   "prefill_tokens_per_call", "decode_tokens_per_call", "excludes"}
KEYS = {"provisional", "hardware", "n_gpus", "image", "concurrency", "num_prompts", "adapters", "tokens_per_s",
        "request_throughput", "latency_ms", "assumptions", "calls_per_run", "gpu_hours_per_run", "excludes", "sanity"}


def test_result_files_exist():
    assert FILES, "no spike01_*.json found"


@pytest.mark.parametrize("path", FILES, ids=lambda p: p.stem)
def test_spike01_schema(path):
    r = json.loads(path.read_text())
    assert KEYS <= set(r)
    assert r["provisional"] is True  # GB10 numbers are never final (D-05, D-18)
    assert r["concurrency"] == 500 and r["n_gpus"] == 1
    assert r["completed"] == r["num_prompts"] and r["failed"] == 0
    lat = r["latency_ms"]
    assert 0 < lat["e2el_p50"] <= lat["e2el_p95"]
    assert set(r["gpu_hours_per_run"]) == {"guild_size_30", "guild_size_60", "guild_size_120"}
    assert all(v > 0 for v in r["gpu_hours_per_run"].values())
    assert ASSUMPTION_KEYS <= set(r["assumptions"]) and r["excludes"]
    assert {"decode_bound_tok_s", "within_bound"} <= set(r["sanity"])
    assert r["sanity"]["within_bound"] is True  # a decode rate above 2x the bandwidth bound is invalid, not a result


def test_gpu_hours_hand_computed():
    a = yaml.safe_load((RESULTS.parents[3] / "configs" / "serving.yaml").read_text())["assumptions"]
    # 16 * (500 * 8 + 6 * 60 * 5 * 1) = 16 * 5800 = 92800 calls; at 10 requests/s that is 9280 s = 2.5777.. h
    assert bench.calls_per_run(a, 60) == 92800
    assert bench.gpu_hours({"n_gpus": 1, "request_throughput": 10.0}, a, 60) == pytest.approx(92800 / 10 / 3600)
    assert round(bench.gpu_hours({"n_gpus": 1, "request_throughput": 10.0}, a, 60), 2) == 2.58
