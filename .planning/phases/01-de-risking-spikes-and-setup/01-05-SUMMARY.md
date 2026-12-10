---
phase: 01-de-risking-spikes-and-setup
plan: 05
subsystem: serving
tags: [spike, vllm, lora, dpo, bench, comparison, gb10]

requires:
  - phase: 01-03
    provides: "vLLM v0.35.0 container serving LoRA on the GB10, adapters.py (dummy adapters and the 35 D-20 variants), server.py with canary"
provides:
  - "experiments/spikes/serving/bench.py: prompts, bench, gpu_hours, estimate, rank, gate"
  - "experiments/spikes/serving/gate.sh: one detached GPU job per call (smoke, canary, c64, c500)"
  - "training/train_dpo.py and configs/train/smoke.yaml: DPO LoRA training with train_log.json"
  - "results/spike01_<candidate>.json for all four candidates (provisional, GB10)"
  - "results/gates.json and results/comparison.json under the pre-committed rubric (29bad69)"
  - "configs/serving.yaml: assumptions, comparison_rubric, server safety block, Nemotron remote_code_sha256"
affects: [01-06, 01-08, serving, training]

actuals:
  tasks: 3
  commits: 46
plan_head_before: e838269c723a602fd4f7c343e47ecc120f613e316c3d71205819ee1d77fb0405
plan_head_after: c41309c120d9e930e89dff8176274dfb8f1644ed2c247413d238151a559ffcff

key-files:
  created:
    - experiments/spikes/serving/bench.py
    - experiments/spikes/serving/gate.sh
    - training/train_dpo.py
    - configs/train/smoke.yaml
    - tests/test_spike_results.py
    - experiments/spikes/serving/results/gates.json
    - experiments/spikes/serving/results/comparison.json
    - experiments/spikes/serving/results/spike01_ministral3_8b.json
    - experiments/spikes/serving/results/spike01_qwen35_9b.json
    - experiments/spikes/serving/results/spike01_gemma4_12b.json
    - experiments/spikes/serving/results/spike01_nemotron_nano_9b_v2.json
    - experiments/spikes/serving/results/fp8_vs_bf16_ministral3_8b.json
    - .planning/todos/pending/cloud-rerun-serving-spike.md
  modified:
    - configs/serving.yaml
    - experiments/spikes/serving/server.py

key-decisions:
  - "Proposed default base and pilot family: qwen35_9b (rank 1, 308.8 output tok/s at concurrency 64 with 8 adapters). The user confirms at the plan 01-08 gate."
  - "Nemotron's DPO smoke is recorded as gate FAIL: the committed rubric allows two attempts and it completed on the third launch. The user decides at 01-08 whether launch 1 (an environment import error) counts."
  - "Nemotron loads through the native transformers and vLLM nemotron_h classes; trust_remote_code stays false because the repo's custom code hard-requires mamba_ssm."
  - "LoRA module lists: Qwen extended (attention + MLP + GDN projections); Ministral and Gemma attention + MLP; Nemotron attention + MLP only (PEFT 0.22.0 refuses Mamba out_proj)."
  - "All serving runs use FP8 load-time quantization, a 24 GiB KV cache, gpu_memory_utilization 0.35, max_num_seqs 128, the memory and temperature watchdog and the 2200 MHz GPU clock cap."

requirements-completed: []
requirements-provisional: [SPIKE-01]
---

# Plan 01-05 Summary: SPIKE-01 bench and the D-07 four-candidate comparison

All four candidates have a provisional SPIKE-01 record on the GB10, and the
comparison is written under the rubric committed beforehand (29bad69). SPIKE-01
is not marked complete: the requirement names the target cluster, and the cloud
re-run is tracked in `.planning/todos/pending/cloud-rerun-serving-spike.md` (D-18).

## Comparison (rank metric: output tok/s, concurrency 64, 8 dummy r=32 adapters)

