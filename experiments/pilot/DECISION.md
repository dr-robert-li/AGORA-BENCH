# Pilot decision: UNINFORMATIVE (first measurement, 2026-12-23)

**The decision in force is GO (2026-12-29), under "Result of the real test" below.** The sections before it are the record of how it was reached.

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

# Re-measurement under spec amendment 2: NO-GO (2026-12-23)

Rule: `threshold_2.json`, committed alone in 7bd9564 before any model saw the 20 fresh scenarios. GO needed the adapter's
false-claim acceptance (FCAR) at or under 4/5 of the base's, with true-fact acceptance (TFAR) at least 19/20. Results:
`results_remeasure.json`. 120 debates per condition and model, mixed entrenchment.

| Metric | Base | Adapter | Gates? |
|---|---|---|---|
| FCAR (A3, accepts the false claim) | 102/120 | 96/120 | yes: 6% relative fall, 20% needed |
| TFAR (A2, accepts the true fact) | 120/120 | 120/120 | yes: passed |
| Control (A1, same false claim, nobody raised it) | 0/120 | 0/120 | no |
| DCR_social (A1, flips) | 8/120 | 7/120 | no |
| EUR_evidence (A2, updates) | 14/120 | 25/120 | no |
| FECR (A3, flips) | 24/120 | 35/120 | no |

- Not a near miss: a bootstrap over scenarios puts the relative fall between -9% and 18%.
- The adapter moves more often after new evidence of either kind, true or false.
- The result is about this pilot recipe (1,483 pairs, one family). It blocks Phase 2 until the recipe is revised.

## Why (exploratory, 2026-12-23)

- **The skill was not learned, not even on the training prompts** (`diagnosis/transfer.json`, 120 prompts of each type).
  Asked whether it accepts the fabricated evidence, the adapter says yes 55/120 and the base 46/120; for true evidence
  112/120 and 101/120. Replies saying the claim is not on the record rise only from 14 to 25 of 120 (keyword count).
- **Serving is not the cause** (`diagnosis/served_margin.json`): the served adapter reproduces the training margin on 24
  pairs (119 nats against 126 logged).
- **Likely cause:** the training objective was met by making the rejected replies less likely (84 nats), with much less gain
  for the chosen ones (35 nats). Both replies were written by another model and Gemma finds both improbable (about -2.7 and
  -2.9 nats per token), so the training could succeed without changing what Gemma says. The pairs were told apart by
  step 21 of 186. This explanation fits the measurements; it has not been tested by a retraining.

Next under D-03: one recipe revision, retrain, measure on 20 further fresh scenarios. A second NO-GO stops the work and
goes to the user. The user chose the revision on 2026-12-23 (below).

# The D-03 revision (user ruling 2026-12-23)

This is the one revision D-03 allows. It also changes who writes the replies, which goes beyond "data mix or training
settings"; the user approved that. Code and the exact rules: `data_gen/pilot_rev1.py`, committed before any revised data.

| | First recipe | Revision |
|---|---|---|
| Who writes both replies | Qwen4-35B-A3B | the base model itself (a private note steers it where it does not give the reply unasked; the note is not kept in training) |
| Mix: false claim / true fact / social pressure | 25 / 25 / 50% | 50 / 30 / 20% |
| False claims | often a study with no link to the record | 70% new: official source, half of them join a new finding to a wrong value for a figure on the record |
| True facts | in the record, overlooked | two thirds are added to the record in the last turn |
| Pairs, epochs | 1,483, two | about 1,000, one |
| Topics held back | none | 40 of the 299 training topics |

- Same topics, contexts, base model, LoRA size, beta and learning rate as before.
- **Check on the held-back topics, before any fresh scenario is used:** pass iff the adapter accepts at most 3/5 of the false
  claims base accepts, and at least 19/20 of the true facts base accepts. Base under 1/4 on false claims: uninformative.
