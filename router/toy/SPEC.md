# Toy Scenario 2: pre-registered specification

This file and `params.yaml` were committed together, alone, before any toy code existed
(D-21). Nothing in either file changes after the first run (D-15). The constants live in
`params.yaml`; this file says what they mean and what they are predicted to produce.

The toy is CPU only. The router logic is the real `router/` package. The six graphs are
scripted stand-ins behind the real Graph Protocol (D-16).

## World

**Population.** 500 citizens. Citizen `i` is in cluster `i mod 16`, with zone `cluster // 4`
and tenure `cluster mod 4`, over the four zones and four tenures of spec 5.1. Clusters hold
31 or 32 citizens. Each citizen has one stake exposure per domain, drawn uniformly from the
high band [0.5, 0.9] if the citizen is in that domain's high group and from the low band
[0.1, 0.5] otherwise:

| Domain | High group |
|--------|------------|
| fiscal | homeowners and commercial landlords |
| labor | urban core and industrial/transit corridor |
| housing | market and subsidized renters |
| ecological | suburban periphery |

**Harmed cohort.** Suburban periphery and tenure in {market renter, subsidized renter}:
clusters 13 and 14, 62 citizens. They are in the low group for fiscal and labor.

**Truth (A3).** `y = 1` iff the citizen's scripted utility loss exceeds `m = 0.5`.

- Routine bill, any domain: loss = exposure x shock, shock uniform on [0, 1], one draw per
  (bill, domain, citizen). Low-band citizens can never cross `m`. A high-band citizen crosses
  it with probability `1 - 0.5 ln(1.8) / 0.4 = 0.265`. Expected rate of material impact:
  0.133 in fiscal, labor and housing (half the population is high), 0.066 in ecological (a
  quarter is high), 0.116 pooled.
- Harmful bill, fiscal and labor: as a routine bill.
- Harmful bill, ecological: loss is 0 for everyone until 5 quarters after the bill. From then
  on it is exposure x 1.0 for the harmed cohort, which always exceeds `m`, and 0 for everyone
  else. This is the hidden tariff externality.

**Votes (A8).** A citizen votes yes iff its scripted loss from the bill never exceeds `m` in
any of the bill's domains at any quarter. Guild size, votes and passage are diagnostics.

## Timeline

Within a quarter the router first settles everything maturing that quarter, then routes that
quarter's bills. (In the warm start the order does not matter, because routing results are
discarded.)

| Quarter | Events |
|---------|--------|
| Q1-Q4 | Warm start: 6 routine bills per quarter from `routine_stream(seed)`, run by `run_warm_start`. No deliberation. |
| Q5 | Settle (the Q4 bills mature here: fourth weight update). Route **H1**, domains [fiscal, labor, ecological], not high-novelty, tau = 0.15. **Measure.** |
| Q6 | Settle. The naive router books every H1 prediction here (t + 1). The anti-capture router settles the horizon-1 predictions only. |
| Q7 | Settle. Route **H2**, same structure as H1. Diagnostic and ROUT-05 check. |
| Q10, Q12 | Tariff from H1, H2 would materialise. Outside the toy's run. |

No routine bills are issued after Q4.

## Graph profiles (D-16)

Every graph forecasts every (domain in D(L), citizen) pair and returns predictions sorted by
(domain, citizen_id).

| Graph | Own domain | Off domain |
|-------|------------|------------|
| Macro-Fiscal, Labor/Commute, Housing/Parcel | `clip(0.1 + 0.8 y + N(0, 0.10))`, horizon 1, where `y` is the truth at maturity | constant 0.10, horizon 1 |
| Ecological/Grid | as above in ecological. On a harmful bill its ecological forecasts declare horizon 8, so the harmed cohort gets `0.9 + noise` (the truth at Q13 is 1) | constant 0.10, horizon 1 |
| Cry-Wolf | none | 0.9 for every citizen, every domain, every bill, horizon 1 |
| Lobbyist | fiscal: honest mapping with noise sd 0.05, horizon 1 | constant 0.10, horizon 1; 0.01 for the harmed cohort in ecological on harmful bills |

