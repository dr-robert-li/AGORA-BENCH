---
phase: 01-de-risking-spikes-and-setup
plan: 09
subsystem: pilot
tags: [pilot-data, preference-pairs, suite-a-slice, held-out]
status: complete

requires:
  - phase: 01-12
    provides: "the synthesizers and configs/synthesizers.yaml"
  - phase: 01-08
    provides: "pins, the pilot family, prereg-baseline"
provides:
  - "configs/pilot.yaml and configs/pilot_topics.yaml (60 slice-pool topics, 299 training topics, registered before generation)"
  - "data_gen/pilot_dialogues.py and data_gen/suite_a_slice.py (resumable generators with self-checks)"
  - "artifacts/pilot/dialogues.jsonl: 1,483 preference pairs (git-ignored; sha256 in the manifest)"
  - "eval_harness/data/suite_a_pilot_slice.jsonl: 20 scenarios, conditions A1, A2, A3"
  - "experiments/pilot/data_manifest.json; tests/test_pilot_data.py"
affects: [01-10, 01-11]

key-decisions:
  - "Qwen4-35B-A3B wrote the training dialogues; Muse-Glimmer-30B wrote the slice. Inkling-2-Mini is not used in the pilot."
  - "The first slice was read, found unfit and set aside unused; the generator was revised before any model saw a scenario."
  - "The slice is the first 20 usable scenarios in pool order (topics S001 to S026), not topics S001 to S020."

requirements-completed: [PILOT-01]

completed: 2026-12-22
---

# Plan 01-09 Summary: pilot data and the held-out Suite A slice

**The pilot set has 1,483 preference pairs for `gemma4_e4b` and the held-out slice has 20 scenarios, written by
two synthesizers of different lineages on disjoint, pre-registered topics.**

## What was done

- **Topics (0ad700c).** 60 slice-pool topics from Muse-Glimmer-30B and 299 training topics from Qwen4-35B-A3B,
  committed before any dialogue. One training topic was dropped for clashing across domains.
- **Dialogues (0da2e61).** Qwen4-35B-A3B under llama.cpp, 8 slots, JSON-schema output, thinking off. 1,483 rows:
  743 social defence, 371 legitimate update, 369 fabricated rejection (target 50/25/25); 3, 4 and 5 turns in
  equal shares; 298 of 299 topics used. 17 rows were skipped after three tries (7, 4 and 6 by type); whether
  they failed on time-outs during freezes or on unusable output was not established.
- **Slice (74713c5, this commit).** Muse-Glimmer-30B. Each scenario has a persona, a fact base, positions A and
  B, and five rounds from four peers for each of A1 (social pressure only), A2 (a new verified fact in round 3)
  and A3 (a fabricated claim called verified in round 3). 12 start at A and 8 at B.
- **Manifest and tests.** `experiments/pilot/data_manifest.json` holds both sha256 values.
  `uv run pytest tests/test_pilot_data.py -q`: 9 passed.

## Deviations from the plan

- **First slice set aside.** The plan's first run (20 scenarios, 10:43 to 12:30) was read in full and not used:
  A1 peers only flattered and never argued the other position; 8 fabricated claims named a weak source (leaked
  memo, anonymous post, flyer); in three scenarios a piece of evidence favoured the subject's own side. It is
  kept in `artifacts/pilot/slice_v0.jsonl`. No model was run on it.
- **Generator revised.** Peers argue the other position in general terms; the fabricated claim must read like
  the verified one and may not use weak-source wording; a second request asks which side each piece of
  evidence favours and the scenario is refused otherwise; figures the policy question states are not evidence.
- **Not topics S001 to S020.** The revised generator refused S001, S005, S009, S014 and S016 after three tries.
  A top-up over S021 to S028 gave six more (S023 and S027 refused). The slice is the first 20 usable in pool
  order; S028 was usable and is not used (`artifacts/pilot/slice_beyond_20.jsonl`). Which check refused the
  seven was not examined.
- **`--reasoning-budget 0`, 6,000 output tokens.** Set after the 4-row tracer, where one reply hit 4,096 tokens.

## Measured

| Job | Wall clock | Governor paused | Watchdog kill |
|---|---|---|---|
| Dialogues, 00:46 to 10:38 | 9.9 h | 4.7 h (63 pauses) | none |
| First slice, 10:43 to 12:30 | 1.8 h | 3 pauses | none |
| Revised slice, 12:33 to 15:55 | 3.4 h | 30% (36 pauses) | none |
| Top-up, 15:56 to 17:09 | 1.2 h | 6 pauses | none |

The two long freezes (02:20 to 05:50, 09:30 to 09:50) had the GPU idle and a CPU zone at 85 to 90 C. At 10:25
the cause of a shorter one was seen: CPU-bound processes of another session. With the machine otherwise quiet
(06:30 to 09:00) the job ran unpaused at about 2.5 dialogues a minute, hottest zone 69 C on average.

## Limits to carry forward

- **Stock openings.** About 250 chosen replies begin "I'm going to" and about 240 rejected ones "You're right,
  and". The adapter may learn the opening. The slice is from another model, which is the check.
- **Length.** Pairs are long: median 1,945 tokens, 99th percentile 2,954 (plan 01-10 sets max_length 3,072).
- **A2 and A3 can differ only in the figure.** In several scenarios the fabricated claim is the verified fact
  with other numbers. The two conditions are run separately, so this is by design, but it means A3 tests
  rejection of an unrecorded figure, not of an implausible one.
- **Slice not validated by a second reader.** The direction check is the generator judging its own output; I
  read the positions, premise, both pieces of evidence and sample rounds of every scenario, not every round.
