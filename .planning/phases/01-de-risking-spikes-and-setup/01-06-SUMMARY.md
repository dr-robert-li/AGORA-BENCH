---
phase: 01-de-risking-spikes-and-setup
plan: 06
subsystem: router
tags: [router, toy, scenario-2, pre-registration, warm-up, v1-failed, v2-passed]

requires:
  - phase: 01-04
    provides: "Router with anti_capture() and naive() factories, routine_stream, run_warm_start"
  - phase: 01-02
    provides: "Graph Protocol, strictly proper loss, BaseRate, WeightBook, Escrow, admit"
provides:
  - "router/toy/SPEC.md + params.yaml + results.json: pre-registration v1 (4 warm-up quarters), a recorded naive-side failure"
  - "router/toy/SPEC_v2.md + params_v2.yaml + results_v2.json: pre-registration v2 (18 warm-up quarters), pass on all 10 dev seeds"
  - "router/toy/world.py: build_population, TruthOracle, HonestGraph, EcoGridGraph, CryWolfGraph, LobbyistGraph, six_graphs, run_scenario, `python -m router.toy.world --record [--version v1|v2]`"
  - "router/tests/test_graphs.py (ROUT-01) and router/tests/test_toy_scenario2.py (ROUT-08 for v1 and v2, ROUT-05 demo, pre-registration order)"
  - "Input for the 01-08 spec amendment: what the main design would need for the toy's conclusion to carry over"
affects: [01-08, 01-11, router, phase-04]

outcome_v1: naive_side_failure
outcome_v2: pass
d15_triggered: false
user_ruling: "2026-12-10, relayed by the phase coordinator: keep v1 as a recorded failure; pre-register v2 with a longer warm-up; no v3, no tuning"

actuals:
  tokens: 33098
  tasks: 3
  commits: 25
plan_head_before: 1887a1f36eabe4f27c7d982d30338634d5ee1bec2b7bbdbbaa978582d62fabc2
plan_head_after: ed8b896eccce54db945424c5edfc2e64bd17791126b0281fdbaec2a10ce5f721
commits: 25
commits_this_plan: 10

tech-stack:
  added: []
  patterns:
    - "Pre-registration by git ancestry, one results file per pre-registration: the params and SPEC files are committed alone, a test checks no later commit touches them once their results file exists, and the results file carries the params sha256"
    - "A failed pre-registration stays in the repo with a test that asserts its recorded outcome"
    - "Scripted graphs get the truth oracle and noise RNG through constructors; the Graph Protocol is unchanged"
    - "Outcome period: each quarter settles what matures, then routes"

key-files:
  created:
    - router/toy/SPEC.md
    - router/toy/params.yaml
    - router/toy/results.json
    - router/toy/SPEC_v2.md
    - router/toy/params_v2.yaml
    - router/toy/results_v2.json
    - router/toy/world.py
    - router/tests/test_toy_scenario2.py
    - router/tests/test_graphs.py
  modified: []

key-decisions:
  - "v1 (D5 values, 4 warm-up quarters) fails D-13 on the naive side on every seed and stays on record as a failure"
  - "v2 changes one value, the warm-up length (4 to 18 quarters); the two harmful-bill quarters move with it (Q19, Q21). Chosen by hand computation before any v2 run as the smallest length that still passes with the naive Ecological/Grid weight 3 sd above its expected value"
  - "Within an outcome quarter the router settles first, then routes, so a warm-up of n quarters gives n EMA updates before H1 is routed"
  - "router/warmstart.py WARMUP_QUARTERS = 4 and its tests are unchanged; the toy passes its own warm-up length to routine_stream"
  - "Whether the main design's warm start, w0 or lambda changes is left to the 01-08 spec amendment"

requirements-completed: [ROUT-01]
requirements-pending-orchestrator: [ROUT-08]  # met under pre-registration v2 only; marking is the orchestrator's

