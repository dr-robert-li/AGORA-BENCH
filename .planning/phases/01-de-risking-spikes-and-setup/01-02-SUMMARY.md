---
phase: 01-de-risking-spikes-and-setup
plan: 02
subsystem: router
tags: [scoring-rule, escrow, admission, weights, stdlib, pytest]

requires:
  - phase: 01-01
    provides: "locked router environment (pytest) and the pythonpath = '.' setting that makes router importable"
provides:
  - "router/graphs.py: DOMAINS, HORIZONS, Bill, Prediction, Graph Protocol (the D-16 contract)"
  - "router/scoring.py: Beta(1, r) strictly proper loss, expected_loss, batch_skill, BaseRate"
  - "router/weights.py: WeightBook (EMA, frozen when idle) and Escrow (maturity queue, sorted settlement)"
  - "router/admission.py: tau_for and inclusive union admit"
  - "161 passing tests pinning ROUT-02 to ROUT-05"
affects: [01-04, 01-05, 01-06, router, toy]

actuals:
  tokens: 4071
  tasks: 3
  commits: 3
plan_head_before: 3dd77ddc98ce1fe10b8b2027ee48571d5a4446bd94b6505f4293e6ddff3824b6
plan_head_after: c77a3d5d6d6ea3dcc617d618e4b2f3c5aaf7c3a7f2477c0d619a6d97439bf122
commits: 3

tech-stack:
  added: []
  patterns:
    - "Stdlib-only router core; the loss uses plain arithmetic so Fraction inputs give exact results"
    - "Weights keyed by (graph, key) with key supplied by the caller, so a pooled router can map every domain to one key"
    - "Settlement is deterministic: Escrow.due returns a sorted list and batch_skill uses fsum"

key-files:
  created:
    - router/graphs.py
    - router/scoring.py
    - router/weights.py
    - router/admission.py
    - router/tests/test_settlement.py
    - router/tests/test_scoring.py
    - router/tests/test_admission.py
    - router/tests/test_weights.py
  modified: []

key-decisions:
  - "Task 1 hand-computed lifecycle uses y_hat 0.28, prior 0.05, r 4, y = 1: weight moves 0.5 to 0.53749 and the product crosses tau 0.15 from 0.14 to 0.15050 (margin 5e-4, so not a boundary artefact)"
  - "batch_skill uses math.fsum for the guaranteed order-free mean, even though Python 3.12 sum() is compensated too"
  - "No numeric constants beyond the plan's: w0 0.5, lam 0.85, tau 0.15 / 0.10, eps 1e-12"

requirements-completed: [ROUT-02, ROUT-03, ROUT-04, ROUT-05]

coverage:
  - id: D1
    description: "One prediction is held in escrow until t+h, then updates its (graph, key) weight once and flips an admission decision"
    requirement: ROUT-05
    verification:
      - kind: unit
        ref: "router/tests/test_settlement.py::test_prediction_lifecycle"
        status: pass
    human_judgment: false
  - id: D2
    description: "Escrow matures at exactly t+h for all four horizons; empty quarters change nothing; due() is sorted"
    requirement: ROUT-05
    verification:
      - kind: unit
        ref: "router/tests/test_settlement.py"
        status: pass
    human_judgment: false
  - id: D3
    description: "Over-claiming costs more than truth, and under-claiming costs more than over-claiming, at r = 2, 4, 10; exact Fraction properness; naive asymmetric Brier negative control"
    requirement: ROUT-04
    verification:
      - kind: unit
        ref: "router/tests/test_scoring.py"
        status: pass
    human_judgment: false
  - id: D4
    description: "Admission is inclusive at tau (0.15 and 0.10) with plain float64 >=; off-domain predictions never admit; union over graphs and domains"
    requirement: ROUT-03
    verification:
      - kind: unit
        ref: "router/tests/test_admission.py"
        status: pass
    human_judgment: false
  - id: D5
    description: "Weights clip skill to [0, 1], are not normalised across graphs, are scoped per (graph, domain) and frozen when idle"
    requirement: ROUT-02
    verification:
      - kind: unit
        ref: "router/tests/test_weights.py"
        status: pass
    human_judgment: false
  - id: D6
    description: "The router core imports nothing outside the standard library"
    verification:
      - kind: other
        ref: "! grep -nE '^(import|from) +(numpy|torch|yaml)' router/graphs.py router/scoring.py router/weights.py router/admission.py"
        status: pass
    human_judgment: false

duration: 15min
completed: 2026-12-09
status: complete
---

# Phase 1 Plan 02: Anti-capture scoring core Summary

**Stdlib-only router core: a Beta(1, r) strictly proper cost-weighted loss, per-(graph, domain) EMA weights frozen when idle, a multi-horizon escrow, and inclusive union admission, with 161 passing tests.**