| Candidate | Smoke | Canary (mean abs dlogprob) | Licence | tok/s c64 | Rank |
|---|---|---|---|---|---|
| qwen35_9b | pass (1 attempt) | pass (0.0763) | Apache-2.0 | 308.8 | 1 |
| ministral3_8b | pass (1 attempt) | pass (0.0845) | Apache-2.0 | 238.2 | 2 |
| gemma4_12b | pass (1 attempt) | pass (1.2666) | Apache-2.0 | 186.9 | 3 |
| nemotron_nano_9b_v2 | FAIL under the rubric (completed on launch 3) | pass (0.0784) | NVIDIA Open Model License | 237.7 | not ranked |

Proposed families: qwen35_9b, ministral3_8b, gemma4_12b. Proposed default base
and pilot family: qwen35_9b.

## SPIKE-01 records (concurrency 500, 2000 prompts, 35 composed adapters, 1 GPU, provisional)

| Candidate | GPU adapter slots | Output tok/s | e2e p50 / p95 (s) | GPU-hours per run, guild 30 / 60 / 120 |
|---|---|---|---|---|
| ministral3_8b | 35 | 160.4 | 937 / 940 | 40.73 / 48.22 / 63.18 |
| qwen35_9b | 20 | 173.8 | 623 / 1549 | 37.60 / 44.50 / 58.31 |
| gemma4_12b | 4 | 156.3 | 836 / 1693 | 41.80 / 49.48 / 64.83 |
| nemotron_nano_9b_v2 | 20 | 201.0 | 571 / 1373 | 32.50 / 38.47 / 50.40 |

Every run completed 2000 of 2000 requests with no failures. The slot counts
differ, so the concurrency-500 throughput figures are not like for like; the
rank metric (concurrency 64, 8 adapters, 8 slots) is.

## Deviations

1. **Nemotron smoke went to a third launch.** Launch 1 failed at import (the
   repo's custom code requires `mamba_ssm`; no new packages are allowed). Launch
   2 failed before training (PEFT refuses LoRA on Mamba `out_proj`). Launch 3,
   the plan's prescribed attention + MLP fallback, completed 20 steps. The plan
   and the rubric cap the smoke at two attempts, so `gates.json` records FAIL
   with the detail in `dpo_smoke.deviation`. If the user rules that launch 1 is
   not an attempt, Nemotron passes, ranks 3rd and replaces gemma4_12b in the
   proposed families. Its canary, c64 and c500 were run so the numbers exist for
   either reading.
2. **GPU adapter slots lowered for memory.** Qwen at 35 slots and Gemma at 20
   slots were killed by the watchdog (MemAvailable below 16 GiB). The retries
   used 20 (Qwen) and 4 (Gemma) slots; Nemotron ran at 20 from the start. All 35
   adapters were served in every run. No safety setting was loosened.
3. **Workload substitution.** The bench used random-token prompts of the assumed
   length (2000 in, 300 out) because the custom dataset loader needs pandas,
   which the pinned image lacks. Recorded in each result's `workload`.
4. **trust_remote_code stays false for Nemotron.** The custom files were scanned
   (imports and risky calls) and hashed in `configs/serving.yaml`, but results
   come from the native classes.
5. **Host safety revisions (2026-12-09 and 2026-12-10).** After a host crash and
   a thermal kill, the server block gained FP8, the KV cache cap, the watchdog
   and the clock cap. FP8 against BF16 is in `fp8_vs_bf16_ministral3_8b.json`.

## Verification

- `uv run pytest tests/test_spike_results.py -q`: 6 passed
- `comparison.json` lists four candidates, a proposed default base and `rubric_commit`
- `git merge-base --is-ancestor 29bad69 HEAD` exits 0; 29bad69 touches only `configs/serving.yaml`
- No `agora-vllm` container left running

## For the plan 01-08 gate

- Confirm qwen35_9b as default base and pilot family.
- Rule on the Nemotron smoke attempt count (third family: gemma4_12b or nemotron_nano_9b_v2).
- Gemma 4 12B is 11.96B parameters, above the 7B-9B band (D1).
- Gemma's canary shift (1.27) is about 15 times the other candidates'; not investigated.
