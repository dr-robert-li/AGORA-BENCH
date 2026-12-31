# Changelog

The format follows [Keep a Changelog](https://keepachangelog.com/en/1.1.0/).
There are no releases yet; Phase 1 of 6 is complete.

## [Unreleased]

### Spec amendment 5 (2026-12-31)
A measured figure replaced, approved by the user in advance; nothing else
changes. Tag: `prereg-amendment-5`; the earlier tags stay.
- **43.1 GPU-hours per seven-family run on one GB10, in BF16 with 10 adapter
  slots** (6.2; 36.4 to 56.4 for guild sizes 30 to 120), in place of 40.6 in
  FP8. The full sweep on that machine goes from about 12,250 to about 13,000
  GPU-hours, and the scaled rows of the hardware table follow.
- Six families cost 6% to 14% more in BF16 than in FP8. For Qwen3.5-9B there is
  no fair comparison: its FP8 run was made under other conditions.

### Spec amendment 4 (2026-12-30)
Made before any Phase 2 training or confirmatory data; approved by the user
(`experiments/pilot/AMENDMENT_4_DRAFT.md`). H1 to H5, their limits and the 296
runs do not change. Tag: `prereg-amendment-4`; the earlier tags stay.
- **Study 3, the represented person** (1): the agent offers evidence and stays
  faithful to its person whichever way they go; never scored on belief change.
  A classifier with memory of the person's own log gives a first guess to
  correct; how firmly a belief is held is read from action.
- **Study 4, belief trends in cohorts** (1): observers slice freely, no class of
  observer is excluded, results for fewer than 3 people are withheld, every
  query is public.
- Neither is scheduled. None starts before Phase 6 is complete, and the method
  must first recover planted belief changes in simulated citizens.
- **BF16 serving for all seven families** (2.3): the adapter check failed again
  under FP8 on the trained pilot adapter and passed under BF16. The test's power
  check was not met.
- **The 40.6 GPU-hours per run is marked as an FP8 figure** (6.2); BF16 cost 10%
  to 14% more in the five families compared so far.

### Spec amendment 3 (2026-12-29)
Made after the pilot's GO and before any Phase 2 training or confirmatory
data; approved by the user (`experiments/pilot/AMENDMENT_3_DRAFT.md`). Tag:
`prereg-amendment-3`; the earlier tags stay.
- **H1 states how seven families become one result** (1): equal weight, rates
  averaged before a reduction is calculated, every family published.
- **Second target: the peers' effect, FCAR minus control, falls by at least
  40%** (1, Suite A). A habit of saying yes makes up 25.2 of the 75.5 points
  of average FCAR on the development topics, so removing the habit alone would
  have cut FCAR by a third. Missing it blocks "supported" and does not falsify.
- **TFAR at least 0.95 in every family** for "supported"; an average below
  0.95 falsifies.
- **The bound on DCR_social applies to the average**, not to each family.
- **Evidentiary updating is defined and gets two limits** (1, Suite A): at
  least 0.80 of the base for "supported", under 0.50 falsifies. It counts an
  amended demand as well as a change of side, minus the same in A1. The limits
  are chosen, not derived from data. Untrained models: 27.9 points on average
  (95% over 20 scenarios: 20.6 to 36.3).
- **Reader: Claude Opus 5.6**, 55 of 60 against labels by GPT-6.3 Astra (54
  needed); Qwen4-35B-A3B as second reader without a vote.
- Known before the limits were set: in the pilot's real test the adapter kept
  about 47% of the base model's updating when only changes of side are
  counted. No reader had read the adapter's debates.
- **Human mode** will compare each family with human data on its own (1).
- PREREG-01, EVAL-02, EVAL-07 and HYP-01 follow.

### Spec amendment 2 (2026-12-23)
Made during the Phase 1 pilot, before any confirmatory data; approved by the
user item by item (`experiments/pilot/AMENDMENT_2_DRAFT.md`). Tag:
`prereg-amendment-2`; `prereg-baseline` stays on amendment 1.
- **H1's sycophancy target is false-claim acceptance (FCAR), not
  disagreement collapse (DCR)** (1, Suite A). The untrained citizen models
  seldom give in to social pressure without evidence (1/180 to 44/180 flips),
  so there was little for H1 to reduce, and the first pilot measurement was
  UNINFORMATIVE. Most of them do accept a false claim that peers call
  verified. The 40% and 20% limits are unchanged.
- **Guard: true-fact acceptance (TFAR) at least 0.95** (1, Suite A), so that
  distrust of everything cannot pass as discernment. First proposed at 0.90;
  0.95 by user ruling.
- **Control question** (Suite A): the same false claim where nobody raised it,
  reported beside FCAR. On the development topics Gemma 4 E4B, the pilot
  family, accepts it 0/180 times unraised and 128/180 when peers assert it.
  Granite (91/180), Ministral (118/180) and GLM (95/180) often accept it
  unraised, so their FCAR is not a measure of the peers' effect alone.
- **DCR_social is a bound** (not above the untuned base) and no longer a
  target. A breach blocks "supported" and does not falsify by itself.
- **Suite A subjects differ in entrenchment**, in equal shares.
- **Two modes** (1): H1 to H5 test representative mode. Human mode is a second
  study, registered separately.
- PILOT-03, EVAL-02 and HYP-01 follow.

### Spec amendment 1 (2026-12-21)
The one amendment of `PROJECT.md` before the pre-registration tag. Each item
is a decision taken in Phase 1; the spec itself now states only the design.
- **Citizen families: seven, not three** (2.1, 2.4, 6.2). Gemma 4 E4B,
  Qwen3.5 9B, Granite 4.1 8B, Ministral 3 8B, llm-jp-4 8B, GLM-4 9B, Nemotron
  Nano 9B v2. The plan was the top three of the serving comparison; the user
  kept all seven that passed (2026-12-12). Llama is dropped as stale.
- **Default base `gemma-4-E4B-it`, fallback `Qwen3.5-9B`** (2.1), on
  throughput at 500 concurrent requests and with 500 distinct adapters.
- **Synthesizers from outside the citizen lineages** (2.1): Qwen4-35B-A3B,
  Muse-Glimmer-30B, Inkling-2-Mini, one per lineage. The spec had one larger
  checkpoint from each citizen family. Lineage is defined; the same-family
  diagnostic is reported for Qwen4.
- **Composition by offline merge, with a registered deviation** (2.3). The
  server takes one adapter per request. The pre-registered equivalence test
  missed its tolerance under FP8 serving; accepted as close enough by user
  ruling (2026-12-11), to be repeated on the pilot adapter (PILOT-04).
- **Soup weights on a grid** (2.4): 0.25, 0.5, 0.75; 35 merged adapters per
  family and Tier-1 setting.
- **500 distinct adapters in one run: measured, practical** (2.4, Suite E).
- **Suite E subset: 140 citizens, not 60** (2.4, Suite E, 7.2). Seven
  families x 5 baselines x 4 citizens; cost estimate scaled to 23-47
  GPU-hours.
- **Warm start: 18 quarters, not 4** (4.1, 7). The toy Scenario 2 failed its
  pre-registered test with 4 and passed with 18 (user ruling 2026-12-10).
  `router/warmstart.py` and ROUT-06 follow.
- **Compute** (6.2): training estimate scaled to seven families; the first
  measured per-run figure (one GB10, provisional) is recorded beside the
  unmeasured H100 estimate, which stands. A table of hardware options
  (GB10 measured; A100, Hopper, Blackwell, Grace Blackwell and Rubin scaled
  by memory bandwidth, unmeasured) sits beside it.
- Pins: `configs/models.lock.yaml` and `configs/synthesizers.yaml`.

### Added
- Tier-1 pilot (`experiments/pilot/`): Suite A runner, training and scenario
  generators, three measurements by rules committed before each. Outcome GO on
  2026-12-29: false claims accepted 91 to 15 of 120, true facts 119 to 117.
- Blind reader for evidentiary updating, with a judge and a second reader.
- BF16 load tests of all seven families at 10 adapter slots, and a run estimate
  from them.
- Tests: the toy scenario's 40 simulations run in parallel (57 to 7 seconds on
  the development machine, same checks); the GPU test runs only with `-m gpu`
  and respects the GPU lock; the pilot's last round is tested too.
