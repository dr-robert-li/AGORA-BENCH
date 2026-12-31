# Phase 1: what is left

Written 2026-12-20. Phase 1 here is the phase before the spec's Phase 1 (the user's "Phase 0"). Status is
`open`, `running`, `done` or `needs the user`. Update the status in the commit that changes it.

Settled already: seven citizen families locked, default base and pilot family `gemma4_e4b`, fallback `qwen35_9b`
(2026-12-12); three synthesizers and the lineage rule (SELECTION.md Addenda 7 and 8); D-10 accepted as a
registered deviation (2026-12-11); SPIKE-02 verdict practical.

## A. Close plan 01-12 (CivicReason as the Stage 0 supplement)

| # | Task | Status |
|---|---|---|
| A1 | Level 5 screen of Inkling-2-Mini on its pinned local file | done: 64.6, and 64.3 on a second sampling seed (hosted 81.6); SELECTION.md Addenda 9 and 10 |
| A2 | Record the local Inkling score in SELECTION.md and the result files; if it changes the order of the three, tell the user | done; Inkling is now third. Second seed shows it is not chance; the three stay as they are (user ruling 2026-12-20) |
| A3 | Ruling: plan 01-12 closes on the level 5 screen. Its Task 4 (freeze as 1.0) and Task 5 (full scored run on 12) are not done as written; CivicReason's freeze and full run continue on its own roadmap | done: closes on the level 5 screen (user ruling 2026-12-21) |
| A4 | Short results note: the screen's table, what it does and does not show, the departures from the plan | done: experiments/spikes/synth/LEVEL5_SCREEN.md |
| A5 | 01-12-SUMMARY.md; plan counts in STATE.md and ROADMAP.md corrected (they are stale) | done |
| A6 | Local Inkling scores on the CivicReason leaderboard | not needed: the hosted score stays there, no change to CivicReason (user ruling 2026-12-21) |

## B. Plan 01-08: pins, spec amendment, pre-registration tag (SETUP-01, SETUP-02)

| # | Task | Status |
|---|---|---|
| B1 | Revise 01-08-PLAN.md: seven families, not three; synthesizers chosen by SELECTION.md, one per lineage; Task 1's decision is already taken | done |
| B2 | Pin the seven citizen checkpoints: revision, tokenizer version, weight-file hashes (`configs/models.lock.yaml`), with a verify script and a test. Fold in or point to `configs/synthesizers.yaml` | done: `configs/models.lock.yaml` (110 files, weights checked against the Hub), `scripts/pin_models.py`, `verify_pins` covers both lock files, `tests/test_models_lock.py` |
| B3 | Run estimate (`run_estimate.json`): GPU-hours per run from the SPIKE-01 figures of the default base, assumptions written down | done: 40.57 GPU-hours for a seven-family run at guild size 60 (34.27 to 53.16 over sizes 30 to 120); default base alone 19.51; provisional GB10 figures |
| B4 | Rewrite SETUP-01 in REQUIREMENTS.md to the decisions (it still names Llama, Qwen-2.5/3 and three families) | done (the checkbox is ticked at B8) |
| B5 | Amend the spec once: families and default base, Llama dropped, D-20 soup grid, the D-10 deviation, the SPIKE-02 verdict, synthesizers and the lineage rule, 18-quarter warm start, compute | done (7c4c6ca, review edits b62bc6f, cc1d1ac, a42dd0f: Suite E subset 140, hardware options table) |
| B6 | Review of the amendment before the tag | done: approved by the user 2026-12-21 |
| B7 | Tag the amended commit `prereg-baseline`; test that flags later unregistered drift | done: annotated tag at aa6e89a (local; pushing it is the user's call), `tests/test_prereg_tag.py` |
| B8 | Mark requirements: SETUP-01, SETUP-02, SPIKE-01, SPIKE-02, SPIKE-03 (with its deviation), ROUT-01 | done |

## C. Plan 01-09: pilot data (PILOT-01)

| # | Task | Status |
|---|---|---|
| C1 | Ruling: which synthesizer writes the training dialogues and which writes the held-out slice (two different lineages, D-04). The plan was written for Qwen3.8 27B and Gemma 4 26B, which are not among the three | done: Qwen4-35B-A3B writes the training dialogues, Muse-Glimmer-30B the held-out slice, Inkling-2-Mini not used in the pilot (user ruling 2026-12-21) |
| C2 | Topic registry, committed before generation; training topics disjoint from slice topics | done |
| C3 | Generate 1,000 to 2,000 preference pairs for `gemma4_e4b` (resumable, detached) | done |
| C4 | Generate the 20-scenario Suite A slice with the other synthesizer | done |
| C5 | Manifest with sha256 of both sets; tests | done |

## D. Plan 01-10: pilot adapter (PILOT-02)

| # | Task | Status |
|---|---|---|
| D1 | Pilot config (DPO, beta 0.1, r=32, alpha=64, attention and MLP projections) | done |
| D2 | Train one Tier-1 adapter on `gemma4_e4b` (detached, thermal rules apply) | done |
| D3 | Adapter manifest and test | done |

## E. Plan 01-11: pilot evaluation and decision (PILOT-03, PILOT-04)

| # | Task | Status |
|---|---|---|
| E1 | Commit the threshold file before any run: GO at a 20% relative fall in DCR_social; uninformative if base DCR_social is under 0.25 (D-19); one revision allowed (D-03) | done: `threshold.json` (first measurement, DCR), then `threshold_2.json` (amendment 2, FCAR), each committed alone |
| E2 | Minimal Suite A runner: DCR_social, EUR_evidence, FECR, base against adapter | done: `eval_harness/suite_a.py`, with the acceptance question of amendment 2 |
| E3 | Run on the 20-scenario slice | done: UNINFORMATIVE on DCR, then NO-GO on FCAR on 20 fresh scenarios (2026-12-23), then GO with the revised adapter on 20 more (2026-12-29) |
| E4 | PILOT-04: the FP8 against fp32 logit comparison repeated on the trained adapter | first run 2026-12-29 failed its rule, input lacked `<bos>` (`logit_check_no_bos.json`); repeat fails too, base alike (`logit_check.json`); BF16 passes, served equals trained; ruled 2026-12-30: BF16 for all seven families; all seven load tested at 10 slots, 43.05 GPU-hours per run (2026-12-31) |
| E5 | GO or NO-GO on record. NO-GO blocks Phase 2 until the recipe is revised | done: NO-GO, one D-03 revision, GO 2026-12-29 (`experiments/pilot/DECISION.md`) |

## F. Close the phase

| # | Task | Status |
|---|---|---|
| F1 | Check the five success criteria of ROADMAP.md against what is in the repository | first pass 2026-12-29: evidence found for all five, 239 router tests and 64 others pass, 1 skipped (needs a running server); the formal check is F3 |
| F2 | Licence log: a status for each of the four data sources (criterion 5 asks for a status, not a confirmation) | done 2026-12-29: all four sources have a status, all `open` (no terms read by a named person yet) |
| F3 | Phase verification, summaries for 01-09 to 01-11, STATE.md and ROADMAP.md | done 2026-12-31: 5 of 5 criteria, 19 of 19 requirements, no blocking gap (`01-VERIFICATION.md`); GO confirmed by the user, plan 01-12 rules closed (one handed to CivicReason) |
| F4 | Merge `gsd/phase-01-de-risking-spikes-and-setup` into main | approved by the user and merged 2026-12-31 |

## Order

Groups A and B are done and the tag exists. C3, C4, D2 and E3 use the GPU one at a time, in that order.
