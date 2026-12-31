---
phase: 01-de-risking-spikes-and-setup
plan: 07
subsystem: serving
tags: [spike, vllm, lora, d10, equivalence, composition, llama.cpp, max_loras, gb10]
status: complete

requires:
  - phase: 01-05
    provides: "qwen35_9b as the rank-1 candidate, bench.py, server.py with the safety block and watchdog, adapters.py"
provides:
  - "experiments/spikes/serving/d10.py: D-10 equivalence harness (floor, power, canary, negative control, --diagnose)"
  - "experiments/spikes/serving/stacking.py: GGUF conversion, llama.cpp per-request stacking run, spike03 record"
  - "bench.py spike02 (shared / distinct runs, --verdict); adapters.py batch generation (make --name)"
  - "results/d10.json: three variants, all negative under the plan's rule (provisional)"
  - "results/spike03.json: mechanism, D-10 summary and diagnostics, variant count, runtime stacking, rank-slot cost (provisional)"
  - "results/spike02.json: one shared and five distinct runs, ratio 1.26, verdict practical (provisional)"
  - "configs/serving.yaml: d10 section"
affects: [01-08, serving, composition, pilot]

actuals:
  tokens: 19200
  tasks: 3
  commits: 32
plan_head_before: 1887a1f36eabe4f27c7d982d30338634d5ee1bec2b7bbdbbaa978582d62fabc2
plan_head_after: 1ec0633f080115a70e74286fcd872a8db9641645cdc1b1e1bcb52587ea4c423a
commits_note: "32 commits carry (01-07) before this SUMMARY commit; the range also holds 19 commits from other sessions (51 in total)"

key-files:
  created:
    - experiments/spikes/serving/d10.py
    - experiments/spikes/serving/stacking.py
    - experiments/spikes/serving/results/d10.json
    - experiments/spikes/serving/results/spike03.json
    - experiments/spikes/serving/results/spike02.json
    - tests/test_d10.py
  modified:
    - configs/serving.yaml
    - experiments/spikes/serving/server.py
    - experiments/spikes/serving/bench.py
    - experiments/spikes/serving/adapters.py
    - tests/test_spike_results.py

key-decisions:
  - "D-10 is negative on all three variants under the plan's rule and is recorded as negative; SPIKE-03 is not demonstrated. The user rules at the plan 01-08 gate."
  - "The D-10 pass rule was committed (e4f5a75) before any D-10 run and was not changed afterwards."
  - "SPIKE-02: the best distinct run (max_loras 32) costs 1.26x the shared run's GPU-hours, so the D-11 rule gives 'practical'. Provisional GB10 figure, single runs."
  - "Stand-in size per variant: the smallest tried b_std that passes the power check for t1t2 (0.016), scaled to the same total perturbation for the other variants (0.0226, 0.0177)."

requirements-completed: []
requirements-provisional: [SPIKE-02]
requirements-not-demonstrated: [SPIKE-03]

duration: 6h 30min
completed: 2026-12-11
---

# Plan 01-07 Summary: SPIKE-03 (D-10 equivalence) and SPIKE-02 (500 distinct adapters) on qwen35_9b

**D-10 came out negative: none of the three composition variants meets the
plan's tolerance against the fp32 reference, so SPIKE-03 is not demonstrated.
SPIKE-02 is measured: 500 distinct rank-4 adapters cost 1.26x the GPU-hours of
a shared-adapter run at the best `max_loras` (32), which D-11 calls practical.**
All figures are provisional GB10 numbers (`provisional: true` in every result file).

## Task results

| Task | Verify command | Result |
|---|---|---|
| 1 | `uv run pytest tests/test_d10.py -q -m "not gpu"` | **FAILED**: `1 failed, 2 passed, 1 deselected` (`test_d10_results`: `AssertionError: t1t2`, pass is false) |
| 2 | `uv run pytest tests/test_spike_results.py tests/test_d10.py -q -m "not gpu"` | **FAILED**: `2 failed, 9 passed, 1 deselected` (`test_spike03_schema` and `test_d10_results`, both on the D-10 pass assertion) |
| 3 | `uv run pytest tests/test_spike_results.py -q` | **FAILED**: `1 failed, 7 passed`; the failure is `test_spike03_schema` (D-10). `test_spike02_schema` passes |
| 3 | `uv run python -c "...spike02.json..."` (verdict against the 2x rule) | passed, exit 0 |

