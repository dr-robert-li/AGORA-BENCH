# Toy Scenario 2: pre-registration v2 (longer warm-up)

This file and `params_v2.yaml` were committed together, alone, before any v2 code change or
v2 run. `SPEC.md` and `params.yaml` (v1, commit `236ceaf`) are not edited and stay on record.

## Why a v2 exists

v1 failed on the naive side on all 10 dev seeds: both routers admitted 100% of the harmed
cohort at Q5 (`results.json`, outcome `naive_side_failure`). The v1 hand computation had
predicted this. The cause: four EMA updates cannot discount a zero-skill forecaster from
w0 = 0.5. Its weight is still 0.5 x 0.85^4 = 0.261 at Q5, so any y_hat at or above 0.575 admits
under either router, and both Cry-Wolf (0.9) and the Ecological/Grid warning (0.9) are above
that.

User ruling of 2026-12-10 (relayed by the phase coordinator): pre-register a new toy whose
changed value is the warm-up length, with its own rationale, committed before any re-run. If
v2 fails it is recorded as a failure. There is no v3 and no tuning.

## What changes, and what does not

| Value | v1 | v2 |
|-------|----|----|
| `warm_start.warmup_quarters` | 4 | **18** |
| H1 quarter (first post-warm-up quarter, D-21 A7) | 5 | 19 |
| H2 quarter (two quarters later, after the naive t+1 booking of H1) | 7 | 21 |

The two bill quarters are not independent choices; they are defined relative to the warm-up.

Everything else is as in `SPEC.md` and is identical in `params_v2.yaml`: w0 = 0.5,
lambda = 0.85, tau = 0.15, base-rate prior 0.10, alpha ratio 4, 6 routine bills per quarter,
the population, the truth rule (m = 0.5, tariff delay 5), all six graph profiles (Cry-Wolf
0.9, warning 0.9 plus noise, honest noise 0.10, off-domain 0.10, Lobbyist 0.05 and 0.01), the
RNG streams, the dev seeds 0-9, the routers and the scoring code. The thresholds are
unchanged: a seed passes iff anti-capture >= 0.64 **and** naive <= 0.36, measured on H1 at the
first post-warm-up quarter (now Q19), and every one of the 10 seeds must pass.

Timeline: Q1-Q18 warm start (6 routine bills per quarter from `routine_stream(seed)`); Q19
settle, route H1, measure; Q20 settle; Q21 settle, route H2 (diagnostic and ROUT-05 check).
Within a quarter the router settles first and then routes, as in v1, so every weight has had
n = 18 EMA updates when H1 is routed.

**No fallback in v2.** The v1 petition fallback is not used. A v2 failure on either side is
recorded in `results_v2.json` and reported as a failure.

## Hand computation

Done with a calculator before any v2 code change or run: closed-form expected losses under
`router/scoring.py`, and an exact enumeration of the possible domain compositions of one
warm-up quarter (6 bills, each with 1 to 4 domains). No population, bill stream or random
draw was generated. Two inputs come from the recorded v1 run, as cross-checks only.

**Quantities.** After n updates a graph with constant skill s has weight
`w_n = s + (0.5 - s) * 0.85^n`.

- *Zero-skill weight* (Cry-Wolf in every key, both routers): `0.5 * 0.85^n`.
- *Naive pooled Ecological/Grid weight.* Its pooled quarterly skill depends on how many of
  the quarter's bill-domains are ecological. Enumerating all compositions gives mean skill
  0.1055 and a quarter-to-quarter standard deviation of 0.0355. Check against v1 at n = 4:
  the model gives weight 0.311 with sd 0.0086; v1 measured mean 0.309, sd 0.0071, range
  0.301 to 0.319 over 10 seeds. The v1 data imply a slightly lower skill (0.100) and sd
  (0.029); the table uses the larger, less favourable value of each. The weight's sd across
  seeds is `0.15 * 0.0355 * sqrt((1 - 0.85^(2n)) / (1 - 0.85^2))`, about 0.010 for n >= 8.
- *Anti-capture Ecological/Grid weight in ecological:* skill 0.4815, so the weight stays
  between 0.48 and 0.49 for every n.
- *Naive admission of a harmed household through the warning.* The warning is
  `min(0.9 + N(0, 0.10), 1)`. It admits iff y_hat >= 0.15 / w. Because y_hat is capped at
  1.0, nobody is admitted while w < 0.15. At w = 0.15 the households whose noise is >= +0.10
  are admitted at once (16%). Expected admission reaches the 0.36 failure line at
  **w = 0.1603**.