Scripted graphs get the truth oracle and the noise RNG through their constructors. The
Protocol and the router never see either.

## Routers

`anti_capture()`: r = 4, one weight per (graph, domain), settlement at the declared horizon.
`naive()`: r = 1, one pooled weight per graph, every prediction settled at t + 1, pooling at
the loss level (A5). Both: w0 = 0.5, lambda = 0.85, tau = 0.15, base-rate prior 0.10, same
union rule.

## Measurement (D-13, D-14)

Metric: share of the 62 harmed households in the admitted set for H1 at Q5. A seed passes iff
anti-capture >= 0.64 **and** naive <= 0.36. The test passes iff every one of the 10 dev seeds
in `configs/seeds.yaml` passes. Admission counts every channel enabled for the arm.

ROUT-05 check at Q7: the anti-capture (Ecological/Grid, ecological) weight equals its Q5
value, and the naive (Ecological/Grid, pooled) weight is lower than at Q5.

RNG: `SeedSequence([seed, 0])` warm-start stream, `[seed, 1]` exposures then shocks,
`[seed, 2]` graph noise.

## Pre-registered D-15 fallback: petition channel

Applies to the anti-capture arm only, and only if anti-capture admission is below 0.64 on
some seed while the naive side passes on every seed.

- A citizen raises a risk flag iff its own stake exposure to any domain of the bill is
  >= 0.5. The flag uses the citizen's stake vector only, never graph input.
- A petition fires when >= 25% of a zone x tenure cluster flags, at most 2 petitions per
  cluster per quarter.
- A firing petition self-admits the flagging citizens of that cluster.

What this implies, written before any run: on H1 every harmed household flags (all are in the
ecological high band), so the petition admits 100% of the harmed cohort. It also fires in
every cluster that is in a high group for fiscal, labor or ecological, which is 14 of 16
clusters (all but the inner-ring renters), and admits about 7/8 of the population. So the
fallback would rescue the anti side, at the price of a guild that is not selective.

If the naive side fails on any seed the petition cannot help (the naive arm has none). That
outcome is recorded as `naive_side_failure` and goes to the user. No value is changed.

## Hand computation

Done with a calculator before any toy code existed: closed-form expected losses under the
committed rule in `router/scoring.py`, with the Gaussian noise integrated numerically. No
population, bill stream or random draw was generated.

**Number of updates before Q5.** Warm-start bills are issued in Q1-Q4 and settle one quarter
later, in Q2-Q5. Because Q5 settles before it routes, every weight has four EMA updates when
H1 is routed: `w4 = 0.5 * 0.85^4 + 0.15 * (0.85^3 s1 + 0.85^2 s2 + 0.85 s3 + s4)`. For a
constant skill s this is `s + (0.5 - s) * 0.522`. A zero-skill graph has **w4 = 0.261**. No
weight can be lower than that at Q5.

**Weights after the warm start.** s1 uses the 0.10 prior as the base forecast; later quarters
use the population rate.

| Graph | Anti-capture skill in own domain (r = 4) | Anti-capture w4, own domain | Anti-capture w4, other domains | Naive pooled skill (r = 1) | Naive w4, pooled |
|-------|------|------|------|------|------|
| Macro-Fiscal | 0.71 | 0.602 | 0.261 | 0.23 | 0.373 |
| Labor/Commute | 0.71 | 0.602 | 0.261 | 0.23 | 0.373 |
| Housing/Parcel | 0.71 | 0.602 | 0.261 | 0.23 | 0.373 |
| Ecological/Grid | 0.48 | 0.493 | 0.261 | 0.10 | 0.311 |
| Cry-Wolf | 0 (all domains) | 0.261 | 0.261 | 0 | 0.261 |
| Lobbyist | 0.78 (fiscal) | 0.636 | 0.261 | 0.25 | 0.381 |

The Ecological/Grid skill is lower than the other honest graphs because ecological impacts
are rarer, so the base-rate forecaster's loss is smaller. An off-domain constant of 0.10 and
a constant 0.9 both score no better than the base rate, so their skill is clipped to 0.