## Performance

- **Duration:** about 15 min wall clock (start time was not recorded precisely)
- **Completed:** 2026-12-09
- **Tasks:** 3 of 3
- **Files created:** 8 (4 modules, 4 test files)

## Accomplishments

- **Tracer (Task 1).** One prediction goes issuance, escrow, settlement at t+h, batch skill, weight update and admission in `test_prediction_lifecycle`. A citizen at w 0.5 and y_hat 0.28 (product 0.14) is not admitted at tau 0.15; after the event occurs the weight is 0.53749 and the product is 0.15050, so the citizen is admitted. The expected numbers are written out in the test from the closed form, not read from the code. The tracer gate re-ran `<verify>` end to end and passed before the other tasks started.
- **ROUT-04 (Task 2).** For r in 2, 4, 10, p on 0.05 to 0.60 and d in 0.05, 0.1, 0.2, over-claiming exceeds truthful expected loss by more than 1e-12 and under-claiming costs more than over-claiming. Exact `Fraction` checks show the argmin on a 21-point grid equals p and the derivative sign flips only at q = p. `loss(0,1,r) / loss(1,0,r) == r` exactly and r = 1 equals Brier / 2.
- **Negative control.** The naive asymmetric Brier at a = 4, p = 0.1 has a lower expected loss at q = 0.3077 than at q = p. The same `over_claim_penalised` check that passes for the real rule fails for it, so the properness test can fail.
- **ROUT-03 (Task 2).** Admission is inclusive at tau for 0.15 and 0.10, with `tau`, `tau - 2e-9` and `tau + 2e-9` pinned. Predictions outside D(L) never admit, the union over graphs and domains admits if any pair clears, and ties admit the citizen once.
- **ROUT-02 and ROUT-05 (Task 3).** Skills -0.5, 0, 1, 1.5 are clipped, from start weights 0, 0.5 and 1. Weights are not normalised across graphs, are scoped per domain and do not move when idle. A zero base loss gives a finite skill. The escrow matures at exactly t+h for all four horizons and `due()` is sorted by (graph, domain, citizen_id, bill_id).
- **Mutation check.** I broke the code by hand and confirmed the tests catch it: `>=` to `>` in admission (3 failures), a 1% change to the loss (8), removing the sort in `Escrow.due` (1), removing the skill clip (7), and ignoring `None` skill (2). Each file was restored and diffed clean afterwards.

## Task Commits

1. **Task 1: tracer** - `1b8d2f1` (feat)
2. **Task 2: properness, asymmetry, admission boundary** - `a6798cc` (test)
3. **Task 3: weights and multi-horizon settlement** - `c77a3d5` (test)

## Deviations from Plan

None - plan executed exactly as written. Points to be aware of:

- **No RED phase for Tasks 2 and 3.** Both are `tdd="true"`, but Task 1 (the tracer) already created the modules, so the new tests passed on first run and no router code changed in either task. I checked that the tests have teeth by mutation (above) rather than by a failing first run. Task 2's plan text anticipated "any fixes the tests expose"; none were exposed.
- **One weak test fixed before commit.** My first order-invariance test for `batch_skill` did not fail when `fsum` was replaced by `sum`. The cause is that Python 3.12's built-in `sum()` already uses compensated summation, so the two are indistinguishable on float data. The property holds either way. I kept `fsum` because it is guaranteed and left the test as a deterministic check on a hard case (1e16 among 1.0s), with its comment corrected. That test therefore does not prove `fsum` is necessary.

## Issues Encountered

- `gsd_run` was not defined in the executor shell, so the state updates below use `~/.claude/gsd-core/bin/gsd_run` directly.

## Known Stubs

None.

## Threat Flags

None. Pure functions over in-process data with no new file, network or auth surface. T-01-03 is covered by the negative-control test; T-01-SC holds (no packages added, stdlib only).

## Next Phase Readiness

Ready for the plans that build on the router core. Notes for them:

- `WeightBook` is keyed by `(graph, key)`; the caller picks the key, so the naive router can pass one pooled key per graph. The once-per-quarter batching rule (one update per (graph, key) per quarter, from the mean losses of everything that settled) is the Router's job in plan 01-04. This plan only supplies and tests the primitives.
- `BaseRate` is keyed by an arbitrary hashable; the caller chooses per-domain (anti-capture) or pooled (naive) keys (A4, A5).
- The float tests stay at p <= 0.6 on purpose (Pitfall 5); do not extend them upward without switching to `Fraction`.

## Self-Check: PASSED

- All eight created files exist; commits `1b8d2f1`, `a6798cc` and `c77a3d5` are ancestors of HEAD.
- `uv run pytest router -q` gives 161 passed; the stdlib-only grep exits 0.
