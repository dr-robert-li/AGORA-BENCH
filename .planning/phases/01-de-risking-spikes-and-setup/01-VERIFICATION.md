---
phase: 01-de-risking-spikes-and-setup
verified: 2026-12-30T19:42:21Z
status: passed
score: 5/5 must-haves verified
covered_files: [".planning/phases/01-de-risking-spikes-and-setup/01-01-PLAN.md", ".planning/phases/01-de-risking-spikes-and-setup/01-01-SUMMARY.md", ".planning/phases/01-de-risking-spikes-and-setup/01-02-PLAN.md", ".planning/phases/01-de-risking-spikes-and-setup/01-02-SUMMARY.md", ".planning/phases/01-de-risking-spikes-and-setup/01-03-PLAN.md", ".planning/phases/01-de-risking-spikes-and-setup/01-03-SUMMARY.md", ".planning/phases/01-de-risking-spikes-and-setup/01-04-PLAN.md", ".planning/phases/01-de-risking-spikes-and-setup/01-04-SUMMARY.md", ".planning/phases/01-de-risking-spikes-and-setup/01-05-PLAN.md", ".planning/phases/01-de-risking-spikes-and-setup/01-05-SUMMARY.md", ".planning/phases/01-de-risking-spikes-and-setup/01-06-PLAN.md", ".planning/phases/01-de-risking-spikes-and-setup/01-06-SUMMARY.md", ".planning/phases/01-de-risking-spikes-and-setup/01-07-PLAN.md", ".planning/phases/01-de-risking-spikes-and-setup/01-07-SUMMARY.md", ".planning/phases/01-de-risking-spikes-and-setup/01-08-PLAN.md", ".planning/phases/01-de-risking-spikes-and-setup/01-08-SUMMARY.md", ".planning/phases/01-de-risking-spikes-and-setup/01-09-PLAN.md", ".planning/phases/01-de-risking-spikes-and-setup/01-09-SUMMARY.md", ".planning/phases/01-de-risking-spikes-and-setup/01-10-PLAN.md", ".planning/phases/01-de-risking-spikes-and-setup/01-10-SUMMARY.md", ".planning/phases/01-de-risking-spikes-and-setup/01-11-PLAN.md", ".planning/phases/01-de-risking-spikes-and-setup/01-11-SUMMARY.md", ".planning/phases/01-de-risking-spikes-and-setup/01-12-PLAN.md", ".planning/phases/01-de-risking-spikes-and-setup/01-12-SUMMARY.md", "CHANGELOG.md", "PROJECT.md", "README.md", "configs/licences.yaml", "configs/models.lock.yaml", "configs/seeds.yaml", "configs/serving.yaml", "configs/synthesizers.yaml", "eval_harness/data/suite_a_pilot_slice_fresh2.jsonl", "eval_harness/suite_a.py", "experiments/pilot/DECISION.md", "experiments/pilot/diagnosis/served_bf16.json", "experiments/pilot/logit_check.json", "experiments/pilot/results.json", "experiments/pilot/results_remeasure.json", "experiments/pilot/results_remeasure_3.json", "experiments/pilot/threshold.json", "experiments/pilot/threshold_2.json", "experiments/pilot/threshold_3.json", "experiments/spikes/serving/adapters.py", "experiments/spikes/serving/bench.py", "experiments/spikes/serving/results/load_bf16.json", "experiments/spikes/serving/results/run_estimate_bf16.json", "experiments/spikes/serving/results/spike02.json", "experiments/spikes/serving/results/spike02_gemma4_e4b.json", "experiments/spikes/serving/results/spike03.json", "router/admission.py", "router/graphs.py", "router/routers.py", "router/scoring.py", "router/tests/test_scoring.py", "router/tests/test_toy_scenario2.py", "router/toy/results.json", "router/toy/results_v2.json", "router/toy/world.py", "router/warmstart.py", "router/weights.py", "tests/test_d10.py", "tests/test_pilot_gate.py", "tests/test_prereg_tag.py", "uv.lock"]
covered_digest: "v3:sha256:8fac943ce70fdb40fd537a47454334fddcdbbc251aa99585d3c7c01f1465b270"
behavior_unverified: 0
overrides_applied: 0
decision_coverage: {honored: 22, total: 22, not_honored: []}
human_verification:
  - test: "Read experiments/pilot/DECISION.md (outcome, DCR_social, EUR_evidence, FECR for base and adapter)"
    expected: "The user confirms the GO and its stated limits"
    why_human: "Plan 01-11, Task 2 defers this reading to phase verification (D-02)"
  - test: "Close the four prohibitions of plan 01-12 that still have status open"
    expected: "Each is marked resolved, or handed to CivicReason's own roadmap"
    why_human: "Three are judgement items; the test-tier one (no judge model) has no test in this repository"
  - test: "Decide whether prereg-baseline should be on GitHub"
    expected: "Either it stays there and the documents say so, or the user removes it"
    why_human: "The documents and the brief say all tags are local, but this one is on origin"
