---
phase: 01-de-risking-spikes-and-setup
plan: 04
subsystem: router
tags: [router, naive-baseline, warm-start, seedsequence, pytest]

requires:
  - phase: 01-02
    provides: "Graph Protocol, strictly proper loss, BaseRate, WeightBook, Escrow, admit and tau_for"
provides:
  - "router/routers.py: Router dataclass (issue, route, settle) with anti_capture() and naive() factories"
  - "router/warmstart.py: WARMUP_QUARTERS, routine_stream, run_warm_start, is_outcome_quarter"
  - "13 new tests pinning ROUT-01 (Protocol exercised through the Router), ROUT-06 and ROUT-07"
affects: [01-05, 01-06, router, toy]

actuals:
  tokens: 3232
  tasks: 3
  commits: 3
plan_head_before: 875e5a2867c4a60c8175c05e1f233290bf13101a7bd5c72fb0c4dd6c4d5280b5
plan_head_after: 6fc788355f67af432c1cbc2eefa3918bc6040efd8b59e7b3550b8287bb3b4a40
commits: 3

tech-stack:
  added: []
  patterns:
    - "One Router class, two configurations: arms differ only in r, scoped and fixed_horizon"
    - "Settlement groups matured predictions by (graph, key), updates each weight once, and reads the base-rate forecast before any observe()"
    - "Warm-start stream is a pure function of (seed, bills_per_quarter) drawn from SeedSequence([seed, 0]); it takes no router"

key-files:
  created:
    - router/routers.py
    - router/warmstart.py
    - router/tests/test_routers.py
    - router/tests/test_naive.py
    - router/tests/test_warmstart.py
  modified: []

key-decisions:
  - "Base rate is observed once per distinct (bill_id, citizen_id, domain) outcome per settlement call, after all groups are scored, so two graphs predicting the same outcome do not double-count it"
  - "naive() is exactly Router(r=1.0, scoped=False, fixed_horizon=1); no Arm 4d-specific branch exists in the Router"
  - "routine_stream accepts `citizens` for the planned call signature but does not use it; bills are population-wide"
  - "Bill ids are 1-based, W{q}-{k:02d}"

requirements-completed: [ROUT-01, ROUT-06, ROUT-07]

coverage:
  - id: D1
    description: "A Router built by anti_capture() takes predictions from Graph Protocol objects, escrows them at their declared horizon, settles with the 4:1 rule, updates per-(graph, domain) weights once per quarter and routes by union admission"
    requirement: ROUT-01
    verification:
      - kind: unit
        ref: "router/tests/test_routers.py::test_two_quarters_weights_move_and_routing_follows"
        status: pass
    human_judgment: false
  - id: D2
    description: "naive() keeps one pooled weight per graph, scores with r = 1, settles every prediction at t+1, and uses the same union rule and tau as anti_capture()"
    requirement: ROUT-07
    verification:
      - kind: unit
        ref: "router/tests/test_naive.py"
        status: pass
    human_judgment: false
  - id: D3
    description: "Naive pooling is at the loss level and differs from the mean of per-domain skills on a constructed example"
    requirement: ROUT-07
    verification:
      - kind: unit
        ref: "router/tests/test_naive.py::test_pooling_is_at_loss_level_not_mean_of_skills"
        status: pass
    human_judgment: false
  - id: D4
    description: "routine_stream is byte-identical for the same seed, differs for another seed, is independent of other RNG streams, and is sorted by bill_id with valid domain subsets"
    requirement: ROUT-06
    verification:
      - kind: unit
        ref: "router/tests/test_warmstart.py"
        status: pass
    human_judgment: false
  - id: D5
    description: "A zero-bill warm start leaves every weight at w0; each arm applies its own rule to the same stream; quarters 1-4 are warm-up"
    requirement: ROUT-06
    verification:
      - kind: unit
        ref: "router/tests/test_warmstart.py"
        status: pass
    human_judgment: false

duration: 2min
completed: 2026-12-09
status: complete
---

# Phase 1 Plan 04: Routers and warm start Summary

**One Router class configured as anti-capture (r=4, domain-scoped, declared horizon) or naive (r=1, pooled, t+1), plus an arm-independent 4-quarter warm-start stream drawn from SeedSequence([seed, 0]); 174 router tests pass.**

## Performance

- **Duration:** about 2 min (07:05:47Z to 07:07:36Z; Task 3 verification and this write-up ran after the last timestamp)
- **Tasks:** 3 of 3
- **Files created:** 5 (2 modules, 3 test files)

## Accomplishments