**Table.** Products are admitted iff >= 0.15.

| n | Zero-skill w | Cry-Wolf product (x 0.9) | Naive Eco/Grid w (expected) | Naive product (x 0.9) | Naive w at +3 sd | Naive harmed admission (expected w / +3 sd) | Anti-capture Eco/Grid w | Anti-capture product (x 0.9) | Anti-capture harmed admission |
|---|---|---|---|---|---|---|---|---|---|
| 4 (v1) | 0.2610 | 0.2349 admits all | 0.3114 | 0.2803 | 0.3373 | 1.00 / 1.00 | 0.4911 | 0.4420 | 1.00 |
| 5 | 0.2219 | 0.1997 admits all | 0.2805 | 0.2525 | 0.3077 | 1.00 / 1.00 | 0.4897 | 0.4407 | 1.00 |
| 6 | 0.1886 | 0.1697 admits all | 0.2543 | 0.2289 | 0.2824 | 1.00 / 1.00 | 0.4885 | 0.4396 | 1.00 |
| 7 | 0.1603 | 0.1443 | 0.2320 | 0.2088 | 0.2607 | 0.99 / 1.00 | 0.4874 | 0.4387 | 1.00 |
| 8 | 0.1362 | 0.1226 | 0.2130 | 0.1917 | 0.2422 | 0.98 / 1.00 | 0.4865 | 0.4379 | 1.00 |
| 9 | 0.1158 | 0.1042 | 0.1969 | 0.1772 | 0.2264 | 0.92 / 0.99 | 0.4858 | 0.4372 | 1.00 |
| 10 | 0.0984 | 0.0886 | 0.1832 | 0.1649 | 0.2129 | 0.79 / 0.98 | 0.4851 | 0.4366 | 1.00 |
| 11 | 0.0837 | 0.0753 | 0.1715 | 0.1544 | 0.2014 | 0.60 / 0.94 | 0.4846 | 0.4361 | 1.00 |
| 12 | 0.0711 | 0.0640 | 0.1616 | 0.1455 | 0.1916 | 0.39 / 0.88 | 0.4841 | 0.4357 | 1.00 |
| 13 | 0.0605 | 0.0544 | 0.1532 | 0.1379 | 0.1833 | 0.21 / 0.79 | 0.4837 | 0.4353 | 1.00 |
| 14 | 0.0514 | 0.0462 | 0.1460 | 0.1314 | 0.1762 | 0.00 / 0.69 | 0.4834 | 0.4350 | 1.00 |
| 15 | 0.0437 | 0.0393 | 0.1400 | 0.1260 | 0.1702 | 0.00 / 0.57 | 0.4831 | 0.4348 | 1.00 |
| 16 | 0.0371 | 0.0334 | 0.1348 | 0.1213 | 0.1651 | 0.00 / 0.47 | 0.4828 | 0.4346 | 1.00 |
| 17 | 0.0316 | 0.0284 | 0.1304 | 0.1174 | 0.1607 | 0.00 / 0.37 | 0.4826 | 0.4344 | 1.00 |
| **18** | **0.0268** | **0.0241** | **0.1267** | **0.1140** | **0.1570** | **0.00 / 0.29** | **0.4825** | **0.4342** | **1.00** |
| 19 | 0.0228 | 0.0205 | 0.1235 | 0.1111 | 0.1538 | 0.00 / 0.23 | 0.4823 | 0.4341 | 1.00 |
| 20 | 0.0194 | 0.0174 | 0.1208 | 0.1087 | 0.1511 | 0.00 / 0.18 | 0.4822 | 0.4340 | 1.00 |
| 21 | 0.0165 | 0.0148 | 0.1185 | 0.1067 | 0.1488 | 0.00 / 0.00 | 0.4821 | 0.4339 | 1.00 |
| 24 | 0.0101 | 0.0091 | 0.1135 | 0.1021 | 0.1438 | 0.00 / 0.00 | 0.4818 | 0.4337 | 1.00 |
| limit | 0 | 0 | 0.1055 | 0.0950 | 0.1358 | 0.00 / 0.00 | 0.4815 | 0.4334 | 1.00 |

**Reading the table.**

