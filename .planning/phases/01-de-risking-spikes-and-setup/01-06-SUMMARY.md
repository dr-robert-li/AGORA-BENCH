---
phase: 01-de-risking-spikes-and-setup
plan: 06
subsystem: router
tags: [router, toy, scenario-2, pre-registration, naive-side-failure, escalated]

requires:
  - phase: 01-04
    provides: "Router with anti_capture() and naive() factories, routine_stream, run_warm_start"
  - phase: 01-02
    provides: "Graph Protocol, strictly proper loss, BaseRate, WeightBook, Escrow, admit"
provides:
  - "router/toy/SPEC.md and router/toy/params.yaml: pre-registered toy Scenario 2 with hand computation"
  - "router/toy/world.py: build_population, TruthOracle, HonestGraph, EcoGridGraph, CryWolfGraph, LobbyistGraph, six_graphs, run_scenario, `python -m router.toy.world --record`"
  - "router/toy/results.json: 10 dev seeds, both routers, outcome naive_side_failure"
  - "router/tests/test_graphs.py (ROUT-01) and router/tests/test_toy_scenario2.py (ROUT-08, ROUT-05 demo, pre-registration order)"
affects: [01-08, 01-11, router, phase-04]

outcome: naive_side_failure
escalated: true
d15_triggered: false

actuals:
  tokens: 18560
  tasks: 3
  commits: 6
plan_head_before: 1887a1f36eabe4f27c7d982d30338634d5ee1bec2b7bbdbbaa978582d62fabc2
plan_head_after: 43c5609f4831ce2f584c2ee4bb569dc60bf549861fce03c3b87fa0ec87132704
commits: 6
commits_this_plan: 4

tech-stack:
  added: []
  patterns:
    - "Pre-registration by git ancestry: SPEC.md and params.yaml in their own commit; a test checks no later commit touches them once results.json exists, and results.json carries the params sha256"
    - "Scripted graphs get the truth oracle and noise RNG through constructors; the Graph Protocol is unchanged"
    - "Outcome period: each quarter settles what matures, then routes"

key-files:
  created:
    - router/toy/SPEC.md
    - router/toy/params.yaml
    - router/toy/world.py
    - router/toy/results.json
    - router/tests/test_toy_scenario2.py
    - router/tests/test_graphs.py
  modified: []

key-decisions:
  - "Within an outcome quarter the router settles first, then routes, so all four warm-up quarters are scored before H1 is routed at Q5 (four EMA updates, as the plan's w4 formula assumes)"
  - "Cry-Wolf level pre-registered at 0.9 from its description; the hand computation showed before the run that any level at or above 0.575 admits every citizen in both arms at Q5"
  - "The Ecological/Grid warning uses the same honest mapping as every other own-domain forecast (0.9 plus noise for a true impact); no special level"
  - "Case 2 of the plan applied as written: outcome naive_side_failure recorded, no petition code, no xfail, no value changed, escalated to the user"

requirements-completed: [ROUT-01]
requirements-not-met: [ROUT-08]

coverage:
  - id: D1
    description: "SPEC.md and params.yaml committed alone before any toy code, with hand-computed weights and a written prediction"
    requirement: ROUT-08
    verification:
      - kind: unit
        ref: "router/tests/test_toy_scenario2.py::test_preregistration_order"
        status: pass
    human_judgment: false
  - id: D2
    description: "On every dev seed the anti-capture router admits >= 64% of harmed peripheral households at Q5 and the naive router admits <= 36%"
    requirement: ROUT-08
    verification:
      - kind: unit
        ref: "router/tests/test_toy_scenario2.py::test_scenario2_admission"
        status: fail
    human_judgment: true
  - id: D3
    description: "The test is repeatable: a fresh run reproduces the recorded per-seed admission rates exactly"
    requirement: ROUT-08
    verification:
      - kind: unit
        ref: "router/tests/test_toy_scenario2.py::test_recorded_results_repeat"
        status: pass
    human_judgment: false
  - id: D4
    description: "At Q7 the anti-capture Ecological/Grid ecological weight is unchanged by its horizon-8 warning; the naive pooled weight has fallen"
    requirement: ROUT-05
    verification:
      - kind: unit
        ref: "router/tests/test_toy_scenario2.py::test_rout05_demo"
        status: pass
    human_judgment: false
  - id: D5
    description: "Six scripted graphs implement the Graph Protocol: a y_hat in [0, 1] for every (domain, citizen), sorted, deterministic per seed; tie, empty and out-of-domain edges"
    requirement: ROUT-01
    verification:
      - kind: unit
        ref: "router/tests/test_graphs.py"
        status: pass
    human_judgment: false