The two failing tests assert what the plan requires (three passing D-10
variants). They are left failing; nothing was relaxed to turn them green.

## D-10 equivalence (SPIKE-03)

Served side: vLLM v0.35.0, FP8 load-time quantization, `--max-lora-rank 128`.
Reference: transformers fp32 with the deltas added in fp32. 64 prompts, 128
tokens each, 8128 scored positions. The server was stopped before the fp32
reference loaded in every run (d10.py asserts it).

Floor (served base vs fp32 base): mean 0.1159 nats, p99 0.8495, max 9.00;
top-1 agreement 0.9708 where the reference margin exceeds 0.1.
Tolerance = max(2 x floor, start values): mean 0.2318, p99 1.6990, top-1 >= 0.99.

| Variant | Served rank | b_std | Effect (needs >= 1.159) | Mean (<= 0.2318) | p99 (<= 1.699) | Top-1 (>= 0.99) | Pass | Canary | Negative control |
|---|---|---|---|---|---|---|---|---|---|
| t1t2 | 64 | 0.016 | 1.224 | **0.2525** | 1.401 | **0.912** | **false** | ok | fails as required (mean 0.834) |
| t2_only | 32 | 0.0226 | 1.165 | **0.2366** | 1.381 | **0.910** | **false** | ok | fails as required (mean 0.998) |
| t1_soup | 96 | 0.0177 | 1.230 | **0.2675** | 1.488 | **0.894** | **false** | ok | fails as required (mean 0.819) |

What the numbers show:

- Every variant misses the mean tolerance by 2 to 15 percent and the top-1
  rule by a wide margin. p99 is inside the tolerance for all three.
- The served base itself agrees with the fp32 base on only 0.971 of top-1
  tokens at margin 0.1. No adapter can meet the 0.99 rule under this serving
  configuration.
- `t2_only` is a single adapter with no composition and misses by the same
  amount as the composed adapters. The miss is not specific to the cat pre-merge.
- Served-vs-reference error grows with the stand-in size: 0.146 at b_std 0.01,
  0.253 at 0.016, 1.94 at 0.03 (the three t1t2 attempts, all in `d10.json`).
  At the smallest size that passes the power check the error is already about
  2.2x the floor, so the power rule (10x floor) and the tolerance (2x floor)
  leave almost no window on this floor.
- Diagnostic, not part of the pass rule: a reference that leaves out any one
  module group (attention, MLP, GDN `in_proj_qkv`, `in_proj_z`, `out_proj`)
  sits farther from the served adapter (0.52 to 0.81) than the full reference
  (0.2525), so the server skips no group. Served `t1` against a `t1`-only
  reference: mean 0.133, top-1 0.9585.
- Diagnostic, fixed before the first run: on positions whose reference margin
  exceeds 2 x floor p99 (1.70 nats), top-1 agreement is 0.9978 / 0.9985 /
  0.9980 for the three variants and 0.9971 for the floor.

The plan assumed a bf16-served floor. The host-safety rules require FP8, so
the floor here is FP8-served vs fp32. Whether the floor's heavy tail (digit
tokens late in the prompt, up to 9 nats) comes from FP8 or from
vLLM-vs-transformers implementation differences was not separated; that needs
a bf16 serve, which the rules do not allow on this host.

## SPIKE-03 record (results/spike03.json)

- **Mechanism:** offline exact cat pre-merge (`adapters.cat_merge`), one
  composed adapter per request, served by vLLM. vLLM and SGLang take one
  adapter per request (RESEARCH, verified against the v0.35.0 source).
- **Variant count:** 35 per family per Tier-1 setting (5 pure + 10 pairs x 3
  grid weights), 105 per run, 210 project-wide. 35 are built for qwen35_9b.
  The continuous alternative (up to 500 per run) is rejected by D-20.