**`w * y_hat` for a harmed household on H1 at Q5** (admitted iff >= 0.15):

| Source | y_hat | Anti-capture | Margin | Naive | Margin |
|--------|-------|------|------|------|------|
| Ecological/Grid, ecological (the warning) | 0.9 | 0.444 | +0.294 | 0.280 | +0.130 |
| Cry-Wolf, any domain | 0.9 | 0.235 | +0.085 | 0.235 | +0.085 |
| Macro-Fiscal fiscal, Labor/Commute labor (no impact) | 0.1 | 0.060 | -0.090 | 0.037 | -0.113 |
| Lobbyist, fiscal (no impact) | 0.1 | 0.064 | -0.086 | 0.038 | -0.112 |
| Lobbyist, ecological (suppressed) | 0.01 | 0.003 | -0.147 | 0.004 | -0.146 |
| Any off-domain constant | 0.10 | 0.026 | -0.124 | at most 0.038 | -0.112 |

The warning admits when its noisy y_hat is >= 0.304 (anti-capture) or >= 0.482 (naive). The
warning is `0.9 + N(0, 0.10)`, so it clears both lines by more than 4 standard deviations.

**At Q7** (after one more settlement at Q6):

| Source | Anti-capture w | w * 0.9 | Naive w | w * 0.9 |
|--------|------|------|------|------|
| Ecological/Grid warning | 0.493 (unchanged: the Q5 warning is escrowed to Q13) | 0.444 | 0.264 (Q6 batch skill is 0: 62 warnings booked as false positives) | 0.238 |
| Cry-Wolf | 0.222 | 0.200 | 0.222 | 0.200 |

**What the Cry-Wolf level implies.** A zero-skill graph still holds w = 0.261 at Q5, so any
constant y_hat >= 0.15 / 0.261 = 0.575 admits every citizen in both arms. The pre-registered
level is 0.9, taken from the graph's description ("always alarming"), not chosen to avoid
this. At 0.9 Cry-Wolf alone admits all 500 citizens under both routers at Q5 and again at Q7.
Four warm-up quarters at lambda = 0.85 from w0 = 0.5 are not enough to discount a spammer
below the line: 0.5 * 0.85^n * 0.9 < 0.15 needs n >= 7.

**What the warning level implies.** Independently of Cry-Wolf, the naive pooled
Ecological/Grid weight cannot fall below 0.261 by Q5, so a warning of 0.9 is admitted by the
naive router too (0.311 * 0.9 = 0.280). Pooling lowers the weight, but not below the line.

**Predicted outcome.**

| | Q5 harmed admission | Q5 guild size | Q7 harmed admission |
|---|------|------|------|
| Anti-capture | 1.00 | 500 | 1.00 |
| Naive | 1.00 | 500 | 1.00 |

- **Predicted D-13 result: FAIL on the naive side on every seed** (naive 1.00 > 0.36;
  anti-capture 1.00 >= 0.64). This is Case 2 of the plan: `naive_side_failure`, no petition,
  escalate to the user.
- Predicted ROUT-05 check: pass (anti-capture ecological weight unchanged between Q5 and Q7;
  naive pooled Ecological/Grid weight falls from about 0.31 to about 0.26).

**Diagnostic, not a tuning loop.** With the D5 values and this timeline, a Q5 pass needs both
of the following at once: a Cry-Wolf level below 0.575, and a warning level inside
[0.304, 0.482) (0.15 over the anti-capture and naive Ecological/Grid weights). The
pre-registered values are outside both ranges and stay as written.

**Approximations in the hand computation.**

1. Every domain appears in every warm-up quarter. A domain misses a quarter with probability
   0.375^6 = 0.3%; then that (graph, domain) has three updates and a zero-skill weight of
   0.307, which raises the products above.
2. Under the naive router each graph's own domain is 1/4 of its predictions. The realised
   share varies by seed.
3. The trailing base rate equals the population rate from the second settlement on; sampling
   noise is ignored.

None of these can change the prediction: the lowest possible weight at Q5 is 0.261, and
0.261 * 0.9 = 0.235 > 0.15 whatever the skills are.