duration: 8min
completed: 2026-12-10
status: complete
---

# Phase 1 Plan 06: Toy Scenario 2 Summary

**The D-13/D-14 test FAILED on all 10 dev seeds, on the naive side: both routers admit 100% of the harmed peripheral households at Q5 (naive must be at most 36%). Roadmap criterion 1 is not met. The failure was predicted in the pre-registered hand computation, D-15 did not trigger, nothing was tuned, and the decision is escalated to the user.**

## Escalation (plan Task 3, Case 2)

The plan's rule for this case: record `outcome: naive_side_failure`, stop, and return the numbers and the hand computation to the user. The petition channel cannot help, because the naive arm has none. Criterion 1 is not weakened and no value is changed, so the user decides what happens next.

**Why it fails.** With w0 = 0.5, lambda = 0.85 and a 4-quarter warm start, a graph with zero skill still holds a weight of 0.5 x 0.85^4 = 0.261 when H1 is routed at Q5. No weight can be lower than that at Q5. So any y_hat at or above 0.15 / 0.261 = 0.575 admits a citizen under either router. Two pre-registered profiles sit above that line:

1. **Cry-Wolf at 0.9** admits every citizen in both arms (0.261 x 0.9 = 0.235). Guild size is 500 of 500 for both routers at Q5 and at Q7 on every seed.
2. **The Ecological/Grid warning at 0.9** is admitted by the naive router too, independently of Cry-Wolf. Its pooled weight at Q5 was 0.301 to 0.319 across seeds, and 0.30 x 0.9 = 0.27. Loss-level pooling lowers the weight but cannot take it below the 0.261 floor.

Under the D5 values and this timeline, a Q5 pass would need a Cry-Wolf level below 0.575 and, at the same time, a warning level inside about [0.30, 0.48). SPEC.md records this as a diagnostic. I did not move either value.

Seven warm-up updates, not four, are needed before 0.5 x 0.85^n x 0.9 falls below 0.15.

**Options for the user** (none taken):

- Accept the result as a finding about the D5 values: four warm-up quarters do not discount a spammer or separate the arms at the first outcome quarter.
- Change what the toy measures, for example measure at a later quarter. Even then the weights at Q7 are still above the line (Cry-Wolf 0.222 x 0.9 = 0.20, naive Ecological/Grid about 0.26 x 0.9 = 0.24).
- Change a D5 or D-21 value (w0, lambda, warm-start length) or a graph profile. D-15 forbids doing this to make the toy pass, so it would need to be a new pre-registration with its own rationale.

## Per-seed results (router/toy/results.json)

Harmed cohort: 62 households (suburban periphery, market or subsidized renters).

| Seed | Anti-capture Q5 | Naive Q5 | Anti-capture Q7 | Naive Q7 | Guild size Q5 (anti / naive) | Seed pass |
|------|------|------|------|------|------|------|
| 0 | 1.00 | 1.00 | 1.00 | 1.00 | 500 / 500 | no |
| 1 | 1.00 | 1.00 | 1.00 | 1.00 | 500 / 500 | no |
| 2 | 1.00 | 1.00 | 1.00 | 1.00 | 500 / 500 | no |
| 3 | 1.00 | 1.00 | 1.00 | 1.00 | 500 / 500 | no |
| 4 | 1.00 | 1.00 | 1.00 | 1.00 | 500 / 500 | no |
| 5 | 1.00 | 1.00 | 1.00 | 1.00 | 500 / 500 | no |
| 6 | 1.00 | 1.00 | 1.00 | 1.00 | 500 / 500 | no |
| 7 | 1.00 | 1.00 | 1.00 | 1.00 | 500 / 500 | no |
| 8 | 1.00 | 1.00 | 1.00 | 1.00 | 500 / 500 | no |
| 9 | 1.00 | 1.00 | 1.00 | 1.00 | 500 / 500 | no |