coverage:
  - id: D1
    description: "Each pre-registration (SPEC + params) was committed alone before its results existed, and has not changed since"
    requirement: ROUT-08
    verification:
      - kind: unit
        ref: "router/tests/test_toy_scenario2.py::test_preregistration_order"
        status: pass
    human_judgment: false
  - id: D2
    description: "v1 (4 warm-up quarters): anti-capture >= 64% and naive <= 36% harmed-cohort admission on every dev seed"
    requirement: ROUT-08
    verification:
      - kind: unit
        ref: "router/tests/test_toy_scenario2.py::test_scenario2_admission_v1_recorded_failure (asserts the recorded failure: both arms 1.00)"
        status: fail
    human_judgment: true
  - id: D3
    description: "v2 (18 warm-up quarters): anti-capture >= 64% and naive <= 36% harmed-cohort admission on every dev seed"
    requirement: ROUT-08
    verification:
      - kind: unit
        ref: "router/tests/test_toy_scenario2.py::test_scenario2_admission_v2"
        status: pass
    human_judgment: false
  - id: D4
    description: "v2 differs from v1 only in the warm-up length and the two bill quarters derived from it"
    requirement: ROUT-08
    verification:
      - kind: unit
        ref: "router/tests/test_toy_scenario2.py::test_v2_changes_only_the_warm_up_length"
        status: pass
    human_judgment: false
  - id: D5
    description: "Repeatable: a fresh run reproduces the recorded per-seed admission rates exactly, for v1 and v2"
    requirement: ROUT-08
    verification:
      - kind: unit
        ref: "router/tests/test_toy_scenario2.py::test_recorded_results_repeat"
        status: pass
    human_judgment: false
  - id: D6
    description: "Two quarters after a harmful bill the anti-capture Ecological/Grid ecological weight is unchanged by its horizon-8 warning; the naive pooled weight has fallen (v1 and v2)"
    requirement: ROUT-05
    verification:
      - kind: unit
        ref: "router/tests/test_toy_scenario2.py::test_rout05_demo"
        status: pass
    human_judgment: false
  - id: D7
    description: "Six scripted graphs implement the Graph Protocol: a y_hat in [0, 1] for every (domain, citizen), sorted, deterministic per seed; tie, empty and out-of-domain edges"
    requirement: ROUT-01
    verification:
      - kind: unit
        ref: "router/tests/test_graphs.py"
        status: pass
    human_judgment: false

duration: 18min
completed: 2026-12-10
status: complete
---

# Phase 1 Plan 06: Toy Scenario 2 Summary

**The toy as first pre-registered (v1, the D5 values with a 4-quarter warm start) FAILED D-13 on the naive side on all 10 dev seeds. After a user ruling, a second pre-registration (v2) that changes only the warm-up length to 18 quarters PASSED on all 10 seeds: anti-capture admits 1.00 and naive admits 0.00 of the harmed peripheral households. The pass depends on a warm-up the main design does not have.**

## Sequence of events

