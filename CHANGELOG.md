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
- Candidate comparison under a pre-registered rubric, extended from 4 to 14
  base models; 13 pass, `rnj15_8b` fails (not loadable by the pinned stack).
- Serving 500 distinct rank-4 adapters in one run: measured, practical.
- DPO LoRA smoke training.
- Persona-fidelity baseline probe with pre-registration, an addendum for a
  space-then-letter reading, and a hash-chained per-answer log.
- README, architecture (with diagrams) and usage documentation, this changelog.
- Apache-2.0 licence for the repository's code.
- Related-projects page describing overlapping open-source tools.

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

### Known issues
- The Tier-1 plus Tier-2 adapter-composition equivalence check is negative on
  all three variants under FP8 serving; two tests assert it and stay red until
  a ruling is made.
- All throughput figures are provisional single runs on one development machine.
