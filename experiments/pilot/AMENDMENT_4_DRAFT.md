# Spec amendment 4: draft for checking (2026-12-30)

Status: APPROVED by the user 2026-12-30. Written into `PROJECT.md`, tag `prereg-amendment-4`; `ROADMAP.md`, `REQUIREMENTS.md` and `CHANGELOG.md` follow. H1 to H5, their limits and the 296 runs do not change.
Two changes: the later studies with real people (sections 1 to 3) and 16-bit serving (section 4).

"Study 3" and "Study 4" are used because "Phase 3" and "Phase 4" already name other work in the roadmap. Study 1 is H1 to H5; Study 2 is human mode, already in the spec.

## 1. New text for `PROJECT.md`, section 1, after "Two modes"

> *Later studies with real people:* Studies 3 and 4 follow human mode. Each gets its own hypotheses, registered before its data, and no result of either enters H1 to H5.
>
> **Study 3, the represented person.** The agent offers its person evidence and stays faithful to them, whichever way they go. It is scored on fidelity to the person's own later answers and never on whether a belief changed.
> * *Evidence:* one bar for every topic. An item comes from an authoritative or peer-reviewed source and is open to challenge by any stakeholder. Its source, review status, challenges and changes of verdict are public. No single body certifies evidence; the record of the contest does. An item expires when the evidence goes out of date, not according to the topic.
> * *First guess:* a small classifier proposes a position for the person to correct. It is an orienting device: it is shown as a guess and is never stored as the person's view. Before guessing it retrieves from that person's own log and no one else's, so its guesses can improve as the log grows, without retraining. A guess accepted unchanged is stored and labelled "accepted a guess"; it does not count towards how firmly a belief is held. Corrections, the person's own words and repeated actions count in full. Where entries disagree, the newer one wins.
> * *Whether the guesses improve:* measured on occasions where the person answers first and the guess stays hidden, because agreement with a guess already seen may only show its influence.
> * *Depth by action:* how firmly a belief is held is read from what the person does: how often they respond when the topic comes up, and whether their answers agree over at least three occasions, weeks apart and in varied wording. It is measured before the related evidence is shown.
> * *Memory:* one dated log of the person's own words. They can read it, correct it by a new entry, and withdraw it. Every summary is derived from the log and can be rebuilt.
> * *Personal adapter:* added only if it predicts the person's later answers better than the log alone, with changed answers scored separately.
> * *Comparison group:* from the first day, a random group answers the same questions and is shown no evidence.
> * *Curve:* that the time to change grows exponentially with depth is one hypothesis among several (linear, plateau, threshold). The units are fixed before the data.
>
> **Study 4, belief trends in cohorts.** Observers see figures about dynamically aggregated cohorts, not individuals.
> * *Open use:* observers choose their own topics, cohorts and cuts. The software ranks no issue as more important and excludes no class of observer.
> * *Identity:* the bar is that nobody can be identified immediately and directly. Results carry no name, person number or cohort membership. A result for fewer than 3 people is withheld: a result for one person is that person's answer, and in a group of two each can work out the other's. Every other result is shown as it is, unanimous ones included. This is not anonymity: enough queries over enough time can single a person out, and the documentation says so.
> * *Observers are visible too:* every query and who made it goes to a public log, under the same rule for all.
> * *Trends:* each trend says whether it follows the same people or a changing group. Movement between cohorts is reported on its own.
> * *Claims:* results describe participants. A statement about the public needs a separately recruited random sample, and a statement about cause needs random timing or exposure.
>
> Before either study uses real people, its method must recover planted belief changes in simulated citizens, with answer noise, drop-out and an agent that influences them.

## 2. New section for `ROADMAP.md`, after Phase 6

> ### Later studies (not scheduled; none starts before Phase 6 is complete)
> | Study | Question | Needs first |
> |---|---|---|
> | 2. Human mode | Do agents behave as people do, including social proof? | Its own hypothesis and human benchmark |
> | 3. Represented person | Does the agent stay faithful as its person meets evidence over months? | Study 2; planted-change simulation passed; adapter against log compared |
> | 4. Cohort trends | Can belief shifts in groups be followed over time? | Study 3 with its comparison group running |

## 3. What was decided, by whom

| Point | Source |
|---|---|
| Purpose of Study 3; cohorts in Study 4; identity bar "not immediately and directly"; free slicing; no barred observers | user, 2026-12-30 |
| Evidence: authoritative sources, peer review, adversarial multi-stakeholder oversight, transparency | user, 2026-12-30. The founding essay (7 December 2026) has the oversight and transparency principle; neither it nor the spec said how an item of evidence is admitted, so the wording is new |
| Depth by action; classifier as an orienting device | user, 2026-12-30 |
| Curve as a hypothesis, one bar, one log, adapter only if better, comparison group | recommended in the belief change report, accepted by the user 2026-12-30 |
| Legal and ethics review | arranged by the user outside this project; not listed as a task |
| Depth measured before the evidence; the public log of queries; the simulation test first | proposed here, accepted by the user 2026-12-30 |
| Minimum group of 3 (first proposed as 10); the "nearly all" rule dropped | user questioned the need, revised proposal accepted 2026-12-30 |
| The classifier retrieves from the person's own log; accepted guesses labelled and not counted; newer entries win; improvement measured with the guess hidden | user's idea of memory, the three rules proposed here, accepted 2026-12-30 |

Why depth is measured before the evidence: if depth is read from steady answers and change from unsteady ones over the same period, "deeper beliefs change more slowly" is true by definition and cannot be tested.

Why an accepted guess does not count: when people were shown reversed versions of their own survey answers, 69% of 160 accepted at least one (Hall 2012, in the belief change report). A guess can therefore create the answer it records.

## 4. 16-bit serving (user ruling 2026-12-30), `PROJECT.md` section 2.3

In the registered deviation, replace "The merge is accepted as a close approximation, and the comparison is repeated on the trained pilot Tier-1 adapter before Phase 2." with:

> The comparison was repeated on the trained pilot adapter: it failed again under FP8 and passed under BF16 (top-1 agreement 0.995, mean absolute difference 0.061 against a tolerance of 0.095). The test's separate power check was not met (adapter effect 0.118 against 0.474 required), so the pass is weaker evidence than planned. All seven families are therefore served in BF16.

Section 6.2 also changes: 40.6 GPU-hours per run was measured in FP8, and the text now says so and gives the extra cost of BF16 measured so far (10% to 14% in five families at 10 adapter slots). A seven-family BF16 figure follows when the load tests are complete, as a change of its own.