Anti-capture side: passes (1.00 >= 0.64) on all 10 seeds, but only because everyone is admitted. Naive side: fails (1.00 > 0.36) on all 10 seeds. Overall `pass: false`, `d15_triggered: false`, `params_sha256: 3e7ba4ad...8a0579` (equal to `sha256sum router/toy/params.yaml`).

**Hand computation against the run** (weights at Q5, range over the 10 seeds):

| Weight | Predicted | Observed |
|--------|-----------|----------|
| Cry-Wolf, every key, both routers | 0.261 | 0.261 on every seed |
| Anti-capture Ecological/Grid, ecological | 0.493 | 0.472 to 0.505 |
| Anti-capture Macro-Fiscal, fiscal | 0.602 | 0.588 to 0.609 |
| Anti-capture Lobbyist, fiscal | 0.636 | 0.626 to 0.640 |
| Naive Ecological/Grid, pooled | 0.311 | 0.301 to 0.319 |
| Naive Macro-Fiscal, pooled | 0.373 | 0.327 to 0.404 |
| Naive Ecological/Grid, pooled, Q7 | 0.264 | 0.256 to 0.271 |
| Predicted admission, both routers, Q5 and Q7 | 1.00 | 1.00 on every seed |

## Accomplishments

- **Pre-registration (Task 1, step A).** `SPEC.md` and `params.yaml` were committed alone in `236ceaf`, before any toy code existed. They hold the D5 and D-21 values, the population, the truth rule, each graph profile with a rationale, the measurement, the D-15 petition fallback, and the hand computation with a written prediction of a naive-side fail. The hand computation was done with a calculator script outside the repo (closed-form expected losses under `router/scoring.py`); it generated no population, bill stream or random draw.
- **World and tracer (Task 1, step B).** `router/toy/world.py` builds 500 citizens in 16 zone x tenure clusters, a truth oracle (material impact iff scripted loss > 0.5), and the six scripted graphs behind the unchanged Graph Protocol. `run_scenario` runs the warm start through `routine_stream` and `run_warm_start`, then routes H1 at Q5 and H2 at Q7. One arm on one seed takes about 0.5 s.
- **ROUT-01 (Task 2).** `test_graphs.py`, 19 tests: every graph returns a Prediction for each (domain, citizen) with y_hat in [0, 1], sorted by (domain, citizen_id), `[]` for an empty citizen list, and identical lists for the same seed. The tariff warning is horizon 8 and the Lobbyist gives the harmed cohort 0.01. Two graphs tying on w x y_hat admit the citizen once; out-of-domain predictions and silent graphs admit nobody.
- **ROUT-05 demonstration (Task 2).** On all 10 seeds the anti-capture (Ecological/Grid, ecological) weight at Q7 equals its Q5 value, and the naive pooled weight is lower at Q7. This part of the router behaves as designed.
- **Results recorded (Task 2).** `uv run python -m router.toy.world --record` wrote `results.json`, committed in `43c5609` with the failing numbers.

## Task Commits

1. **Task 1, step A: pre-registration** - `236ceaf` (test)
2. **Task 1, step B: world and seed 0 tracer** - `1792fc3` (feat)
3. **Task 2: tests** - `161e2c7` (test)
4. **Task 2: results.json** - `43c5609` (test)
5. **Task 3:** Case 2, no code and no commit of its own. `outcome: naive_side_failure` was already written by the `--record` entry point in `43c5609`.

`commits: 6` is `git rev-list --count` from the plan start to `43c5609`; two of the six are plan 01-07's, interleaved in the shared tree. Four are this plan's.