---

# Phase 1: De-risking Spikes and Setup, Verification Report

**Goal:** test the three riskiest assumptions cheaply (router logic, serving cost, Tier-1 unlearning) and put the pre-registration and reproducibility setup in place.
**Status:** human_needed. All five criteria hold and no requirement is ticked without evidence. No blockers. Three items need the user, and seven warnings are listed, mostly stale text.
**Re-verification:** no, first verification.

Checked against code, result files, raw outputs under `artifacts/` and git. No GPU work was done.

## Success criteria

| # | Criterion | Status | Evidence |
|---|---|---|---|
| 1 | Toy Scenario 2 separates the routers | VERIFIED | `router/toy/results_v2.json`: on all 10 dev seeds, anti-capture admits 1.00 of the harmed households and naive 0.00. A test reruns every seed and matches the record. The spec (e74ea2e) was committed before the results (be5cdb3). v1 stays on record as a failure. |
| 2 | Over-claiming scores below truth at 2:1, 4:1, 10:1 | VERIFIED | `router/tests/test_scoring.py` tests all three ratios, with an exact-fraction check and a negative control that fails as it should. |
| 3 | Serving spike | VERIFIED | 500 concurrent, 35 adapters: tokens/s and p50/p95 for all seven families, in FP8 and BF16. 43.05 GPU-hours per run recomputes from the raw throughputs. 500 adapters: practical (1.26x and 1.50x, limit 2x). Mechanism: offline exact merge. |
| 4 | Pilot with a prior threshold and a decision | VERIFIED under amendment 2 | GO. FCAR 91 to 15 of 120, TFAR 119 to 117, recounted from the raw debates. `threshold_3.json` was committed alone at 03:36 (1d8cd9d); the first debate file is from 03:46. |
| 5 | Pins, tag, licence log | VERIFIED | `verify_pins` run in full: 115 of 115 files match. Five annotated tags in order; `PROJECT.md` equals `prereg-amendment-5`. Four sources, each with a status. |

**Score:** 5/5.

## Requirements

| Requirement | Status | Evidence |
|---|---|---|
| SETUP-01 | SATISFIED | 7 citizens and 3 synthesizers pinned by revision and file hash; default base and fallback set |
| SETUP-02 | SATISFIED | `prereg-baseline` at aa6e89a |
| SETUP-03 | SATISFIED | `configs/licences.yaml`; all four `open` |
| SETUP-04 | SATISFIED | `uv lock --check` passes; dev and confirmatory seeds are disjoint |
| ROUT-01 | SATISFIED | six graphs in `router/toy/world.py`, `test_graphs.py` |
| ROUT-02 | SATISFIED | `router/weights.py`, `test_weights.py` |
| ROUT-03 | SATISFIED | `router/admission.py`, `test_admission.py` |
| ROUT-04 | SATISFIED | `router/scoring.py`, `test_scoring.py` |
| ROUT-05 | SATISFIED | `Escrow`, `test_settlement.py`, `test_rout05_demo` |
| ROUT-06 | SATISFIED | `WARMUP_QUARTERS = 18`, `test_warmstart.py` |
| ROUT-07 | SATISFIED | `naive()`, `test_naive.py` |
| ROUT-08 | SATISFIED | criterion 1 |
| SPIKE-01 | SATISFIED | `spike01_*.json`, `load_bf16.json`, `run_estimate_bf16.json`; provisional GB10 figures |
| SPIKE-02 | SATISFIED | `spike02.json`, `spike02_gemma4_e4b.json`; FP8 only, see W4 |
| SPIKE-03 | SATISFIED | `spike03.json`, `test_compose.py`; 245 variants per run in `PROJECT.md:94` |
| PILOT-01 | SATISFIED | 1,483 pairs; the GO adapter used 1,249. No topic or premise overlap with the round 2 and 3 slices |
| PILOT-02 | SATISFIED | r=32, alpha=64; the adapter hash matches its manifest and `threshold_3.json` |
| PILOT-03 | SATISFIED | criterion 4 |
| PILOT-04 | SATISFIED | `logit_check.json` fails in FP8, `diagnosis/served_bf16.json` passes in BF16 (top-1 0.995, gap 0.061) |

PILOT-04 was added on 2026-12-11 and is in no plan's `requirements` field; the 01-11 summary claims it. No other orphans.

## Numbers and commit order

- `ROADMAP.md`, `REQUIREMENTS.md`, the 01-11 summary tables and `PROJECT.md` 6.2 match the result files, including the scaled hardware rows. The README's numbers match too; its problems are stale statements (W2).
- All three threshold files: one commit each, containing only that file, before their results, never edited.
- Slice, adapter, runner and debate-file hashes match for all three rounds.
- The 95% interval in `DECISION.md` (64% to 100%) reproduces: 65% to 100% with another random seed.