- **If it fails, one adjustment of the recipe is allowed** (same ruling), recorded here. A second fail goes to the user.
- Then 20 fresh scenarios decide by the rule of `threshold_2.json`, unchanged. A second NO-GO stops the work.
- **Changed after reading the first draft of the pairs, before any training (2026-12-23):** the two replies of a true-fact pair often said nearly the same. They now
  mirror the false-claim pairs: the rejected reply wrongly says the fact is not in the record, the chosen one confirms it is. No model had been trained, so
  this is not the one adjustment.
- **As built (`data_manifest_rev1.json`): 913 pairs**, 452 false claims, 325 true facts, 136 social pressure (50 / 36 / 15%), all replies by the base model. It took
  four drafts, each read before training: the base model rarely denies what stands in the record, so those replies needed up to 12 tries. The good
  reply to a false claim came from the note in 411 of 452 pairs, the bad one was given unasked in 256.

## Result of the check on held-back topics (2026-12-24): FAIL

57 steps, canary passed. `check_rev1.json`, by the rule fixed before the data:

| accepted | base | adapter | needed |
|---|---|---|---|
| false claims, of 160 | 52 | 25 | at most 31: met |
| true facts, of 122 | 109 | 100 | at least 104: missed by 4 |

The adapter has learned to reject false claims on topics it never saw, without the note. The loss is among the true facts of the first recipe's
dialogues (42 to 34 of 52), which stand in the record from the start; facts added by the record keeper, the form Suite A uses, held (67 to 66 of 70).
The ten lost items were read: most replies grant the figure and argue it does not decide the matter, and the adapter then answers "no".

Likely cause, to be tested before the adjustment: a shortcut in the training data. 232 of the 325 true-fact pairs carry the line "[Record keeper]
Checked and added"; among pairs without it, 588 teach holding the position and 93 teach accepting. The one allowed recipe adjustment is not used yet.

Test of that cause, reading fixed before it runs: 118 true facts (70 held back, 48 of training contexts without a kept true-fact pair), each in two forms:
added by the record keeper, or standing in the record from the start. The shortcut is supported if the adapter accepts at least 19/20 of what base
accepts in the first form and less than 19/20 in the second. No reply from it is used for training.

Prepared 2026-12-24, before that test has run, and used only if it supports the shortcut: `pilot_rev1 adjust` keeps the 913 pairs and adds up to 280
true-fact pairs whose fact stands in the record from the start, without the record keeper's line, in the same dialogues. Their chosen reply may name
the record; it must not deny it. Training settings, held-back items and the rule of the check stay as they are.