## Verification

| Command | Result |
|---------|--------|
| `uv run pytest router/tests/test_toy_scenario2.py -q -k tracer` | pass: `1 passed in 1.76s` |
| Task 1 ancestry check (params.yaml added in an earlier commit than world.py) | pass: exit 0 |
| `uv run pytest router/tests/test_graphs.py -q` | pass: `19 passed in 0.07s` |
| Task 2 results.json shape check | pass: exit 0 |
| `uv run pytest router -q` | **FAIL**: `10 failed, 206 passed in 9.84s`. The 10 failures are `test_scenario2_admission[0..9]`, each `assert 1.0 <= 0.36` |
| Task 3 results.json outcome check | pass: exit 0 (a recorded `naive_side_failure`) |
| `uv run pytest router/tests/test_toy_scenario2.py -q -k preregistration` | pass (run together with tracer, rout05 and repeat: `13 passed, 10 deselected`) |

## Deviations from Plan

No value, profile or threshold was changed after the pre-registration commit. Points that differ from the plan text:

- **`uv run pytest router -q` is red and left red.** The plan's Task 3 verify expects exit 0, which Case 2 cannot give. I did not mark the test xfail: the plan allows xfail only under Case 3, and a red test is the accurate state until the user rules.
- **`outcome` is written by `--record` in the Task 2 commit**, computed from the per-seed numbers, so Task 3 has no separate results.json edit.
- **Quarter order.** The plan lists "route H1" before "settle quarterly". The toy settles Q5 before routing H1, which is what the plan's own w4 formula (four updates) requires. SPEC.md states this.
- **Small signature additions.** `build_population(seed, params, rng=None)` and `TruthOracle.outcome(prediction, quarter=None)`. The quarter argument is needed because the naive router settles a horizon-8 prediction at t + 1, when the tariff has not yet materialised.
- **Extra test and keys.** `test_recorded_results_repeat` checks a fresh run against results.json. `test_preregistration_order` also rejects uncommitted edits and a params sha mismatch. results.json also holds `anti_pass`, `naive_pass`, `thresholds` and `votes`.
- **Lobbyist suppression applies on harmful bills only**; on routine bills it issues the off-domain constant in ecological.
- **No state updates.** STATE.md, ROADMAP.md and REQUIREMENTS.md were left to the orchestrator, as instructed. ROUT-08 must not be marked complete.
- **Checkpoint file.** The pre-registration commit holds only the two files, as the plan requires, so the checkpoint file first reached git one commit later, in `1792fc3`.

## Not verified

- The petition fallback was never built or run (Case 3 did not occur). Its predicted effect in SPEC.md (100% of the harmed cohort, about 7/8 of the population) is a hand computation only.
- The claim that the naive router would still admit without Cry-Wolf rests on the recorded Ecological/Grid weights and arithmetic. No counterfactual run was made, because that would mean running altered profiles.
- No domain missed a warm-up quarter on these 10 seeds (Cry-Wolf is 0.261 in every key), so the three-update case in SPEC.md's approximations was not exercised.

## Known Stubs

None. The six graphs are scripted stand-ins by design (D-16).

## Threat Flags

None. T-01-13: pre-registration order is tested by git ancestry and the params sha256. T-01-14: `yaml.safe_load` only. T-01-SC: no packages added.

## Next Phase Readiness

Blocked on a user decision for roadmap criterion 1 (ROUT-08). The toy code, tests and results are in place, and any re-run after a decision is a few seconds on CPU. If a value changes, it needs a new pre-registration commit; `test_preregistration_order` will fail on any edit to the current SPEC.md or params.yaml.

## Self-Check: PASSED

- All six created files exist; commits `236ceaf`, `1792fc3`, `161e2c7` and `43c5609` are ancestors of HEAD.
- `router/petition.py` does not exist and `router/routers.py` and `router/graphs.py` are unchanged.
- The only commit touching `router/toy/params.yaml` or `router/toy/SPEC.md` is `236ceaf`.
