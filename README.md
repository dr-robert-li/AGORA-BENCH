# AGORA-BENCH

[![License: Apache 2.0](https://img.shields.io/badge/license-Apache--2.0-blue.svg)](LICENSE)
[![Python 3.12](https://img.shields.io/badge/python-3.12-blue.svg)](pyproject.toml)
[![Status: pre-alpha](https://img.shields.io/badge/status-pre--alpha-orange.svg)](#status)
[![Phase 1 of 6](https://img.shields.io/badge/phase-1%20of%206-yellow.svg)](#status)
[![Pre-registered](https://img.shields.io/badge/research-pre--registered-brightgreen.svg)](#pre-registration)
[![Packaged with uv](https://img.shields.io/badge/packaging-uv-purple.svg)](https://docs.astral.sh/uv/)
[![Changelog](https://img.shields.io/badge/changelog-Keep%20a%20Changelog-lightgrey.svg)](CHANGELOG.md)

**Agentic Governance, Open Routing, and Anti-Sycophantic Deliberation.** A
pre-registered research benchmark, and the engineering stack that runs it, for
testing whether an agentic direct representative democracy can outperform an
LLM-proxy council and naive multi-agent debate in a closed-loop synthetic city.

The stack is being built as a toolkit whose parts can be used on their own
or recombined:

- **population**: synthetic people built from mixed real-world inputs (census
  tables, survey and polling data, customer data, study findings), authored as
  spreadsheets without code
- **personas and agents**: persona agents on small open-weight models with
  LoRA adapters; every model call goes to a hash-chained audit log
- **fidelity benchmark**: scores any model on how well it holds a persona
- **runner**: applies any number of policies, messages or products to a
  population in parallel
- **society simulation and governance**: a closed-loop city model, an
  anti-capture router and a deliberation protocol

AGORA-BENCH itself is one study assembled from these parts. The design, with
diagrams, is in [docs/ARCHITECTURE.md](docs/ARCHITECTURE.md). Most of it is
agreed design, not yet code; see Status.

## Status

**Phase 1 of 6 (de-risking spikes), in progress. Nothing here is a result.**
Numbers in the repository are spike measurements on one development machine and
are marked provisional in their files.

| Part | State |
|---|---|
| `router/` anti-capture router and toy Scenario 2 | first version, tested |
| `experiments/spikes/serving/` multi-adapter serving benchmarks | spike code |
| `experiments/spikes/persona/` persona-fidelity baseline probe | spike code |
| `experiments/spikes/synth/` synthesizer candidate checks | standalone checks written; first runs in progress |
| `training/` DPO LoRA training | 20-step smoke only |
| Population, personas, agents, runner packages | designed, not built yet |
| Simulator, guild engine, evaluation harness, analysis | not built yet |

Choices made so far in Phase 1 (recorded, not results):

- Seven small open-weight model families passed the serving gates and the
  persona-fidelity floor and are kept as citizen models. The default base and
  pilot model is Gemma 4 E4B, with Qwen3.5-9B as the fallback.
- The adapter-composition equivalence check came out negative under FP8
  serving. It was accepted as close enough as a registered deviation, on
  condition that the check is repeated on the trained pilot adapter.
- Synthesizer models are not chosen yet. The candidate pool (18 models from
  outside the seven citizen lineages), the selection procedure and the tests
  are fixed in `experiments/spikes/synth/SELECTION.md`.

## Quick start

Requires Linux, Python 3.12 and [uv](https://docs.astral.sh/uv/).

```bash
uv sync                      # router dependencies only (numpy, pyyaml, pytest)
uv run pytest router -q      # router and toy-scenario tests, CPU only
uv run pytest -q             # everything that runs without a GPU
```

Training and serving need a GPU, a pinned vLLM container and model checkpoints.
See [docs/USAGE.md](docs/USAGE.md).

## Layout

| Path | Contents |
|---|---|
| `PROJECT.md` | the authoritative specification (pre-registration baseline; do not edit) |
| `configs/` | pinned model revisions, server settings, seeds, data-licence log |
| `router/` | router package and the pre-registered toy scenario (`router/toy/`) |
| `training/` | adapter training |
| `experiments/spikes/` | Phase 1 spikes and their tracked result files |
| `tests/` | tests for the spikes and result files |
| `docs/` | architecture and usage |
| `.planning/` | roadmap, requirements, per-plan summaries, research reports |

## Pre-registration

Thresholds and rules are committed before the runs they judge, and are not
edited afterwards; a changed rule is a new, separately committed version (for
example `router/toy/SPEC.md` and `SPEC_v2.md`). A clean falsification counts as
a successful outcome.

## Documentation

- [docs/ARCHITECTURE.md](docs/ARCHITECTURE.md): components and diagrams, population inputs and formats, records and audit logging
- [docs/USAGE.md](docs/USAGE.md): how to run what exists today
- [experiments/spikes/synth/SELECTION.md](experiments/spikes/synth/SELECTION.md): synthesizer candidate pool, selection procedure and tests
- [docs/RELATED_PROJECTS.md](docs/RELATED_PROJECTS.md): overlapping open-source projects and how they differ
- [CHANGELOG.md](CHANGELOG.md)

## Licence

The code in this repository is licensed under the [Apache License 2.0](LICENSE).
Model checkpoints and datasets used here keep their own licences
(`configs/serving.yaml`, `configs/licences.yaml`), and adapters trained from a
base model inherit that model's terms.
