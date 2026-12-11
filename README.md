# AGORA-BENCH

**Agentic Governance, Open Routing, and Anti-Sycophantic Deliberation.** A
pre-registered research benchmark, and the engineering stack that runs it, for
testing whether an agentic direct representative democracy can outperform an
LLM-proxy council and naive multi-agent debate in a closed-loop synthetic city.

The stack is being built so its parts can be used on their own: a synthetic
population, persona agents on open-weight models with LoRA adapters, a
persona-fidelity benchmark, a society simulation and a governance layer. See
[docs/ARCHITECTURE.md](docs/ARCHITECTURE.md).

## Status

**Phase 1 of 6 (de-risking spikes), in progress. Nothing here is a result.**
Numbers in the repository are spike measurements on one development machine and
are marked provisional in their files.

| Part | State |
|---|---|
| `router/` anti-capture router and toy Scenario 2 | first version, tested |
| `experiments/spikes/serving/` multi-adapter serving benchmarks | spike code |
| `experiments/spikes/persona/` persona-fidelity baseline probe | spike code |
| `training/` DPO LoRA training | 20-step smoke only |
| Simulator, guild engine, evaluation harness, analysis | not built yet |

Two tests fail on purpose at the moment: they assert an adapter-composition
equivalence check that came out negative and is awaiting a decision.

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

- [docs/ARCHITECTURE.md](docs/ARCHITECTURE.md): components, dependencies, records and audit logging
- [docs/USAGE.md](docs/USAGE.md): how to run what exists today
- [docs/RELATED_PROJECTS.md](docs/RELATED_PROJECTS.md): overlapping open-source projects and how they differ
- [CHANGELOG.md](CHANGELOG.md)

## Licence

The code in this repository is licensed under the [Apache License 2.0](LICENSE).
Model checkpoints and datasets used here keep their own licences
(`configs/serving.yaml`, `configs/licences.yaml`), and adapters trained from a
base model inherit that model's terms.