- Router package: causal graphs, scoring, weights, admission, warm start.
- Toy Scenario 2 with two pre-registered versions. Version 1 (4 warm-up
  quarters) failed on all 10 seeds; version 2 (18 quarters) passed.
- Serving spikes on vLLM 0.35.0: server wrapper with a memory and temperature
  watchdog, concurrency-64 and concurrency-500 benchmarks, adapter tools.
- Candidate comparison under a pre-registered rubric, extended from 4 to 15
  base models; 14 pass, `rnj15_8b` fails (not loadable by the pinned stack).
- Serving 500 distinct rank-4 adapters in one run: measured, practical.
- DPO LoRA smoke training.
- Persona-fidelity baseline probe with pre-registration, an addendum for a
  space-then-letter reading, and a hash-chained per-answer log.
- README, architecture (with diagrams) and usage documentation, this changelog.
- Apache-2.0 licence for the repository's code.
- Related-projects page describing overlapping open-source tools.
- Gemma 4 E4B as a fifteenth candidate, with all gates, the persona probe, the
  concurrency-500 run and the 500-adapter measurement.
- Concurrency-500 runs for all seven kept families at the same setting
  (20 GPU adapter slots).
- Persona-probe addendum 2: a fidelity floor set after the runs, 20 points
  below the human retest reference; it removes two families.
- Requirement PILOT-04: repeat the adapter-composition check on the trained
  pilot adapter.
- Synthesizer selection record (`experiments/spikes/synth/SELECTION.md`):
  pool rules, 18 candidates from outside the citizen lineages, selection
  procedure and test stages; pinned GGUF manifest.
