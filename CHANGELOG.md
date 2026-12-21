# Changelog

The format follows [Keep a Changelog](https://keepachangelog.com/en/1.1.0/).
There are no releases yet; the project is in Phase 1 of 6.

## [Unreleased]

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
  top-three rule, to be recorded in the specification amendment). Default
  base and pilot model: Gemma 4 E4B; fallback: Qwen3.5-9B.
- The adapter-composition equivalence result under FP8 serving is accepted as
  close enough, as a registered deviation conditional on PILOT-04.
- Synthesizers come from outside the seven citizen lineages, 20B to 70B,
  tested at 4-bit quantisation on llama.cpp. They are picked from test
  results; none is picked yet.
- Twelve synthesizer candidates go forward and six are dropped
  (`SELECTION.md` Addendum 4). No synthesizer is picked yet.
- Governor rule: pause 82 C, resume 70 C; 75 C / 65 C only to retry a run the
  watchdog killed for temperature.
- Stage 0 ends with a supplement using CivicReason: generated items with
  computed, independently checked answers; no judge model; invented polity;
  two tiers (Foundations: eight modules; Dilemmas: 13 question types over 15
  themes); five difficulty levels; single turn, no tools, 32,000-token output
  cap; thinking and non-thinking models treated the same; a 0 to 100 headline
  with intervals and a rank table; no pass or fail.
- Unanswered items score zero; the no-answer rate and the answered-only score
  are reported beside every score. Reasoning traces are always kept and every
  score is traceable from headline to item.
- The benchmark pin is a record that warns on a mismatch, not a lock that
  refuses to run.
- Reference models are to be run through OpenRouter within a limit of 70 USD.

### Known issues
- The Tier-1 plus Tier-2 adapter-composition equivalence check is negative on
  all three variants under FP8 serving. The result file stays negative; the
  ruling is recorded beside it.
- The specification (`PROJECT.md`) does not yet reflect the decisions above;
  the amendment is pending.
- The synthesizer ranking tests need the executable-law schema and its
  checker, which are Phase 3 work.
- All throughput figures are provisional single runs on one development machine.
- CivicReason is a draft: its specification is not frozen, tier weighting is
  undecided until after the pilot, and no scored run has happened.
- The launcher `experiments/spikes/synth/civic_launch.py` is not yet written.
- The OpenRouter batch path has not completed a real batch.
