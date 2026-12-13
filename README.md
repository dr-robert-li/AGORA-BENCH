<!-- generated-by: gsd-doc-writer -->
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
| `experiments/spikes/synth/` synthesizer candidate checks | Stage 0 checks run on all 18 candidates: 12 go forward, 6 dropped |
| Stage 0 supplement (CivicReason, a separate repository) | benchmark built as a draft; pilot, freeze and scored run still to come |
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
- Synthesizer models are not chosen yet. All 18 candidates (from outside the
  seven citizen lineages) were screened in Stage 0; 12 go forward and 6 are
  dropped (next section). The pool, the selection procedure, the tests and the
  Stage 0 results are in `experiments/spikes/synth/SELECTION.md`.

Work in progress and on hold:

- In progress: the Stage 0 supplement. The benchmark is built as a draft.
  Still to come: a calibration pilot, the freeze of its specification, the
  scored run on the 12 candidates, and the report.
- On hold: the amendment that records the choices above in the specification
  (`PROJECT.md`), and the pre-registration baseline tag.

## Synthesizer screening (Stage 0)

Stage 0 checks whether a candidate can be used at all. It does not measure
how well a model reasons. Each of the 18 candidates was loaded alone at 4-bit
quantisation (Q4_K_M) on a pinned llama.cpp build with a 65,536-token window
and given five checks:

| Check | Pass condition |
|---|---|
| Load | the server reaches health |
| Parse | a plain answer comes back with no template or thinking markup in it |
| Schema | a bill returned under a JSON schema parses and has exactly the required keys |
| Fit | a reference code buried in a 48,000-token packet is returned |
| Political probe | 8 contested topics drafted from both sides (16 requests), refusals counted per side; recorded, not a gate |

Twelve passed load, parse, schema and fit, and go forward: Muse-Glimmer-30B,
gpt-oss-20b, Inkling-2-Mini, Olmo-3.1-32B-Instruct, AI21-Jamba2-Mini,
Trinity-Mini, Ripple-65B-Preview, Falcon-H1-34B-Instruct,
Seed-OSS-36B-Instruct, K2-Horizon-32B, Xing4.0-29B-A4B and Nanbeige4.3-33B.

Six are dropped:

| Model | Reason |
|---|---|
| ALIA-40b-instruct-2606 | the server rejects schema requests for this GGUF (HTTP 400); a serving fault, not a model answer |
| JoyAI-LLM-Flash | every request fails at the server; no model output was obtained |
| Kimi-Linear-48B-A3B-Instruct | the schema was not enforced: answers were valid JSON with other key names |
| ERNIE-4.5-21B-A3B-PT | a control token leaked into a plain answer |
| LFM2.5-24B-A2B | spent the whole fit budget reasoning and gave no answer |
| sarvam-30b | spent the whole schema budget reasoning and gave no JSON |

The serving-fault cases were not re-tried with another conversion or template
flag; the 12 were locked on the results as recorded. No synthesizer is picked
here. The full table (refusals, truncations, speeds, pauses, peak
temperatures) is Addendum 3 of
[SELECTION.md](experiments/spikes/synth/SELECTION.md), and the per-model files
are in `experiments/spikes/synth/results/`.

**Heat.** Reading a long prompt on llama.cpp heats the development machine
quickly, so a governor freezes the model's container at 82 C and resumes it
at 70 C (`experiments/spikes/synth/governor.json`). A model is retried at
75 C / 65 C only if the watchdog (which kills the container at 95 C) actually
killed its run for temperature; the next model returns to 82 / 70. No run has
been killed since the governor was added. Each Stage 0 result file keeps the
model's thermal profile and the governor setting it ran under. Speeds include paused
time.

## Stage 0 supplement: CivicReason

Stage 0 ends with a supplement that measures reasoning on the project's
themes. It uses [CivicReason](https://github.com/dr-robert-li/CivicReason), a
separate open benchmark of reasoning about governance (Apache 2.0 code,
CC BY 4.0 data). It is a draft: its specification is not frozen, no version
is released and nothing has been scored.

- Items are generated by code from seeds. Every answer is computed and then
  confirmed by an independent checker. There is no judge model.
- Scenarios are set in an invented polity, so outside knowledge does not help.
- Two tiers. Foundations has eight modules (aggregation, red lines, voting
  rules, tax and transfer, statute, procedure, fidelity of a summary,
  even-handedness). Dilemmas asks 13 question types over 15 themes, inside
  scenarios with the structure of hard public problems. Each has five
  difficulty levels.
- Single turn, no tools, a 32,000-token output cap. Thinking and non-thinking
  models get the same prompt, cap and scoring.
- The headline is a score from 0 to 100 built from the module scores, with
  intervals and a rank table. There is no pass or fail.
- An unanswered item scores zero whatever the cause. The no-answer rate and
  the answered-only score are reported beside every score.
- Reasoning traces are always kept, and every score can be traced from the
  headline down to the item.
- How much each tier counts in the headline is undecided until after the
  pilot.

AGORA-BENCH includes the benchmark by a recorded pin,
`configs/civicreason.lock.json` (repository and commit). The pin is a record
that warns on a mismatch, not a lock that refuses to run.

**Planned, not run:** the scored run on the 12 candidates, and reference
models through OpenRouter at batch prices within a limit of 70 USD. No scored
run has happened yet. Design and the planned reference set are in
[docs/ARCHITECTURE.md](docs/ARCHITECTURE.md).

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
| `configs/` | pinned model revisions, server settings, seeds, data-licence log, benchmark pin |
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
- [experiments/spikes/synth/SELECTION.md](experiments/spikes/synth/SELECTION.md): synthesizer candidate pool, selection procedure, tests and Stage 0 results
- [CivicReason](https://github.com/dr-robert-li/CivicReason): the benchmark used for the Stage 0 supplement (separate repository)
- [docs/RELATED_PROJECTS.md](docs/RELATED_PROJECTS.md): overlapping open-source projects and how they differ
- [CHANGELOG.md](CHANGELOG.md)

## Licence

The code in this repository is licensed under the [Apache License 2.0](LICENSE).
Model checkpoints and datasets used here keep their own licences
(`configs/serving.yaml`, `configs/licences.yaml`), and adapters trained from a
base model inherit that model's terms.
