"""Load test in BF16 (user approval 2026-12-30): what does 16-bit serving cost in memory and speed, and what do fewer adapters on the GPU cost?

The SPIKE-01 workload unchanged (2000 prompts, 2000 tokens in, 300 out, concurrency 500, 35 composed adapters of rank 64 and 96 in rank-128 slots), BF16 in
place of FP8 in this process only: KV cache, memory limit, watchdog and clock cap stay as in configs/serving.yaml. The FP8 runs with 20 slots
(spike01_<candidate>.json) are the baseline. A run that the watchdog stops is recorded as failed, never retried with a looser limit.

A third argument `fp8` runs the same load in FP8: a control that separates the precision from the number of slots. `cpu_idle_pct` is the mean over the run; a
low value means other jobs heated the chip or slowed the run.

    under gpu.lock: uv run python -m experiments.spikes.serving.load_bf16 <candidate> <slots> [fp8]"""
import datetime
import json
import sys
import time

from experiments.spikes.serving import bench, server

OUT = server.RESULTS / "load_bf16.json"


def cpu():
    v = [int(x) for x in open("/proc/stat").readline().split()[1:9]]
    return v[3], sum(v)  # idle, all


def main(cand, slots, prec="bf16"):
    assert prec in ("bf16", "fp8")
    cfg = server.load_config()
    cfg["server"]["quantization"] = None if prec == "bf16" else "fp8_per_tensor"
    server.load_config = lambda: cfg  # this process only
    d, t0 = bench.ART / "adapters" / cand / "variants", time.time()
    c0 = cpu()
    rec = {"candidate": cand, "precision": prec, "slots": slots, "started": datetime.datetime.now().astimezone().isoformat(timespec="seconds"), "failed": False}
    try:
        raw = bench.run(cand, d, 500, 2000, f"{prec}_c500_{cand}_{slots}", 128, max_loras=slots)
        r = bench.record(cand, raw, d, 128, slots, 500, 2000)
        rec.update({k: r[k] for k in ("completed", "request_throughput", "tokens_per_s", "latency_ms", "gpu_hours_per_run", "adapters", "quantization")}, failed_requests=r["failed"])
        assert (rec["quantization"] is None) == (prec == "bf16")
    except Exception as e:  # noqa: BLE001 - the failure text is the record
        rec.update(failed=True, error=str(e)[-1500:])
    rec["minutes"], rec["host"] = round((time.time() - t0) / 60, 1), bench._host_low_point(t0)
    c1 = cpu()
    rec["cpu_idle_pct"] = round(100 * (c1[0] - c0[0]) / (c1[1] - c0[1]), 1)
    b = json.loads((server.RESULTS / f"spike01_{cand}.json").read_text())
    assert b["adapters"]["max_loras"] == 20 and b["quantization"].startswith("fp8")
    if not rec["failed"]:
        rec["gpu_hours_ratio_to_fp8_20_slots"] = round(b["request_throughput"] / rec["request_throughput"], 3)
    res = json.loads(OUT.read_text()) if OUT.exists() else {"provisional": True, "runs": []}
    res["runs"].append(rec)
    OUT.write_text(json.dumps(res, indent=1) + "\n")
    print(json.dumps(rec, indent=1), flush=True)


if __name__ == "__main__":
    main(sys.argv[1], int(sys.argv[2]), *sys.argv[3:])