- **Runtime stacking (llama.cpp only, unbatched):** per-request
  `lora: [{id 0}, {id 1}]` against the pre-merged adapter alone: mean 0.0227
  nats over the top-20 next tokens of 64 prompts, max 0.184, top-1 64 of 64.
  The stack moves the base by 0.915 nats (canary). At 16 concurrent requests:
  67.1 output tok/s with one lora config, 14.6 tok/s with four configs mixed
  (4.6x slower). Base GGUF is bf16, not quantized.
- **Rank-slot cost** (8 rank-64 adapters, 8 slots, concurrency 64, 256
  prompts): 293.6 output tok/s at `--max-lora-rank 64`, 266.1 at 128 (9.4
  percent lower); low point 60.9 GB vs 57.3 GB MemAvailable.
- **Option B:** `not_measured`. The rank-96 soup loads and serves at
  `--max-lora-rank 128` with `gpu_memory_utilization` 0.35.

## SPIKE-02 (results/spike02.json)

500 rank-4 adapters (20.1 MB each, 9.4 GB) served in every run with
`--max-lora-rank 8 --max-cpu-loras 512`; 2000 prompts at concurrency 500,
2000 tokens in and 300 out. Every run completed 2000 of 2000.

| Run | max_loras | Requests/s | Output tok/s | e2e p50 / p95 (s) | GPU-hours per run (guild 60) | Ratio to shared | Low point (GB) | Max temp (C) |
|---|---|---|---|---|---|---|---|---|
| shared (8 adapters) | 8 | 1.0515 | 315.4 | 474 / 487 | 24.52 | 1.00 | 50.8 | 88.3 |
| distinct (500) | 16 | 0.7410 | 222.3 | 531 / 1241 | 34.79 | 1.42 | 47.8 | 93.9 |
| distinct (500) | **32** | **0.8361** | 250.8 | 474 / 1108 | 30.83 | **1.26** | 49.7 | 85.5 |
| distinct (500) | 64 | 0.7804 | 234.1 | 503 / 1178 | 33.03 | 1.35 | 48.5 | 84.9 |
| distinct (500) | 128 | 0.6168 | 185.0 | 813 / 857 | 41.79 | 1.70 | 41.8 | 82.6 |
| distinct (500) | 256 | 0.5517 | 165.5 | 912 / 928 | 46.73 | 1.91 | 41.8 | 81.4 |

- **D-11 verdict: practical.** ratio = 1.2575 at `max_loras` 32, under the 2.0
  limit. Every measured point is under 2.0.
- No run failed and the watchdog killed nothing. No point was retried.
- Load/swap cost: all 500 adapters load at server start in 23 to 24 s. Two
  short passes (500 requests, 256 tokens in, 16 out, concurrency 64) differ by
  1.1 to 1.8 s per 500 requests, so the cold cost is about 3 ms per request.
- More slots are not faster: throughput peaks at 32 and falls to 0.55 req/s at 256.
- `composed_per_citizen_note`: not run. A T1 + T2 + delta adapter per citizen
  is about rank 68, 0.34 GB each for this candidate, about 171 GB for 500,
  which exceeds host memory.

## Deviations

1. **D-10 is negative, and the plan continued past the failed tracer.** Task 1
   is a tracer and its verify fails. The executor protocol says to halt on a
   failed tracer. I continued because the dispatch instruction for this run
   says to record a negative D-10 result and execute all three tasks, and
   because Tasks 2 and 3 measure things that do not depend on D-10 passing.
2. **FP8 floor instead of a bf16 floor.** Forced by the host-safety rules. The
   plan's must-have "tolerance calibrated on the measured bf16 floor" is not met.
3. **Three b_std attempts for t1t2.** 0.01 failed the power check (effect 0.64,
   needed 1.16). 0.03 passed power but the stand-ins wrecked the model (effect
   6.0 nats, served vs reference 1.94). 0.016 is the recorded attempt. All
   three are in `d10.json` under `earlier_attempts`. The rule for the third
   attempt and for the other variants' b_std was written into
   `configs/serving.yaml` before those runs (0bdf462).
4. **Extra file and extra code.** `stacking.py` is not in the plan's file list.
   `d10.py` gained `--diagnose`, `--skip-served`, `--b-std`; the config gained
   `d10.b_std`. Prompts are generated at 1.5x the word count so every prompt
   fills 128 tokens. The served set is {t1, composed adapter}, not {t1, t2, t1t2}.