- **Tracer (Task 1).** Two stub graphs implementing the Graph Protocol (one accurate, one always 0.9) run through `anti_capture(w0=0.17)` over two quarters. At Q1 the always-0.9 graph admits all four citizens (0.9 x 0.17 = 0.153, just above tau 0.15). After horizon-1 settlement at Q2 its weight is 0.1445 (one update from skill 0, which would be 0.1228 if applied twice), the accurate graph's weight rises, and the Q2 bill admits only the harmed citizen. The base rate holds four observations, not eight, so a shared outcome is counted once. The tracer gate re-ran `<verify>` and passed before expansion.
- **ROUT-07 (Task 2).** The naive router only ever has the key "pooled". A horizon-8 prediction issued at Q5 settles at Q6 under `naive()` and at Q13 under `anti_capture()`, with nothing settled early in either. Naive weights match a closed-form Brier/2 computation. Both routers admit the same citizens from the same weights, including at the lowered tau for a high-novelty bill. On the constructed example (fiscal accurate, ecological uninformative, one quarter) the loss-level pooled skill and the mean of the two per-domain skills differ by more than 0.05, and the router's weight equals the pooled one.
- **ROUT-06 (Task 3).** `routine_stream(3, ...)` pickles to identical bytes twice and differs from seed 4. Drawing `[3, 1]` and `[3, 2]` streams around it changes nothing. Bills are sorted, ids follow `W{q}-{k:02d}`, domains are non-empty subsets of DOMAINS. With zero bills per quarter, both arms keep an empty weight book (every weight reads w0 = 0.5). On one shared stream, anti-capture and naive weights differ, and a scoped router with r = 1 differs in value (not just key) from the r = 4 router.
- **Mutation check.** Done by hand, each file restored afterwards: naive with `scoped=True` (3 test failures), `fixed_horizon=None` (1), `r=4.0` (2), settlement applying each update twice (3), and the warm-start seed replaced by a constant (1).

## Task Commits

1. **Task 1: Router tracer** - `cdbe74b` (feat)
2. **Task 2: naive router pinned (ROUT-07)** - `ad55cf1` (test)
3. **Task 3: warm start (ROUT-06)** - `6fc7883` (feat)

## Deviations from Plan

None - plan executed exactly as written. Points to be aware of:

- **No RED phase for Tasks 2 and 3.** Both are `tdd="true"`, but Task 1 already contained the factory configuration, so the Task 2 tests passed on first run and no router code changed. Task 3's modules and tests were written together and also passed first run. I checked the tests have teeth by the mutations above rather than by a failing first run.
- **`citizens` is unused in `routine_stream`.** It is in the planned signature, so I kept it and said so in the docstring. Downstream callers can pass it; it does not affect the draw.
- **Test-only access to `weights._w`.** `test_same_union_rule_and_tau` sets weights directly through the private dict to hold them equal across the two routers, instead of driving settlements to reach equal weights.

## Issues Encountered

- `gsd_run` was not on PATH; state updates used `node ~/.claude/gsd-core/bin/gsd-tools.cjs`.

## Known Stubs

None.

## Threat Flags

None. Pure in-process logic with no new file, network or auth surface. T-01-09 is guarded by the byte-identity test; T-01-SC holds (no packages added; numpy was already locked).

## Next Phase Readiness

Ready for plan 01-05 and 01-06. Notes:

- Flagged assumption carried from the plan (ROUT-07): naive pooling is loss-level with the same union rule, and tau still drops to 0.10 for flagged bills in both arms. The toy sets no bill as high-novelty, so this does not affect the D-13 test. It remains unconfirmed by the user.
- `settle(q, ...)` pops everything maturing at q, so a caller that skips a quarter's `settle` call loses those predictions. The 01-06 harness must call `settle` for every quarter, warm-up included.
- Warm-start predictions with horizon 1 issued in Q4 mature at Q5, and horizons 4, 8 and 16 mature inside the outcome period. Under anti-capture these updates therefore land after warm-up; under naive everything lands by Q5. The weights at the start of Q5 are what each arm has settled so far, not a final warm-start state.
- Streams 1 (scenario) and 2 (graph noise) in `SeedSequence([seed, stream])` are still free for 01-06.

## Self-Check: PASSED

- All five created files exist; commits `cdbe74b`, `ad55cf1` and `6fc7883` are ancestors of HEAD.
- `uv run pytest router -q` gives 174 passed. All task acceptance greps pass (`class Router`, `def anti_capture(`, `def naive(`, `def settle(`; `WARMUP_QUARTERS = 4`, `SeedSequence([seed, 0])`, the three warmstart functions).
