---
phase: 01-de-risking-spikes-and-setup
plan: 08
subsystem: setup
tags: [pins, spec-amendment, prereg-baseline, run-estimate]
status: complete

requires:
  - phase: 01-05
    provides: "serving comparison and the family candidates"
  - phase: 01-07
    provides: "SPIKE-02 and SPIKE-03 results, D-10 deviation"
  - phase: 01-12
    provides: "the three synthesizers and configs/synthesizers.yaml"
provides:
  - "configs/models.lock.yaml: 7 citizen checkpoints, 110 files, revision and per-file sha256; scripts/pin_models.py"
  - "experiments/spikes/synth/verify_pins.py checks both lock files (115 files)"
  - "experiments/spikes/serving/results/run_estimate.json (provisional, GB10)"
  - "PROJECT.md amendment 1 and CHANGELOG 'Spec amendment 1'"
  - "experiments/spikes/serving/HARDWARE_OPTIONS.md (sources for the spec 6.2 table)"
  - "annotated git tag prereg-baseline (aa6e89a, local, not pushed); tests/test_prereg_tag.py"
affects: [01-09, 01-10, 01-11, phase-2, phase-5]

key-decisions:
  - "Seven citizen families, default base and pilot family gemma4_e4b, fallback qwen35_9b."
  - "Three synthesizers from outside the citizen lineages, one per lineage."
  - "Offline merge of Tier 1 and Tier 2 with the D-10 registered deviation; soup grid 0.25, 0.5, 0.75."
  - "18-quarter warm start (WARMUP_QUARTERS = 18, ROUT-06)."
  - "Suite E subset is 140 citizens (7 x 5 x 4), 23-47 GPU-hours (user review, 2026-12-21)."
  - "Spec 6.2 carries a hardware options table: GB10 measured, A100 to Rubin scaled by memory bandwidth and unmeasured."
  - "The user approved the amendment on 2026-12-21 before the tag was made."

requirements-completed: [SETUP-01, SETUP-02]

completed: 2026-12-21
---

# Plan 01-08 Summary: pins, spec amendment 1 and the pre-registration tag

**The seven citizen checkpoints are pinned and verified, the spec is amended once, and the amended spec is
tagged `prereg-baseline`. Any later change to `PROJECT.md` is a registered deviation.**

## What was done

- **Pins (5ad834d).** `configs/models.lock.yaml` holds the seven citizens; weight files equal the Hub sha256
  at the pinned revisions. `verify_pins` passes on both lock files.
- **Run estimate (d161f8a).** 40.57 GPU-hours per seven-family run at guild size 60 on one GB10, citizen calls
  only, provisional. The cloud re-run (D-18, `.planning/todos/pending/cloud-rerun-serving-spike.md`) is still owed
  before Phase 5 compute is budgeted.
- **Amendment (7c4c6ca, b62bc6f, cc1d1ac, a42dd0f).** Drafted, reviewed section by section with the user,
  edited, approved. The list of changes is in `CHANGELOG.md`.
- **Tag (aa6e89a) and test (bd8fcfa).** Annotated, local. Pushing it is the user's call. It is never moved.

## Departures from the plan

- Seven families instead of the rubric's top three (D-08); recorded in the changelog.
- No `user_ruling` block was added to `spike02.json`; the "practical" verdict is in the spec (2.4) and changelog.
- The review added two things the draft did not have: the Suite E subset for seven families and the hardware
  options table.

## Open after this plan

- The spec's sweep total (1,500-2,350 GPU-hours) is still an unmeasured estimate. On GB10 hardware the same sweep
  is about 12,250 GPU-hours.
- The pilot go/no-go threshold is not written down; plan 01-09 onwards needs it before the pilot run.