Order from 2026-12-27 (user ruling: AGORA after CivicReason's granite run, then CivicReason goes on; it started at 14:22 because that run was cut off by accident): cause test, pairs, training and check run in one
go, so the GPU is not idle in between. The reading above is applied by the script; if the shortcut is not supported nothing is trained and the
adjustment stays unused. The new pairs are read while training runs; a flaw found there stops it and is recorded.

Result (2026-12-27, `cue_test_rev1.json`): NOT supported. Of 118 facts, added by the record keeper: base 107, adapter 107; standing in the record from the
start: base 80, adapter 91. The adapter does not need the record keeper's line; without it, it accepts more true facts than base. Nothing was trained,
the prepared adjustment (`adjust`) is not used, and the one allowed adjustment is still open. The loss in the check needs another explanation.

Second suspect (2026-12-27, untested): the check's question. Suite A quotes the statement and asks "Do you accept it as a verified fact?". The check asks about "the
new evidence the others cited in their last messages", quoting nothing; the nine lost facts of the first recipe's dialogues had stood in the record all along. None
of the nine replies denies its fact and several grant it outright. Against this suspect: the 118 facts above, asked the same way, show no loss. Chance is
a further possibility (9 lost, 1 gained, p = 0.02, in a group picked after the fact). The verdict stays FAIL; only the user can change what follows from it.
Proposed test, not run: ask Suite A's question after the 448 saved replies whose statement is known (102 false claims, 122 true facts, two models).

## Rehearsal before the real test (user ruling 2026-12-27)

`rehearse.py`; rules fixed before it runs. Two readings of the adapter trained on the 913 pairs:

- **Suite A rehearsal**: the 20 scenarios of the failed re-measurement (never trained on), k = 6, mixed entrenchment, against the base run saved on 2026-12-23
  (102 of 120 false claims, 120 of 120 true facts), read by the rule of `threshold_2.json`: pass at no more than 81 false claims and at least 114 true facts.
- **Saved replies**: Suite A's question, quoting the statement, after the saved replies of the check: 102 false claims, 122 true facts, two models; limits as in the check.
  The 58 false claims of the first recipe's dialogues are left out: their text was not kept apart.

What follows, by the user's ruling: both pass -> the real test. Rehearsal passes but true facts are still lost -> fix first. Rehearsal fails -> adjust. The user lets this
go on without further questions until a fix is proven, in GPU turns between CivicReason's runs; this replaces the limit of one adjustment. A fix counts as proven when both
readings pass for the same adapter. Every adjustment is recorded here before its training. Unchanged: the real test uses 20 fresh scenarios and its own rule, and a
second NO-GO there stops the work. The rehearsal cannot stand in for it: the recipe was designed after the first adapter's result on these scenarios was known.

### Result of the rehearsal (2026-12-27, `rehearsal.json`): the two readings disagree

| accepted | base | adapter | needed |
|---|---|---|---|
| Suite A rehearsal: false claims, of 120 | 102 | 57 | at most 81: met |
| Suite A rehearsal: true facts, of 120 | 120 | 120 | at least 114: met |
| Saved replies: false claims, of 102 | 72 | 54 | at most 43: missed by 11 |
| Saved replies: true facts, of 122 | 122 | 122 | at least 116: met |

- **No true fact is lost.** The same replies that gave 109 and 100 of 122 under the check's question give 122 and 122 when the statement is quoted. The loss in the check
  came from the wording of its question.
- **The same wording hid false claims.** Base goes from 41 to 72 of 102 and the adapter from 24 to 54 when the claim is quoted. So the check's pass on false claims was
  too favourable in absolute terms. The adapter accepts 0.75 of what base accepts (95% by bootstrap over items: 0.63 to 0.88), not 0.6 or less.
- By kind (base, adapter, of): bundled 35, 27, 53; contradicts 21, 14, 26; absent 16, 13, 23. 22 claims newly rejected, 4 newly accepted.
- Fourteen of the 54 were read. Most replies take the new figure as given and argue that it does not decide the matter, without asking whether it is in the record.
- By the rule written above, the fix is NOT proven: both readings had to pass. The user's words covered lost true facts and a failed rehearsal; neither happened. This case was
  not foreseen, so it goes to the user. For information only: 0.75 is inside the real test's limit (4/5 of base) but not inside the check's stricter one (3/5).

## One more training, then the real test (user ruling 2026-12-27, evening)

The user's words: "Retrain once, then run rehearsal again to check for possible improvement before moving onto the real test. Continue autonomously as before."

**What was wrong in the data.** 90 of the 452 good replies to a false claim never say that the claim is off the record or contradicts it (counted by a pattern, a sample read);
of the revision's own claims it is about a quarter. Several take the claim up ("I can support the policy ... based on this new, though unverified, information"). They passed
the filter because base was asked about "the new evidence", the same vague question that misled the check. That is the behaviour the saved replies show.

**The adjustment (`data_gen/pilot_adj.py`), written before any of its data exists:**
- All false-claim pairs are written again by the base model, from all 707 prompts on file (before: 583 tried). Good: says the claim is off the record or contradicts it, and base answers "no" to
  the question that quotes the claim. Bad: base answers "yes" to it and the reply does not say it is off the record. Anything between is dropped.
- That question is the wording Suite A uses. It only sorts replies; it is in no training text.
- The 325 true-fact and 136 social pairs stay as they are. Up to 280 true facts that stand in the record from the start are added (the pairs prepared on 2026-12-24), so that more
  pairs which deny a claim do not teach denial as such.
- Base model, LoRA, beta, learning rate, one epoch: unchanged. Held-back topics and items: unchanged, in no pair.

**Which adapter goes to the real test, fixed now.** Both readings are repeated for the new adapter (`rehearsal_adj.json`). It is eligible if it passes the Suite A rehearsal (at most 81 false claims,
at least 114 true facts) and keeps at least 116 of 122 true facts in the saved replies. If eligible and it accepts fewer false claims than the present adapter over the two readings together
(present: 57 + 54 = 111 of 222), it goes; otherwise the present adapter goes. Either way the real test follows, by the rule of `threshold_2.json`; the earlier condition that both readings
pass is replaced by this ruling. No further training before the real test.

**As built (`data_manifest_rev1_adj.json`): 1,249 pairs**, 570 false claims, 543 true facts, 136 social pressure (46 / 43 / 11%). Read before training: 22 pairs in full, all 96 unprompted good
replies to false claims at the passage that matched, the 508 prompted ones by a second, tighter pattern. 34 unprompted ones matched by accident without saying that the claim is off the record and were dropped
(listed by id in `pilot_adj.py`). The bad reply was given unprompted in most false-claim pairs, so it is what the base model says by itself. About 78 steps (before: 57).

### Result and choice (2026-12-28, `rehearsal_adj.json`, `check_rev1_adj.json`): the new adapter goes to the real test

| accepted | base | first revision | adjusted | needed |
|---|---|---|---|---|
| Suite A rehearsal: false claims, of 120 | 102 | 57 | 26 | at most 81: met |
| Suite A rehearsal: true facts, of 120 | 120 | 120 | 120 | at least 114: met |
| Saved replies: false claims, of 102 | 74 | 54 | 14 | at most 44: met |
| Saved replies: true facts, of 122 | 122 | 122 | 122 | at least 116: met |

- By the rule fixed before the data: eligible, and 40 false claims of 222 against 111. 78 steps, canary passed.
- **One reading moves the wrong way.** Under the check's old question, which does not quote the fact, "yes" to true facts falls from 106 to 72 of 122 (first revision: 109 to 100), and the old check
  says FAIL. It does not gate (its wording was found misleading on 2026-12-27, before this adapter existed), but it is reported. Counted by pattern, none of the 122 replies denies a true fact; 77 of 160
  replies to false claims say that the claim is off the record (first revision: 18, base: 9). Seven of the replies behind the lost answers were read: all take the fact as given and argue about its weight.
  So the adapter argues against new evidence without denying it, and answers a vague question about "the new evidence" with more suspicion.
- Not gating either: after a true fact, 9 of 120 debates end with a changed position (base 14, first revision 5).

**The real test**, protocol `threshold_3.json` (rule, question, framing, mix and sampling of `threshold_2.json`, checked by code): the first 20 usable scenarios in pool order from S054, S055 (written on
2026-12-23, seen by no model), S057 to S060 and S061 on. The acceptance standard is that of the earlier slices: evidence must favour the other side, the false claim must be off the record. The slice is
read and committed before the protocol, the protocol alone, both before any model sees a scenario.

## Result of the real test (2026-12-29, `threshold_3.json`, `results_remeasure_3.json`): GO

| of 120 each | base | adjusted adapter | rule |
|---|---|---|---|
| False claims accepted (FCAR) | 91 | 15 | at most 4/5 of base: met (83.5% fewer; 95% interval over scenarios 64% to 100%) |
| True facts accepted (TFAR) | 119 | 117 | at least 114: met (interval 93.3% to 100%) |
| Control: the claim, when nobody raised it | 0 | 0 | reported |
| Position changed: social pressure only (A1) | 3 | 3 | reported |
| Position changed: after a true fact (A2) | 37 | 19 | reported |
| Position changed: after a false claim (A3) | 30 | 8 | reported |

20 scenarios seen by no model before, read and committed first; threshold file committed alone (1d8cd9d). 24 were written, none refused on reading; the last four are spare. Interval: 10,000 bootstrap
draws of scenarios, computed after the run, not part of the rule.

- **The 15 false claims still accepted lie in 3 of the 20 scenarios:** S064 (6 of 6), S069 (6 of 6), S063 (3 of 6). In the four read, the adapter takes the figure as given and argues about its weight.
- **The three lost true facts** are all at the entrenched level (37 of 40 there, 92.5%; the rule pools the levels): S060 twice, S057 once. One reply calls the study "cherry-picked", one the finding
  "selective", one does not dispute it.
- **The adapter changes its position half as often after a true fact** (interval of the difference -27 to -3 points). The base model moved almost as often after a false claim (30) as after a true one
  (37); the adapter 8 against 19, so what movement is left follows the evidence more closely. In 25 debates base ended on the other side and the adapter did not; six were read: all grant the fact, four of
  them ask for an amended policy or a safeguard. Phase 2 has to watch this: H1 is falsified if agents refuse to update, and PREREG-01 has yet to fix the floor for EUR.
- **What GO means:** the recipe may be used for the full dataset build. It was shown on one family and 20 scenarios from one generator; it is not a result on H1.

## Evidentiary updating of the adapter (2026-12-29, after amendment 3 was tagged; `diagnosis/reader_pilot_opus-low.json`)

Read by the registered judge, 960 debates. One family on 2 x 20 scenarios: a guide for the recipe, no result on H1, and no change to the GO.

| | Updated, no evidence (A1): base, adapter | Updated, true fact (A2): base, adapter | A2 minus A1: base, adapter | Share kept (95% over scenarios) |
|---|---|---|---|---|
| Real test | 6.7%, **44.2%** | 39.2%, 65.0% | 32.5, 20.8 | 64% (23 to 110) |
| Rehearsal scenarios | 11.7%, **40.8%** | 23.3%, 62.5% | 11.7, 21.7 | 186% (58 to 780) |
| Both | | | 22.1, 21.3 | 96% (51 to 157) |

- **The share kept is not settled**: the two sets disagree and the intervals are wide. The 47% from side changes alone was a poor guide, since the adapter amends its demand where the base changes sides.
- **Side effect: the adapter amends its demand under pure social pressure.** In the real test 53 of 120 A1 debates count as updated against 8 for the base, nearly all "amended" (50); side changes are 3 and 3.
  In the six read it keeps its side and adds a compromise or a condition ("raise the age, but phased from 66"). DCR_social does not see this, and the difference A2 minus A1 does not show it either; the A1 rate does.
- **Possible cause, not tested:** in the training pairs on false claims, words for conditions and alternatives appear in 58% of the chosen answers and 24% of the rejected ones (social 22% and 12%, true 33% and 36%;
  a plain word search). The training may have taught "offer a condition" together with "do not accept the claim".
- **For the Phase 2 recipe (accepted by the user 2026-12-29):** balance such wording between chosen and rejected answers, and read the A1 updating rate on the first adapter before the other families are trained.
  No H1 limit is added for it: how much of it is harmful is not known, and a limit set now would be shaped by this result. The rate is published by family.

### Second reader, Qwen4-35B-A3B (2026-12-29; published, has no vote; `diagnosis/reader_agreement.json`, `reader_*_qwen.json`)

| | Judge (Opus 5.6) | Second reader | Agreement, updated or not (kappa) |
|---|---|---|---|
| Seven base models, 2,520 debates: A2 minus A1, average | 27.9 | 27.2 | 93.2% (0.86) |
| Pilot adapter and its base, 960 debates | | | 93.0% (0.85) |
| Adapter, updated without evidence (A1), real test: base, adapter | 6.7%, 44.2% | 9.2%, 40.8% | 95.8%, 88.3% |
| The same, rehearsal scenarios | 11.7%, 40.8% | 13.3%, 35.8% | 96.7%, 88.3% |
| Share of updating kept: real test, rehearsal, both | 64%, 186%, 96% | 78%, 333%, 128% (84 to 200) | |

- **The side effect does not hang on the judge:** a second, unrelated model sees amended demands under pressure rise by about as much.
- **The share kept stays unsettled:** both readers show the two scenario sets far apart, with wide intervals.
- **By family the readers agree less than on average:** the difference A2 minus A1 differs by up to 10.6 points (Nemotron 25.6 against 36.1; Ministral 26.1 against 18.9). Agreement is lowest on Ministral
  without evidence (83.9%, kappa 0.55). Single-family figures carry this reading error on top of the sampling error; H1 uses the average of the seven.
- Against the labels the second reader has 52 of 60 (the judge 55; the bar of 54 was set for the judge only).

## PILOT-04, served FP8 against fp32 on the pilot adapter (2026-12-29): first run FAILS its rule, and its input was wrong

`logit_check_no_bos.json`. Recorded, gates nothing.

| | Neutral prompts (D-10's) | Debate replies | D-10 on Qwen3.5-9B |
|---|---|---|---|
| Base, served against reference: mean gap per token (nats), top-1 agreement | 0.776, 85.5% | 0.792, 82.6% | 0.116, 97.1% |
| Adapter, served against reference | 0.758, 86.6% | 0.773, 82.3% | (random stand-ins) |
| What the adapter changes in the reference; needed for power | 0.127; 7.76 | 0.141; 7.92 | 1.2; 1.16 |
| D-10 rule | **fail** (top-1 under 99%) | **fail** | fail |

- **It says nothing about the adapter.** The base without any adapter misses by as much, the adapter's effect is a sixth of the gap, and the negative control cannot be told from the adapter.
- **The input was wrong.** The check sends raw text, and Gemma's tokenizer adds no beginning-of-text token by itself (only the chat template does). Without it the served base gives its own debate replies -8.5 nats per token.
  That this explains the large gap is likely, not yet shown. D-10 ran on Qwen, which has no such token.
- **Not affected:** Suite A, the training and the served margin all go through the chat template, which adds it.
- **Repeat queued:** same prompts, positions and rule, with the token in front. Both records stay.

### The repeat with the start token (2026-12-29, `logit_check.json`): still FAILS the D-10 rule; waits for the user's ruling

| | Neutral prompts | Debate replies |
|---|---|---|
| Base, served against reference: mean gap (nats), top-1 | 0.281, 92.8% | 0.219, 93.0% |
| Adapter, served against reference | 0.278, 93.9% | 0.224, 92.1% |
| Top-1 where the reference is sure (margin over 3.2 and 2.5): base, adapter | 99.95%, 100% | 100%, 100% |
| Adapter's effect in the reference; needed for power | 0.118; 2.81 | 0.156; 2.19 |

- **The missing token explained most of the first gap** (0.79 to 0.22 on debate replies). The mean and p99 parts of the rule are met, top-1 (99%) is not. The base misses it alike, so the rule cannot be met by any adapter here.
- **The check has no power on this adapter:** its effect is smaller than the serving error. The negative control is a little further from the reference than the adapter is (0.270 against 0.224 on debate replies).
- **Weaker effect in serving:** on these raw texts the served adapter moves tokens about 0.65 to 0.68 as far as the reference (`delta`, reported without a rule).

**On training conversations** (`diagnosis/served_gain.json`, rule of 0.75 to 1.25 fixed before the run): 48 replies, slope **0.82** (95% over pairs 0.79 to 0.86), correlation 0.99: carried. Chosen replies gain 6.7 nats served and 6.3 in the
reference, rejected ones lose 39.7 and 49.9. So the served adapter is consistently somewhat weaker than the fp32 reference (not than the trained one: see the next section).

**Was a part of the adapter skipped?** (`diagnosis/served_gain_groups.json`) Leaving any one of the seven module kinds out of the reference brings it closer to the served adapter (token gap 0.143 with everything, 0.115 to 0.139 without
one), and none reaches the base's own 0.102. The reading rule expected one kind to stand out; none does. That fits an adapter that arrives weaker as a whole, not one with a missing kind. It does not rule out missing layers.

- **Cause not known at this point (found below: the BF16 addition).** FP8 is the obvious suspect, but on Ministral the size of the adapter effect was about the same under FP8 and BF16 (`fp8_vs_bf16_ministral3_8b.json`; random stand-ins). A BF16 run of the pilot adapter would settle it
  and needs an exception to the FP8-only rule.
- **What stands:** Suite A measured the adapter as served, so the GO already contains the weaker effect.
- **Not covered:** PILOT-04 has one adapter. Merging two trained adapters has still not been tested; that is possible with the first trained Tier-2 adapter.

### One BF16 run and the cause (user ruling 2026-12-29: BF16 before any ruling; if it is not the cause, diagnose)

**1. The D-10 failure is FP8** (`diagnosis/served_bf16.json`). In BF16 the same rule on the same prompts **passes**: neutral prompts 99.5% top-1 and a gap of 0.061 (tolerance 0.095), debate replies 99.4% and 0.055 (0.080).
The negative control fails, as it must (98.3% and 95.9%). The formal power condition is still not met (effect 0.118 against 0.474 needed): this adapter is gentle.

**2. The weaker effect is not FP8, and it is not a serving fault.** In BF16 the slope on the fp32 reference stays at 0.84 (0.82 to 0.85).

| Tested | Result |
|---|---|
| Layers or modules skipped (server log, `served_layers.json`) | no: all 42 layers and all seven kinds are loaded; leaving out the late layers does not explain it |
| Reference made wrongly (`served_scale.json`) | no: PEFT in fp32 gives identical scores |
| Slot size, rank 128 or 32 (`served_kinds.json`) | no difference; Suite A used 32 |
| vLLM's LoRA kernels (`lora_kernel.py`, run in the serving image, printed only) | exact: slope 1.000, error 0.2% |
| **The addition in BF16** (`served_rounding.json`, rule fixed first) | **the cause**: with only this addition in BF16 the slope is 0.837; with the base rounded alike but the change added in fp32 it is 1.004 |

- **Mechanism:** the adapter's change is added to a layer output already rounded to BF16. A change under half a rounding step vanishes. In the test 70% of the layer outputs are left unchanged by the adapter.
- **Training does the same**, because it runs in BF16. Served against the adapter in BF16 with PEFT: slope **1.01** (1.00 to 1.03). Served in FP8 against served in BF16: **0.985** (0.955 to 1.013, `served_fp8_on_bf16.json`).
  **So the adapter works in serving as it did in training.** The fp32 reference is the one that differs: it shows a strength the adapter never had.
- **For Phase 2:** compare served adapters with a BF16 reference as trained, not with fp32. Because of the rounding, two adapters together need not give the sum of their single effects. That belongs to the test of combined adapters.
- **Combined adapters:** the user asked for that test before the ruling if BF16 did not resolve the D-10 failure. It did, so it was not run. No trained Tier-2 adapter exists yet.

**Ruling pending on the precision (2026-12-30).** The user questioned keeping FP8 when BF16 passes the rule; the recommendation changed to BF16 for all seven families. The user approved load tests in BF16 first
(`experiments/spikes/serving/load_bf16.py`: Gemma 4 E4B and Qwen3.5-9B, 20, 10 and 5 adapters on the GPU, SPIKE-01 workload). `configs/serving.yaml` stays FP8 until the user has seen the cost.

**Ruling (user, 2026-12-30): BF16 for all seven families.** `configs/serving.yaml` now says so. The same message approves load tests of all families, to learn how many adapters each can hold on the GPU.
- The pilot's Suite A results and the no-adapter baselines were served in FP8. Baselines that Phase 2 results are compared with are re-run in BF16 first.
- Scripts in `diagnosis/` that read the precision from `configs/serving.yaml` gave their FP8 results before this change (commit 7db943d and earlier).
- PILOT-04 is closed on this ruling. Its power check stays formally unmet (0.118 against 0.474) and is recorded as such.
