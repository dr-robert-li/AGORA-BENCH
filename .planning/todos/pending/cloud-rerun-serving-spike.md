---
created: 2026-12-09T07:30:00Z
title: Re-run the serving spike on cloud H100/A100
area: tooling
severity: major
files:
  - experiments/spikes/serving/bench.py
  - experiments/spikes/serving/server.py
  - configs/serving.yaml
  - experiments/spikes/serving/results/
---

## Problem

Every SPIKE-01 figure (tokens/s, p50/p95 latency, GPU-hours per run) was measured on a single NVIDIA GB10, not the
4-8x H100/A100 cluster the spec assumes (D-05). Each `spike01_<candidate>.json` therefore carries `provisional: true`,
and the GPU-hours figure must not replace the spec's 5-7.8 estimate or be presented as measured (D-18).

## Solution

Re-run the same harness on a rented cloud H100 or A100 with the same vLLM tag in its x86_64 image (record its sha256
digest in `configs/serving.yaml` under `images`). Use `bench.py bench ... --spike01` at concurrency 500 for each
candidate that is still in contention, with the same assumptions block. Write the new results as
`results/cloud_spike01_<candidate>.json` beside the GB10 ones (not over them; `tests/test_spike_results.py` globs
`spike01_*.json` and requires `provisional: true`, so extend it for the cloud files), set `provisional` false only on
the cloud records, and compare against the GB10 figures.

This must be done before Phase 5 compute is budgeted (D-18). Phase 1 does not block on it.
