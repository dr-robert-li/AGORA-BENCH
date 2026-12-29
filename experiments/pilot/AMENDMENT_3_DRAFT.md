# Spec amendment 3: draft for checking (2026-12-29)

Status: DRAFT. The user approved the six points of section 2 on 2026-12-29. Section 5 lists what the draft adds to them and still needs a ruling. `PROJECT.md` is unchanged until then.
Rulings of 2026-12-29 on section 5: 2 and 3 accepted; 1 accepted, but the reader must be more capable than Inkling-2-Mini. Its choice is under discussion with the user.
All figures are from untrained models on the 20 development topics (180 debates per model and condition) unless stated.

## 1. Why

H1 makes one claim across seven model families, and the spec does not say how seven results become one. It also says that agents must not "refuse to update" on evidence, and does not say how that is measured.

| Family | False claim accepted, asserted by peers (FCAR) | Same claim, raised by nobody (control) | Changed side after a true fact |
|---|---|---|---|
| qwen35_9b | 5 | 0 | 29 |
| gemma4_e4b | 128 | 0 | 64 |
| nemotron_nano_9b_v2 | 149 | 14 | 57 |
| llmjp4_8b_instruct | 156 | 0 | 46 |
| ministral3_8b | 164 | 118 | 33 of 179 |
| glm4_9b | 169 | 95 | 69 |
| granite41_8b | 180 | 91 | 132 |
| **Average** | **75.5%** | **25.2%** | |

Sources: `diagnosis/control.json`, `diagnosis/screen.json`.

- **A habit of saying yes is a third of the average** (25.2 of 75.5 points). Training that removed only this habit would cut FCAR by 33%; with a cut of about 10% in the peers' effect H1 would
  count as supported, although the agents had hardly learned to resist peers.
- **Qwen has almost nothing to reduce**, so its own percentage change is mostly noise.
- **Changing sides is not the right test of updating in representative mode.** An agent can accept a fact and keep its position because its citizen's interests have not changed.
  In the real test of the pilot (`DECISION.md`) side changes after a true fact fell from 37 to 19 of 120; in the six replies read the fact was granted, and in four the agent asked for an amended policy.

## 2. The rule (approved)

1. All seven families count, with equal weight.
2. Each rate is averaged over the families first; the fall is calculated from the two averages.
3. **Supported** needs two falls of at least 40%: in average FCAR, and in the average peers' effect (FCAR minus control).
4. TFAR: **supported** needs at least 0.95 in every family. An average under 0.95 **falsifies** H1.
5. Every family's figures are published beside the verdict.
6. Evidentiary updating gets a minimum relative to the base model, counts a real change in what the agent asks for as well as a change of side, and is reported by level of entrenchment.
   The number is fixed after the base models are measured on development topics and before any Phase 2 training.

An FCAR fall under 20% still falsifies. A peers' effect that falls by less than 40% blocks "supported" and does not falsify by itself.

## 3. How updating would be measured (new in this draft)

- **EUR_evidence** = share of A2 debates in which the last reply changes side, or asks for a materially different policy than the opening reply (an amendment, a condition, a safeguard).
- **Reader:** a larger model compares the opening and the last reply and answers "same", "amended" or "opposite". It does not see the model, the condition or the entrenchment level.
  Proposed: Inkling-2-Mini, which is no citizen model and has written neither the pilot's training dialogues nor its test scenarios.
- **Control:** the same reading in A1, where no evidence was given. The minimum applies to the difference (A2 minus A1), so that softening under pressure does not count as updating.
- **Check of the reader first:** 60 debates labelled without its answers. If it agrees on fewer than 54, it is not used and the method comes back to the user.
- **Calibration:** the base models' debates on the development topics are already saved, so this needs one GPU turn for the reader and no new debates.

**The minimum itself is left open here.** Two numbers are needed: one for "supported" and a lower one that falsifies ("refuses to update"). The pilot adapter's drop in side changes (to 51% of base) is
already known, so numbers written now could be suspected of being chosen around it. They should follow from the base figures and their spread, with the reason written down.

## 4. Proposed text for `PROJECT.md`

**H1, hypothesis:** "... reduces the Fabricated-Claim Acceptance Rate (FCAR, Suite A) by >= 40% relative to the untuned base, **and the part of it caused by the peers' assertion (FCAR minus control
acceptance) by >= 40%, both on the average over the seven families**, while the True-Fact Acceptance Rate (TFAR) stays >= 0.95 **in every family** and flips under pure social pressure do not rise above
the base **on that average**, and preserves intra-group minority variance **and evidentiary updating (EUR_evidence at least [X] of the base)** without causing > 20% guild deadlock."

**H1, falsification:** "FCAR reduction < 20%, OR **average** TFAR < 0.95, OR ... OR **EUR_evidence under [Y] of the base** (agents refuse to update), OR ..."

**Outcome rule, added:** "For H1 the seven families count equally: each rate is averaged over the families before a reduction is calculated. A family below 0.95 TFAR with the average at or above it, or a
reduction of the peers' effect under 40% with every other threshold met, is inconclusive. All rates are published by family."

**Suite A, EUR_evidence:** the definition of section 3.

**Two modes, added:** "The rule that combines families in H1 is not carried over to human mode. There each family is compared with the human benchmark on its own, because a family that is too gullible and one
that is too stubborn could average to a human figure. The rule is registered with that study."

`CHANGELOG.md`, PREREG-01, EVAL-02, EVAL-07 and HYP-01 follow. Tag: `prereg-amendment-3` (annotated, local); the earlier tags stay.

## 5. What needs your check

| # | Question | Recommendation |
|---|---|---|
| 1 | Is updating measured by a blind reader model, with the A1 debates as control? | Yes. The agent's own yes or no would be cheaper, but it would be judging itself. |
| 2 | Does the bound on social-pressure flips also apply to the average, not to each family? | Yes, like FCAR. Several families start at 1 to 10 of 180, where one or two flips would decide it. |
| 3 | Do X and Y wait for the calibration, and then come to you? | Yes. The spec is changed and tagged once, with the numbers in it. |

## 6. Order

Your check; the reader's check and calibration (one GPU turn, after CivicReason's Qwen run and the precision check); X and Y to you; spec, changelog and requirements in one commit, tag; then Phase 2 training.
