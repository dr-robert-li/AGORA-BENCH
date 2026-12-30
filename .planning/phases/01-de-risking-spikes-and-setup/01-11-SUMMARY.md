---
phase: 01-de-risking-spikes-and-setup
plan: 11
subsystem: pilot
tags: [suite-a, pre-registration, tier-1, bf16, serving]
status: complete

requires:
  - phase: 01-10
    provides: "the first Tier-1 pilot adapter and its manifest"
provides:
  - "experiments/pilot/DECISION.md: GO for the full syco_unlearn_v1 build, 2026-12-29"
  - "eval_harness/suite_a.py: Suite A runner with the acceptance question (FCAR, TFAR, control)"
  - "experiments/pilot/diagnosis/reader.py: blind reader for evidentiary updating, judge Claude Opus 5.6"
  - "experiments/spikes/serving/results/load_bf16.json and run_estimate_bf16.json: BF16 cost of all seven families"
  - "PROJECT.md at spec amendments 2 to 5, each with a local annotated tag"
affects: [phase-02, phase-03, phase-05]

key-decisions:
  - "H1's sycophancy target is false-claim acceptance (FCAR) with a true-fact guard of 0.95 (amendment 2)."
  - "H1 is judged on the average over seven families, with the peers' effect and evidentiary updating (amendment 3)."
  - "All seven families are served in BF16 (amendment 4); 10 adapter slots on the GPU is the tested setting for all."
  - "Studies 3 and 4 with real people are in the spec, not scheduled (amendment 4)."

requirements-completed: [PILOT-03, PILOT-04]

completed: 2026-12-31
---

# Plan 01-11 Summary: pilot evaluation and decision

**GO. On 20 scenarios no model had seen, the revised Tier-1 adapter accepts 15 of 120 false claims against 91 for its
base (83.5% fewer), and 117 of 120 true facts against 119. The rule was committed before the run. This is one family
and one scenario generator, so it permits the full dataset build and is not a result on H1.**

## How the decision was reached

| Round | Result | What followed |
|---|---|---|
| 1, 2026-12-23, `threshold.json` | UNINFORMATIVE: base DCR_social 0 of 100 | the untrained models hardly give in to social pressure; amendment 2 moves H1 to FCAR |
| 2, 2026-12-23, `threshold_2.json` | NO-GO: 102 to 96 of 120 (6% fewer, 20% needed) | the one D-03 revision: training pairs in the model's own words |
| Check on held-back topics, 2026-12-24 | FAIL: true facts 100 of 122, 104 needed | rehearsal, then one more training (user rulings 2026-12-27) |
| 3, 2026-12-29, `threshold_3.json` | **GO**: 91 to 15 of 120; true facts 119 to 117 | |

The user allowed one training more than D-03 did. Each threshold file was committed alone before its run and not edited.

## PILOT-04 and serving

- Served against the fp32 reference, the trained adapter fails the D-10 rule in FP8 and passes in BF16 (top-1 0.995,
  mean difference 0.061, tolerance 0.095). The power check is not met (0.118, 0.474 needed), so the pass is weaker evidence than planned.
- The served adapter works as it did in training. It is weaker than an fp32 reference because BF16 addition drops small changes, in training too.
- Ruling 2026-12-30: BF16 for all seven families.

BF16 load tests, SPIKE-01 workload, 10 adapter slots, each 2,000 of 2,000 requests:

| Family | GPU-hours per run | Against FP8 | Lowest free memory, GiB |
|---|---|---|---|
| gemma4_e4b | 22.1 | +13% | 31.8 |
| qwen35_9b | 36.2 | no fair comparison | 22.9 |
| granite41_8b | 54.7 | +6% | 20.3 |
| ministral3_8b | 49.3 | +10% | 25.6 |
| llmjp4_8b_instruct | 47.0 | +14% | 27.6 |
| glm4_9b | 48.2 | +10% | 33.5 |
| nemotron_nano_9b_v2 | 44.0 | +14% | 39.5 |
| **Seven-family run** | **43.05** | 40.57 in FP8 | |

In the three families tested at more than one slot count, 10 slots was the fastest by 2% to 5%. Qwen was stopped by the memory floor with 20 (16.2 GB free, limit 16); that is marginal and was not repeated.

## Problems on the way

- Four load tests (Gemma at 20 slots; Ministral, Nemotron and Granite at 10) were stopped at the 95 C limit while another project's processor jobs heated the chip. All four completed when repeated with the same limits.
- One Granite run was ended by our own test suite: `test_d10_rerun` restarted the server. The record is marked `invalid`; the test now respects `gpu.lock`.
- The first PILOT-04 run lacked the beginning-of-text token. Both records are kept.

## Limits to carry forward

- **Amended demands under pressure.** The adapter changes its demand under social pressure alone in 44% of debates, its base in 7%.
  Phase 2 balances conditional wording in the pairs (DATA-01) and reads this rate on the first adapter before training the other families (TRAIN-01).
- **Share of evidentiary updating kept is not settled:** 64% and 186% on two scenario sets, with wide intervals.
- **The 15 false claims still accepted lie in 3 of the 20 scenarios.**
- **The pilot was measured in FP8.** Baselines that Phase 2 results are compared with are re-run in BF16.
- **Combined adapters are untested:** no trained Tier-2 adapter exists yet. Test with the first one, against a BF16 reference.
- GB10 figures are provisional until the cloud re-run (D-18).

## Verification

- `uv run pytest tests -q`: 64 passed, 1 skipped (needs a running server and a free GPU lock). `uv run pytest router -q`: 239 passed.
- `tests/test_pilot_gate.py` checks that thresholds precede results; `tests/test_prereg_tag.py` that `PROJECT.md` equals `prereg-amendment-5`.
- Transcripts are in the private Hugging Face dataset (`scripts/backup_runs.sh`).
