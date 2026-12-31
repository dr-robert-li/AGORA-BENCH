---
phase: 01-de-risking-spikes-and-setup
plan: 12
subsystem: synthesizer-selection
tags: [civicreason, stage0-supplement, level5-screen, synthesizers, llama.cpp, gb10]
status: complete (closed on the level 5 screen by user ruling, 2026-12-21; Tasks 4 and 5 not done as written)

requires:
  - phase: 01-07
    provides: "serving safety block, governor and watchdog reused by the launcher"
provides:
  - "CivicReason (own repository, draft 0.3): specification, runner, scorer, eight modules"
  - "experiments/spikes/synth/civic_launch.py (--levels, --per-cell, --slots, --sampling-seed), throughput_test.py, civic_chart_table.py"
  - "experiments/spikes/synth/results/civic_*.json, civic_levels.csv, civic_modules.csv, throughput_*.json"
  - "configs/synthesizers.yaml and verify_pins.py: the three synthesizers pinned by revision and file hash"
  - "experiments/spikes/synth/SELECTION.md Addenda 4 to 10; LEVEL5_SCREEN.md (results note)"
  - "docs/SAME_FAMILY_DIAGNOSTIC.md"
affects: [01-08, 01-09, synthesizers, pilot]

key-decisions:
  - "Three synthesizers, one per lineage: Qwen4-35B-A3B (78.8), Muse-Glimmer-30B (78.1), Inkling-2-Mini (64.6 on its pinned local file; 81.6 hosted)."
  - "Lineage = models descended from the same trained weights; none shares a lineage with a citizen model."
  - "The supplement became a level 5 screen (user decisions of 2026-12-17 and 18); the freeze to 1.0 and the full run on all levels stay on CivicReason's own roadmap."
  - "Pilot roles (user ruling 2026-12-21): Qwen4-35B-A3B writes the training dialogues, Muse-Glimmer-30B the held-out slice; Inkling-2-Mini is not used in the pilot."
  - "The CivicReason leaderboard keeps the hosted Inkling score (user ruling 2026-12-21)."

requirements-completed: []
requirements-provisional: [SETUP-01]

completed: 2026-12-21
---

# Plan 01-12 Summary: CivicReason as the Stage 0 supplement, closed on a level 5 screen

**The plan's purpose for AGORA-BENCH, choosing the synthesizers, is met: three are chosen and pinned. The
plan's Task 4 (freeze as 1.0) and Task 5 (full scored run on 12 candidates) were not done as written.**

The results, what they do and do not show, and each departure from the plan are in
`experiments/spikes/synth/LEVEL5_SCREEN.md`. The decision record is `experiments/spikes/synth/SELECTION.md`,
Addenda 4 to 10.

## Tasks

| Task | Outcome |
|---|---|
| 1. Specification, runner, scorer | Done; moved to the CivicReason repository |
| 2. Eight modules with solvers and checkers | Done; redesigned once after the calibration pilot (levels to 10, Dilemmas tier) |
| 3. Calibration pilot and user review | Done |
| 4. Freeze as 1.0 | Not done; draft 0.3. On CivicReason's roadmap |
| 5. Scored run on the 12 candidates | Replaced by a level 5 screen, cuts and throughput tests |
| 6. Report and documentation | Results note, pilot leaderboard and SELECTION.md addenda; no formal validity report |

## Open, carried forward

- SETUP-01 is complete for the synthesizers only; the seven citizen checkpoints are pinned in plan 01-08.
- Why Inkling's local file scores below the hosted run is not established.
- Licence texts of Qwen4-35B-A3B and Apertus v1.5 were not read in full for this project (Addenda 5 and 6).
