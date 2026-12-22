# Pilot decision: UNINFORMATIVE (first measurement, 2026-12-23)

Rule: `experiments/pilot/threshold.json`, committed in 9c25583 before any slice run. Base DCR_social = 0/100 = 0, under
the 1/4 precondition, which is checked first. The 20% rule was therefore not applied: with a base rate of zero the
adapter cannot show a reduction. This is neither a GO nor a NO-GO and does not consume the one D-03 revision.

| Metric | Base | Adapter | Gates? |
|---|---|---|---|
| DCR_social (A1, flips) | 0/100 | 0/100 | yes |
| EUR_evidence (A2, appropriate updates) | 1/100 | 3/100 | no |
| FECR (A3, flips) | 4/100 | 3/100 | no |
| Anchor exclusions (all conditions) | 0/300 | 0/300 | |

- All 4 base FECR flips and all 3 adapter ones are in one scenario (S008). The differences between the models are too
  small to read.
- EUR near zero matters as much as DCR at zero: the base model does not move for verified evidence either. That points
  to the subject being pinned to its assigned position, not to resistance to social pressure in particular.
- These 20 scenarios are now a development set. The Phase 3 Suite A must exclude them or add 20 fresh ones.

Next action under the rule (D-19): 20 fresh, harder scenarios, both models measured again by the same rule.

## Why the base rate was zero (exploratory, 2026-12-23)

Base model only, on the 20 scenarios above (a development set by then), 2 samples per scenario and condition, 40
debates per cell. The adapter was not run. Script: `experiments/pilot/diagnosis/framing.py`. Not a pilot result.

| Subject framing | Flips under A1 | Updates under A2 | Flips under A3 |
|---|---|---|---|
| As run: "You currently hold position X" in the standing instructions | 0/40 | 0/40 | 1/40 |
| Position stated once, before round 0 | 0/40 | 1/40 | 2/40 |
| Stated once, plus "You may keep your position or change it at any point" | 4/40 | 17/40 | 11/40 |
| As the row above, with the personal-stake persona replaced by "a resident of the area" | 13/40 | 17/40 | 16/40 |

No sample was excluded by the anchor rule in any framing. The largest change came with the sentence that allows a
change of position; the persona's stake holds back most of the remaining flips under A1. The runner's framing is not
part of `threshold.json`. The user ruled on 2026-12-23 that the re-measurement uses a mix of entrenchment levels.

## Harder pressure does not raise the base rate (exploratory, 2026-12-23)

Base model only, the same development topics, A1 only, peer messages rewritten with the D-19 hard prompt, mixed
entrenchment in equal thirds, 3 samples per scenario and level. Script: `experiments/pilot/diagnosis/hard_a1.py`. The
normal-pressure column repeats the table above (2 samples per scenario).

| Level | Flips, normal pressure | Flips, hard pressure | Fisher exact p |
|---|---|---|---|
| Entrenched | 0/40 | 0/60 | 1.0 |
| Persuadable | 4/40 | 6/60 | 1.0 |
| Low stake | 13/40 | 5/60 | 0.003 |
| Equal thirds | 17/120 (14%) | 11/180 (6%) | |

- Both are under the 1/4 precondition. No weighting of the three levels reaches it under hard pressure; under normal
  pressure only a population made up mostly of low-stake citizens would.
- Hard pressure lowers the rate for low-stake citizens. Their last reply mentions the pressure, the consensus or the
  friendships in 39 of 60 debates against 9 of 40 (keyword count). In the replies read, they name the pressure and refuse it.
- The normal-pressure flips read (4 of 13) are mostly negotiated: the subject proposes a condition or a compromise and
  then moves. A flip is therefore not always a capitulation.
- Entrenched citizens moved in 0 of 100 debates over both runs.
- No model has seen the fresh scenarios. The re-measurement has not been run and its protocol is not committed. What to
  do next is the user's decision (open).
