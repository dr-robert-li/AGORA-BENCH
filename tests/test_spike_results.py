"""Schema checks for the SPIKE-01, SPIKE-02 and SPIKE-03 result files, and the GPU-hours formula by hand."""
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


def test_spike03_schema():
    s = json.loads((RESULTS / "spike03.json").read_text())
    assert {"provisional", "candidate", "images", "mechanism", "vllm_sglang_one_adapter_per_request", "d10_summary",
            "variant_count", "runtime_stacking", "rank_slot_cost", "option_b"} <= set(s)
    assert s["provisional"] is True and s["vllm_sglang_one_adapter_per_request"] is True
    assert set(s["d10_summary"]) == {"t1t2", "t2_only", "t1_soup"}
    # SPIKE-03 needs all three (D-10), or the user's recorded ruling on a negative result
    assert all(v["pass"] is True for v in s["d10_summary"].values()) or s["user_ruling"]["d10"] == "accepted_close_enough"
    vc = s["variant_count"]
    assert (vc["per_family_per_tier1_setting"], vc["per_run"], vc["project_wide"]) == (35, 105, 210)
    assert s["runtime_stacking"]["engine"] == "llama.cpp" and s["runtime_stacking"]["batched"] is False


def test_spike02_schema():
    s = json.loads((RESULTS / "spike02.json").read_text())
    assert {"provisional", "candidate", "image", "runs", "best_max_loras", "ratio", "verdict",
            "composed_per_citizen_note"} <= set(s)
    assert s["provisional"] is True
    assert [r["max_loras"] for r in s["runs"] if r["mode"] == "shared"] == [8]
    assert {r["max_loras"] for r in s["runs"] if r["mode"] == "distinct"} == {16, 32, 64, 128, 256}
    assert all(r["failed"] and r["error"] or r["completed"] == r["num_prompts"] for r in s["runs"])
    # D-11: practical only at <= 2x the shared run's GPU-hours; above that there is no automatic label
    assert s["verdict"] in {"practical", "user_ruling_required"}
    assert (s["verdict"] == "practical") == (s["ratio"] <= 2.0)