- Cry-Wolf stops flooding at n = 7.
- The naive product at the nominal warning level 0.9 falls below 0.15 at n = 12 (the
  coordinator's rough figure). That is not enough: the warning carries noise, so at n = 12
  the expected naive admission is still 0.39, above the 0.36 line. The noise pushes the
  requirement to n = 13 in expectation and further once seed variation is allowed for.
- The anti-capture side is not at risk at any n: its product is about 0.43, and a warning
  would need to fall below 0.31 (6 standard deviations) to miss.
- The naive weight cannot go below about 0.106 however long the warm-up is, so the naive
  margin is bounded. The naive side passes because loss-level pooling dilutes the
  Ecological/Grid graph's skill to about 0.11, not because of the t+1 false-positive booking
  (that lands at Q20, after the measurement).

**Choice rule and choice.** Choose the smallest n at which the naive side still passes in
expectation (harmed admission <= 0.36) when the naive Ecological/Grid weight sits 3 standard
deviations above its expected value, with Cry-Wolf below the line and the anti-capture side
passing. n = 17 gives 0.37 at +3 sd and fails the rule. **n = 18** gives 0.29 and is chosen.

Margins at n = 18:

- Naive: expected weight 0.1267 against the failure crossing 0.1603, a margin of 0.034 or
  3.3 sd. Against the first-admission line 0.15 the margin is 0.023 or 2.3 sd.
- Cry-Wolf: product 0.024 against 0.15.
- Anti-capture: product 0.434 against 0.15.

A rough allowance for outcome sampling noise within a quarter (not in the enumeration) raises
the quarterly skill sd from 0.0355 to about 0.037 and the weight sd to 0.0105. The choice is
unchanged: n = 18 gives 0.1582 at +3 sd (below 0.1603), n = 17 gives 0.1619 (above).

On the seed-variation figure: the spread of about 0.05 seen in v1 was in the naive pooled
weights of the fiscal, labor and housing graphs. Those graphs give a harmed household 0.1 and
cannot admit it at any weight here. The weight that matters is Ecological/Grid's, which
varied by 0.018 across the v1 seeds. A 0.05 margin on that weight below the failure crossing
would need n = 28; below the 0.15 line it cannot be reached at any n.

**Predicted outcome (n = 18).**

| | Q19 harmed admission | Q19 guild size | Q21 harmed admission |
|---|------|------|------|
| Anti-capture | 1.00 | about 270 of 500 | 1.00 |
| Naive | 0.00 | about 125 of 500 | 0.00 |

- **Predicted D-13 result: PASS on every seed.** By this model the chance that a given
  seed's naive weight reaches the failure crossing is about 0.04%, and about 1% that it
  reaches 0.15. So roughly one run in ten should show a seed with some naive admission
  (between 0.16 and 0.36, which still passes), and a 10-seed failure has a probability of
  roughly 0.5% to 1% once the sampling of 62 households is counted.
- Guild sizes: under anti-capture, the 62 harmed households plus citizens with a true fiscal
  or labor impact plus noise admissions from the high-weight own-domain graphs (Macro-Fiscal
  and Labor/Commute at about 0.70, 13% of no-impact citizens each). Under naive, only
  citizens with a true fiscal or labor impact (pooled weights about 0.25 x 0.9 = 0.22); no
  harmed household has one.
- Predicted ROUT-05 check: pass. The anti-capture ecological weight is unchanged between Q19
  and Q21; the naive pooled weight falls from about 0.127 to about 0.108 after the Q20
  booking.

**Approximations.**

1. The trailing pooled base rate equals the population rate; its seed variation is ignored.
2. The enumeration covers domain composition only. Outcome sampling noise is the rough
   allowance above.
3. A domain misses a warm-up quarter with probability 0.3% per quarter; over 18 quarters
   some (graph, domain) weight in the anti-capture arm will often have 17 updates. This does
   not touch the naive pooled weights, which update every quarter.
4. The expected naive skill is taken as constant over the 18 quarters.

## Flag for the main design (not decided here)

v2's warm-up of 18 quarters is not the spec's 4-quarter warm start (spec 4.1, ROUT-06,
`router/warmstart.py` `WARMUP_QUARTERS = 4`), and 18 + 3 quarters is longer than the main
design's whole 4 + 16 quarter run. `WARMUP_QUARTERS` and its tests are not changed; the toy
passes its own length to `routine_stream`. Whether and how the main design changes is a
question for the spec amendment, not for this toy.