5. **Rank-4 adapters live in a subdirectory.** `artifacts/spike/adapters/qwen35_9b/r4/r4_000..r4_499`,
   so `bench.py` can serve a whole directory.
6. **First-pass vs second-pass is measured with two short passes**, not two
   full benches, to keep each configuration to one hour-long run.
7. **llama.cpp stacking was run twice.** The first run's base canary was
   invalid: an empty per-request `lora` list means "server default" (every
   adapter at scale 1), not the base. `stacking.py` now sends explicit zero
   scales. The stacked-vs-pre-merged and throughput figures were the same in
   both runs; the record is from the second.
8. **Two read-only `docker run --rm --entrypoint sh` calls on the pinned vLLM
   image** (no GPU device, no port, no vLLM process) to read how v0.35.0 maps
   Qwen3.5 LoRA modules. The server itself was only ever started through `server.py`.
9. **Temperature came within 1.1 C of the watchdog limit once.** 93.9 C at
   23:22:34 during a server start one minute after the previous hour-long run.
   Every later start waited 5 minutes and for under 56 C; later peaks were 81 to 86 C.
10. **Host port 18000**, not 8000, in the `test_d10_rerun` skip check
    (inherited from plan 01-03).
11. **No GSD state tooling.** `gsd_run` is not on PATH; STATE.md, ROADMAP.md
    and REQUIREMENTS.md are left to the orchestrator, and nothing was appended
    to a WINDOWS.md ledger.

## Not verified

- A bf16-served floor, and therefore whether FP8 or implementation differences
  dominate the floor.
- `test_d10_rerun` (GPU) was written but not run.
- D-10 on any candidate other than qwen35_9b.
- SPIKE-02 run-to-run noise: one run per point. The order 32 > 64 > 16 may be
  within noise; the fall at 128 and 256 is larger.
- The effect of another session's ten model downloads (about 22:40 to 02:43)
  on the shared run and the distinct runs at 16 to 128. The 256 run had no
  download running.
- The runtime-stacking comparison covers the next token after each of 64
  prompts, not teacher-forced positions.
- `container_memory` (docker stats) reads 17.7 or 45.3 GiB with no pattern; the
  host low point is the usable memory figure.
- Why 128 and 256 slots are slower than 32 was not investigated.

## Host safety

- Server started only through `server.py` with the unchanged `server:` block.
  The llama.cpp container (`agora-llama`, 127.0.0.1:18001, 60g cap, GGUF
  mounted read-only) had the same watchdog attached.
- GPU clock stayed at or below 2190 MHz in every watchdog sample.
- Zero watchdog kills. Lowest MemAvailable in any run: 41.8 GB.
- No `agora-vllm` or `agora-llama` container is running. No other container
  was touched.

## For the plan 01-08 gate (user decisions)

1. **SPIKE-03 / D-10 needs a ruling.** The composition mechanism is not
   demonstrated under the stated rule. The facts: the miss is the same for a
   single uncomposed adapter; the served base alone fails the top-1 rule; the
   server skips no module group; llama.cpp stacking and pre-merge agree to
   0.023 nats without quantization. Options the numbers leave open: re-run
   D-10 against a bf16 serve (cloud, or a host-rule exception for one short
   low-concurrency run); restate the tolerance relative to an FP8 floor and
   re-run; or accept the result as negative.
2. **SPIKE-02 gives "practical" by the D-11 rule**, with no ruling required by
   that rule. It covers standalone rank-4 adapters only; a composed adapter
   per citizen (Arm 4e) was computed at about 171 GB and not run.
3. `test_d10_results` and `test_spike03_schema` stay red until item 1 is settled.

## Self-Check: PASSED

- Created files exist: d10.py, stacking.py, d10.json, spike03.json, spike02.json, tests/test_d10.py.
- Commits e4f5a75, f8cb3a9, 28e0718, f5cff39, 003735a, ba7ebf7, 929e61c, e79ade4, 8173af0, 68d8bc2, 90936f9, faa9d85 and 1ec0633 are ancestors of HEAD.
- Verify commands were re-run after the last result commit; their output is in the table above (three fail on D-10, one passes).
- `docker ps` shows no `agora-*` container.