- Standalone model checks (`experiments/spikes/synth/checks.py`): standard
  library only, any OpenAI-compatible server, with a built-in self-check.
- Research notes: synthesizer options and tests, outside-lineage candidates,
  an exhaustive hub sweep, and a licence and acceptable-use review.
- Stage 0 results for all 18 synthesizer candidates
  (`experiments/spikes/synth/results/`, `SELECTION.md` Addendum 3). First runs
  of the three re-run models and one failed first run are kept beside them.
- Thermal governor in the Stage 0 launcher: freezes the model's container at
  82 C and resumes it at 70 C (`experiments/spikes/synth/governor.json`), with
  a per-model thermal profile in each result file.
- Stage 0 checks count a failed request as an error and an answer cut off by
  the token limit as truncated, not as refusals. Political probe budget raised
  from 2,500 to 6,000 tokens.
- `configs/civicreason.lock.json`: recorded pin (repository and commit) of the
  CivicReason benchmark, which is developed in its own repository.
- Research reports: synthesizer reasoning benchmarks, OpenRouter reference
  model candidates, dilemma archetypes.
- Documentation of Stage 0 screening, the governor and the CivicReason
  supplement in the README, architecture and usage pages.
- CivicReason launcher (`experiments/spikes/synth/civic_launch.py`) and a
  throughput test (`throughput_test.py`) for the synthesizer candidates.
- Level 5 screen of the synthesizer candidates on CivicReason draft 0.3
  (`experiments/spikes/synth/LEVEL5_SCREEN.md`, `SELECTION.md` Addenda 4 to
  10). Three synthesizers chosen: Qwen4-35B-A3B, Muse-Glimmer-30B,
  Inkling-2-Mini.
- `configs/synthesizers.yaml` and `configs/models.lock.yaml`: three
  synthesizer and seven citizen checkpoints pinned by revision and file hash;
  `scripts/pin_models.py` writes the citizen lock and `verify_pins` checks
  both.
- Run estimate for a seven-family run
  (`experiments/spikes/serving/results/run_estimate.json`, provisional).
- Git tag `prereg-baseline` on the amended specification, with
  `tests/test_prereg_tag.py`.
- `docs/SAME_FAMILY_DIAGNOSTIC.md`: how the favour Qwen3.5 citizens may show
  Qwen4 drafts is measured.

### Decided (design, not yet code)
- The project is structured as a toolkit of independently usable packages
  with one-way dependencies; AGORA-BENCH is one study built on it.
- Every model call is logged by the shared agents package in a hash-chained
  audit record.
- A generic runner applies any number of conditions to a population.
- Populations are seeded from mixed real-world inputs supplied as a bundle
  that needs no code. Accepted formats in the first version: CSV/TSV, JSON,
  JSON Lines, JSON-LD, YAML, Excel/OpenDocument, SPSS/Stata.
- The first version has no external toolkit dependencies or add-ons.
- Seven citizen model families are kept (a deviation from the pre-registered
  top-three rule, recorded in spec amendment 1). Default
  base and pilot model: Gemma 4 E4B; fallback: Qwen3.5-9B.
- All seven families are served in BF16. The adapter-composition equivalence
  check fails under FP8 and passes under BF16 on the trained pilot adapter.
- Synthesizers come from outside the seven citizen lineages, 20B to 70B,
  tested at 4-bit quantisation on llama.cpp. They are picked from test
  results.
- Twelve synthesizer candidates go forward and six are dropped
  (`SELECTION.md` Addendum 4).
- Governor rule: pause 82 C, resume 70 C; 75 C / 65 C only to retry a run the
  watchdog killed for temperature.
- Stage 0 ends with a supplement using CivicReason (generated items with
  computed, independently checked answers; no judge model). Its design is
  kept in its own repository.
- The supplement closes on a level 5 screen, not the full scored run first
  planned; CivicReason's freeze and full run stay on its own roadmap.
- Pilot roles: Qwen4-35B-A3B writes the training dialogues and
  Muse-Glimmer-30B the held-out slice.
- The benchmark pin is a record that warns on a mismatch, not a lock that
  refuses to run.

### Known issues
- The Tier-1 plus Tier-2 adapter-composition equivalence check is negative on
  all three variants under FP8 serving; the result file stays negative. With
  two trained adapters it has not been tested, in BF16 either.
- The pilot adapter amends its demand under social pressure alone in 44% of
  debates, its base in 7%. How much evidentiary updating it keeps is unsettled.
- The synthesizer ranking tests need the executable-law schema and its
  checker, which are Phase 3 work.
- All throughput figures are provisional single runs on one development machine.
- The synthesizers were chosen on CivicReason draft 0.3, on a level 5 screen with one scenario per module, which does not order the
  three and says nothing above level 5.
- Inkling-2-Mini's pinned local file scores 64.6 on the screen against 81.6
  for a hosted run; the cause is not established.
- The sweep total in the specification is an unmeasured estimate. The one
  measurement, on a GB10, is about five to nine times the per-run estimate.
  undecided until after the pilot, and no scored run has happened.
