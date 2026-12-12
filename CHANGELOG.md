# Changelog

The format follows [Keep a Changelog](https://keepachangelog.com/en/1.1.0/).
There are no releases yet; the project is in Phase 1 of 6.

## [Unreleased]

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

### Known issues
- The Tier-1 plus Tier-2 adapter-composition equivalence check is negative on
  all three variants under FP8 serving. The result file stays negative; the
  ruling is recorded beside it.
- The specification (`PROJECT.md`) does not yet reflect the decisions above;
  the amendment is pending.
- The synthesizer ranking tests need the executable-law schema and its
  checker, which are Phase 3 work.
- All throughput figures are provisional single runs on one development machine.