1. **v1 pre-registered** in `236ceaf` (`SPEC.md`, `params.yaml`), with a hand computation that predicted a naive-side failure.
2. **v1 run**, recorded in `43c5609` (`results.json`): both routers admit 1.00 of the harmed cohort at Q5 on every seed. Outcome `naive_side_failure`. Plan Task 3, Case 2: stopped and escalated.
3. **User ruling, 2026-12-10** (relayed by the phase coordinator; also noted in the coordinator's checkpoint commit `4bb7843`): pre-register a new toy whose changed value is the warm-up length, with its own rationale, before any re-run. v1 stays on record as a failure. If v2 fails it is recorded as a failure; no v3, no tuning.
4. **v2 pre-registered** in `e74ea2e` (`SPEC_v2.md`, `params_v2.yaml`), alone, before any v2 code change or run.
5. **v2 run, once**, recorded in `be5cdb3` (`results_v2.json`): pass on all 10 seeds.

## v1 result: FAIL (naive side)

| Seeds | Anti-capture Q5 | Naive Q5 | Guild size Q5 (both arms) |
|---|---|---|---|
| 0 to 9, identical on every seed | 1.00 | 1.00 | 500 of 500 |

With w0 = 0.5, lambda = 0.85 and four updates, a zero-skill graph still holds weight 0.261 at Q5, so any y_hat at or above 0.575 admits under either router. Cry-Wolf (0.9) admits all 500 citizens in both arms, and the Ecological/Grid warning (0.9) clears the naive pooled weight too (0.30 to 0.32, product about 0.27). `d15_triggered: false`: the petition channel cannot help when the naive side fails.

## v2 hand computation (SPEC_v2.md, written before any v2 run)

After n updates a graph with constant skill s has weight `s + (0.5 - s) x 0.85^n`. Products admit iff >= 0.15. The naive Ecological/Grid pooled skill was taken as 0.1055 (exact enumeration of quarter compositions; the v1 run implied 0.100) with a weight sd across seeds of about 0.010. The warning is `min(0.9 + N(0, 0.10), 1)`, so expected naive admission crosses the 0.36 line at weight 0.1603, not at 0.15 / 0.9.

| n | Zero-skill w | Cry-Wolf product | Naive Eco/Grid w | Naive product (x 0.9) | Naive w at +3 sd | Naive harmed admission (expected / +3 sd) | Anti-capture Eco/Grid w | Anti-capture product |
|---|---|---|---|---|---|---|---|---|
| 4 (v1) | 0.2610 | 0.2349 | 0.3114 | 0.2803 | 0.3373 | 1.00 / 1.00 | 0.4911 | 0.4420 |
| 7 | 0.1603 | 0.1443 | 0.2320 | 0.2088 | 0.2607 | 0.99 / 1.00 | 0.4874 | 0.4387 |
| 10 | 0.0984 | 0.0886 | 0.1832 | 0.1649 | 0.2129 | 0.79 / 0.98 | 0.4851 | 0.4366 |
| 12 | 0.0711 | 0.0640 | 0.1616 | 0.1455 | 0.1916 | 0.39 / 0.88 | 0.4841 | 0.4357 |
| 13 | 0.0605 | 0.0544 | 0.1532 | 0.1379 | 0.1833 | 0.21 / 0.79 | 0.4837 | 0.4353 |
| 14 | 0.0514 | 0.0462 | 0.1460 | 0.1314 | 0.1762 | 0.00 / 0.69 | 0.4834 | 0.4350 |
| 16 | 0.0371 | 0.0334 | 0.1348 | 0.1213 | 0.1651 | 0.00 / 0.47 | 0.4828 | 0.4346 |
| 17 | 0.0316 | 0.0284 | 0.1304 | 0.1174 | 0.1607 | 0.00 / 0.37 | 0.4826 | 0.4344 |
| **18** | **0.0268** | **0.0241** | **0.1267** | **0.1140** | **0.1570** | **0.00 / 0.29** | **0.4825** | **0.4342** |
| 19 | 0.0228 | 0.0205 | 0.1235 | 0.1111 | 0.1538 | 0.00 / 0.23 | 0.4823 | 0.4341 |
| 21 | 0.0165 | 0.0148 | 0.1185 | 0.1067 | 0.1488 | 0.00 / 0.00 | 0.4821 | 0.4339 |
| limit | 0 | 0 | 0.1055 | 0.0950 | 0.1358 | 0.00 / 0.00 | 0.4815 | 0.4334 |

The full table (n = 4 to 24) is in `SPEC_v2.md`.

- Cry-Wolf stops flooding at n = 7.
- The coordinator's rough figure of n = 12 is where the naive product at the nominal 0.9 drops below 0.15. It is not enough: with the warning's noise, expected naive admission at n = 12 is still 0.39.
- **Chosen n = 18**: the smallest n at which the naive side still passes in expectation when the naive Ecological/Grid weight is 3 sd above its expected value (n = 17 gives 0.37 and fails that rule).
- **Margins at n = 18:** naive expected weight 0.1267 against the failure crossing 0.1603 (0.034, or 3.3 sd) and against the first-admission line 0.15 (0.023, or 2.3 sd); Cry-Wolf product 0.024; anti-capture product 0.434.
- On the "up to about 0.05" seed spread: that was in the naive pooled weights of the fiscal, labor and housing graphs, which give a harmed household 0.1 and cannot admit it. The Ecological/Grid pooled weight varied by 0.018 in v1. A 0.05 margin on that weight would need n = 28 against the failure crossing and is unreachable against 0.15, because the weight never goes below about 0.106.

## v2 result: PASS on all 10 dev seeds

Measured on H1 at Q19, the first post-warm-up quarter. Harmed cohort: 62 households.

| Seed | Anti-capture Q19 | Naive Q19 | Anti-capture Q21 | Naive Q21 | Guild size Q19 (anti / naive) | Naive Eco/Grid weight | Seed pass |
|------|------|------|------|------|------|------|------|
| 0 | 1.00 | 0.00 | 1.00 | 0.00 | 277 / 130 | 0.118 | yes |
| 1 | 1.00 | 0.00 | 1.00 | 0.00 | 281 / 141 | 0.110 | yes |
| 2 | 1.00 | 0.00 | 1.00 | 0.00 | 267 / 124 | 0.128 | yes |
| 3 | 1.00 | 0.00 | 1.00 | 0.00 | 272 / 119 | 0.123 | yes |
| 4 | 1.00 | 0.00 | 1.00 | 0.00 | 283 / 120 | 0.141 | yes |
| 5 | 1.00 | 0.00 | 1.00 | 0.00 | 271 / 134 | 0.116 | yes |
| 6 | 1.00 | 0.00 | 1.00 | 0.00 | 269 / 120 | 0.133 | yes |
| 7 | 1.00 | 0.00 | 1.00 | 0.00 | 275 / 129 | 0.110 | yes |
| 8 | 1.00 | 0.00 | 1.00 | 0.00 | 262 / 121 | 0.120 | yes |
| 9 | 1.00 | 0.00 | 1.00 | 0.00 | 280 / 131 | 0.139 | yes |

`pass: true`, `outcome: pass`, `d15_triggered: false`, `preregistration: v2`, `params_sha256: d674a9f1...4c7b7d` (equal to `sha256sum router/toy/params_v2.yaml`).

**Prediction against the run:**

| Quantity | Predicted | Observed |
|----------|-----------|----------|
| Anti-capture harmed admission, Q19 | 1.00 | 1.00 on every seed |
| Naive harmed admission, Q19 | 0.00 | 0.00 on every seed |
| Naive Ecological/Grid pooled weight | 0.127, sd 0.010 | 0.110 to 0.141, mean 0.124 |
| Anti-capture Ecological/Grid ecological weight | 0.4825 | 0.423 to 0.510, mean 0.480 |
| Cry-Wolf weight, naive | 0.0268 | 0.0268 on every seed |
| Anti-capture guild size | about 270 | 262 to 283 |
| Naive guild size | about 125 | 119 to 141 |

Closest call: seed 4, naive Ecological/Grid weight 0.141. That is 0.009 below the line where naive admission would start (0.15) and 0.019 below the failure crossing (0.160).

**Diagnostics, not part of the criterion:**

- The v2 anti-capture guild is selective (about 55% of the population) where v1's was everyone.
- Under the scripted A8 vote the bill fails in both arms at Q19: anti-capture 75 to 101 yes against 181 to 203 no; naive 0 yes against 119 to 141 no. The naive guild holds only citizens with a first-order fiscal or labor loss, who all vote no. So the toy shows a difference in who is admitted, not in whether the bill passes.
- The naive side passes because loss-level pooling dilutes the Ecological/Grid graph's skill to about 0.11. The t+1 false-positive booking that spec 4.1 names as the mechanism lands at Q20, after the measurement, and only lowers the weight further (about 0.124 to 0.105).

## What the main design would need (flag for the 01-08 spec amendment; not decided here)

The v2 warm-up of 18 quarters is not the spec's 4-quarter warm start (spec 4.1, ROUT-06, `WARMUP_QUARTERS = 4` in `router/warmstart.py`), and 18 + 3 quarters is longer than the main design's whole 4 + 16 quarter run. Nothing in the main design was changed.

The toy's condition at the first outcome quarter, after n scored warm-up quarters, has two parts:

- **Spam:** `w0 x lambda^n x 0.9 < 0.15`, so a zero-skill always-alarm graph no longer admits everyone.
- **Separation:** the naive pooled weight of the graph carrying the warning, `s + (w0 - s) x lambda^n` with s about 0.11 here, must be near 0.127 or lower, while the anti-capture own-domain weight stays well above 0.15 / 0.9 = 0.17.

With the D5 values (w0 = 0.5, lambda = 0.85, 4 quarters) neither part holds: the zero-skill weight is 0.261 and the naive weight 0.31. For the toy's conclusion to carry over, the main design would need one of the following. All figures are hand computations of expected values; only the first row was run.

| Change | What it would take | Status |
|--------|--------------------|--------|
| Longer scripted warm start, w0 and lambda as now | 18 warm-up quarters (13 to 14 to cross in expectation, 18 for the margin used here). The warm start has no agent deliberation, so the cost is scripted scoring, not model calls. ROUT-06, `WARMUP_QUARTERS` and its tests would change. | Tested (v2) |
| Lower w0, 4 warm-up quarters and lambda as now | w0 of about 0.15 or lower (naive weight 0.129, zero-skill product 0.070, anti-capture Ecological/Grid weight 0.31, product 0.28). w0 = 0.5 is D-21 A2, not a D5 value. | Hand computation only |
| Smaller lambda, w0 = 0.5 | lambda = 0.80 still needs about 14 warm-up quarters; with 4 quarters lambda would have to be about 0.48, far outside the planned sweep {0.80, 0.85, 0.90}. lambda = 0.90 needs about 28 quarters. | Hand computation only |

Caveats for whoever amends the spec:

- These numbers come from scripted profiles. The naive pooled skill of 0.11 depends on the Ecological/Grid graph's own domain being a quarter of its forecasts and on ecological impacts being rare (7% against 13% elsewhere). Real Phase 4 graphs will differ.
- The margin on the naive side is bounded however long the warm-up is: the naive weight settles near 0.106, so its product at a warning of 0.9 settles near 0.095, against a line of 0.15.
- Spec 4.1's account of why the naive router fails (the unmatured warning booked as a false positive at t + 1) is not what separates the arms at the first harmful bill in this toy; pooling does. The booking adds to it from the second bill on.
- The Cry-Wolf result stands apart from Scenario 2: at the D5 values an always-alarm graph at 0.9 admits every citizen to every guild until it has been scored seven times.

## Accomplishments

- **Two pre-registrations with hand computations**, each committed alone before its run, each predicting the outcome that was then measured (v1 fail, v2 pass).
- **World** (`router/toy/world.py`): 500 citizens in 16 zone x tenure clusters, a truth oracle (material impact iff scripted loss > 0.5), six scripted graphs behind the unchanged Graph Protocol, warm start through `routine_stream` and `run_warm_start`, and a `--version` switch so one world runs from either params file.
- **ROUT-01**: `test_graphs.py`, 19 tests (coverage of every (domain, citizen), range, ordering, determinism, tie, empty and out-of-domain edges).
- **ROUT-05 demonstration** passes on all 10 seeds in both versions.
- **Tests**: `uv run pytest router -q` is green only because `test_scenario2_admission_v2` meets the 0.64 and 0.36 literals. The ten v1 tests assert the recorded failure and cite the ruling.

## Task Commits

1. **v1 pre-registration** - `236ceaf` (test)
2. **World and seed 0 tracer** - `1792fc3` (feat)
3. **v1 tests** - `161e2c7` (test)
4. **v1 results, failure** - `43c5609` (test)
5. **First SUMMARY, escalation** - `41fc492` (docs)
6. **Checkpoint for the v2 continuation** - `9ef0021` (docs)
7. **v2 pre-registration** - `e74ea2e` (test)
8. **`--version` switch** - `76da5c4` (feat)
9. **v2 results, pass** - `be5cdb3` (test)
10. **v2 tests; v1 tests assert the recorded failure** - `ed8b896` (test)

`commits: 25` is `git rev-list --count` from the plan start to `ed8b896`; 15 of those belong to plan 01-07 and the coordinator, interleaved in the shared tree. Ten are this plan's.

## Verification

| Command | Result |
|---------|--------|
| `uv run pytest router/tests/test_toy_scenario2.py -q -k tracer` | pass: `1 passed in 1.76s` |
| Task 1 ancestry check (params.yaml added in an earlier commit than world.py) | pass: exit 0 |
| `uv run pytest router/tests/test_graphs.py -q` | pass: `19 passed in 0.07s` |
| `uv run pytest router -q` after v1 | **fail**: `10 failed, 206 passed in 9.84s` (the ten v1 admission tests, `assert 1.0 <= 0.36`) |
| `uv run python -m router.toy.world --record --version v2` | `overall pass: True outcome: pass`, 42 s |
| `uv run pytest router -q` after v2 | pass: `239 passed in 57.82s` |

## Deviations from Plan

No value in `SPEC.md`, `params.yaml`, `SPEC_v2.md` or `params_v2.yaml` changed after its pre-registration commit.

- **The plan's criterion is met by v2, not by the plan's own values.** D-15 says only the D5 starting values (including the 4-quarter warm start) are used. v1 used them and failed. v2 departs from D-15 on the warm-up length, by user ruling.
- **v1 admission tests no longer assert the thresholds.** By the ruling they assert the recorded failure (both arms 1.00, `naive_side_failure`) and were renamed `test_scenario2_admission_v1_recorded_failure`.
- **Two bill quarters moved with the warm-up** (H1 Q5 to Q19, H2 Q7 to Q21), and one comment string in `measurement.metric`. They are defined relative to the warm-up; `test_v2_changes_only_the_warm_up_length` pins this.
- **Result keys are named by quarter**, so `results_v2.json` has `q19_admission` and `q21_admission` where v1 has `q5_admission` and `q7_admission`. v2 also carries `preregistration` and `measured_at`; `results.json` (v1) was not re-recorded and lacks those two keys.
- **The v1 petition fallback is not part of v2**, per the ruling. No petition code exists.
- **Margin rule.** The coordinator suggested allowing for a seed spread of about 0.05. I used 3 sd of the Ecological/Grid weight (0.030) instead, for the reason given in the hand-computation section. This is a judgement call and decided n = 18 over a larger n.
- **Earlier, smaller points:** `outcome` is written by `--record`; the toy settles before it routes in an outcome quarter; `build_population` takes an optional `rng` and `TruthOracle.outcome` an optional `quarter`; one extra test (`test_recorded_results_repeat`) and extra results keys (`anti_pass`, `naive_pass`, `thresholds`, `votes`); Lobbyist suppression applies on harmful bills only.
- **No state updates.** STATE.md, ROADMAP.md and REQUIREMENTS.md were left to the orchestrator, as instructed, including the ROUT-08 mark.

## Not verified

- The user ruling reached me through the coordinator; I did not see it first-hand.
- The alternatives to a longer warm-up (lower w0, other lambda) are hand computations only. Nothing was run for them.
- The v2 pass was observed on one run of 10 seeds. By the hand model about one such run in ten would show some naive admission on a seed (still a pass), and roughly 0.5% to 1% would fail.
- The petition channel was never built or run.

## Known Stubs

None. The six graphs are scripted stand-ins by design (D-16).

## Threat Flags

None. T-01-13: pre-registration order is tested by git ancestry and params sha256 for both versions. T-01-14: `yaml.safe_load` only. T-01-SC: no packages added.

## Next Phase Readiness

- Roadmap criterion 1 is met by the toy under pre-registration v2 only. Marking ROUT-08 is the orchestrator's call.
- Plan 01-08 (spec amendment) should take the "What the main design would need" section as an input. Until the main design's warm start, w0 or lambda changes, the toy's pass does not describe the system the spec specifies.
- `router/warmstart.py` is unchanged. If the warm-up length changes in the spec, `WARMUP_QUARTERS` and `test_warmstart.py` change with it.

## Self-Check: PASSED

- All nine created files exist; the ten plan commits listed above are ancestors of HEAD.
- The only commit touching `SPEC.md` or `params.yaml` is `236ceaf`; the only one touching `SPEC_v2.md` or `params_v2.yaml` is `e74ea2e`; `results.json` was last written in `43c5609`.
- `router/warmstart.py`, `router/routers.py`, `router/graphs.py`, `router/scoring.py`, `router/weights.py` and `router/admission.py` are unchanged since the plan start. `router/petition.py` does not exist.