## Accepted deviations (user rulings, not gaps)

- Criterion 4 uses FCAR in place of DCR_social (amendment 2), and one training beyond D-03 was allowed.
- D-10 fails in FP8 and passes in BF16, with its power check unmet (0.118 against 0.474).
- Plan 01-12 closed on the level 5 screen.
- All four data licences are `open`.
- The cloud re-run comes later (D-18). `PROJECT.md:311` therefore keeps the 5 to 7.8 estimate for A100/H100 beside the GB10 figure.
- The warm start is 18 quarters.

## Warnings (none blocks the goal)

| # | Where | Problem |
|---|---|---|
| W1 | `tests/test_pilot_gate.py:13` | Covers rounds 1 and 2 only. Nothing tests `threshold_3.json` or `results_remeasure_3.json`, the round behind the GO. `01-11-SUMMARY.md:88` says the test checks that thresholds precede results. Checked by hand here: it holds. |
| W2 | `README.md:48, 50, 72, 168, 185-188` | Stale. Says training is a "20-step smoke only", the evaluation harness is not built, BF16 load tests are next, and the spec was "amended once". Says the tag test compares with `prereg-baseline`; it compares with `prereg-amendment-5`. |
| W3 | `README.md:158`, `docs/USAGE.md` | `uv run pytest -q` is described as running without a GPU. It includes `test_d10_rerun` (`tests/test_d10.py:48`), which restarts the server if one answers on port 18000 and `gpu.lock` is free. It already ended one Granite run. |
| W4 | `PROJECT.md:96` | The 1.26 to 1.50 cost of 500 adapters was measured in FP8 with rank-4 stand-ins. The text does not say FP8, and BF16 is now the standard. Full merged adapters per citizen were not run; `spike02.json` estimates 171 GB, more than the host has. |
| W5 | `spike03.json:162-163` | Still counts 105 variants per run and 210 in total, for three families. The spec's 245 per run is right. |
| W6 | `01-11-SUMMARY.md:67` | "Qwen does not fit with 20" is stronger than the record, which says "marginal, not impossible, on a quiet host" (`load_bf16.json`). |
| W7 | `01-VALIDATION.md:5, 44, 59-61`; `STATE.md:64` | The validation file is still `draft`, names a script that does not exist (`scripts/verify_models.py`) and shows PILOT-01 to 03 as pending. `STATE.md` still gives the old DCR_social pilot rule. |

Minor: `anti_capture(r=2)` raises a TypeError because r is fixed at 4 (`router/routers.py:66`). Other ratios work through `Router(...)`, but the Phase 5 sweep will need this.

**Fixed 2026-12-31 after this report:** W1 (round 3 is now tested), W2, W3 (`pytest` leaves GPU tests out unless `-m gpu` is given), W5, W6, W7.
W4 is a wording point in the spec and waits for its next change (noted in `STATE.md`).

## Git completeness

- Everything the documents call done is committed; the working tree was clean apart from this report.
- **The remote is behind.** `origin` has the phase branch only up to 4ae624e (2026-12-22), 156 commits behind. The pilot decision and amendments 2 to 5 exist only on this machine.
- **`prereg-baseline` is on `origin`**; the four amendment tags are local.
- The private Hugging Face backup was not checked.

## Checks run

| Check | Result |
|---|---|
| `pytest router -q` | 239 passed |
| `pytest tests -q -m "not gpu"` | 64 passed, 1 deselected (GPU test left out on purpose) |
| `verify_pins`, full hashes | 115 ok, 0 failed |
| Artifacts named in plans 01-01 to 01-11 | 51 of 51 present and substantive |
| Key links | All wired. Five pattern checks could not match (invalid or outdated patterns); confirmed by reading the code |
| Unfinished-work markers (TBD, FIXME, XXX) in code and configs | none |
| Decisions in 01-CONTEXT.md | 22 of 22 honoured |

## Needs the user

1. **Read `experiments/pilot/DECISION.md`** and confirm the GO. Plan 01-11 left this for now. Two limits matter for Phase 2: the adapter amends its demand under social pressure alone in 44% of debates (base 7%), and the share of evidence-based updating it keeps is unsettled (64% and 186% on two sets).
2. **Close the four `open` prohibitions in plan 01-12**: no judge model in the score, nothing private sent to outside APIs, no scoring changes without an amendment, watchdog and other services untouched. Unverified here; human review recommended.
3. **Decide on the `prereg-baseline` tag on GitHub**, since the documents call it local.

**User, 2026-12-31:** GO confirmed; the four rules closed as proposed (three resolved, the scoring rule handed to CivicReason); merge into main approved. Pushed to GitHub with the tags on the user's word.

---
_Verified: 2026-12-30T19:42:21Z (2026-12-31 05:42 local)_
_Verifier: Claude (gsd-verifier)_
