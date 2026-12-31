# AGORA-BENCH

[![License: Apache 2.0](https://img.shields.io/badge/license-Apache--2.0-blue.svg)](LICENSE)
[![Python 3.12](https://img.shields.io/badge/python-3.12-blue.svg)](pyproject.toml)
[![Status: pre-alpha](https://img.shields.io/badge/status-pre--alpha-orange.svg)](#status)
[![Phase 1 of 6 complete](https://img.shields.io/badge/phase-1%20of%206%20complete-yellow.svg)](#status)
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

**Phase 1 of 6 (de-risking spikes) is complete. Nothing here is a result on
H1 to H5.**
Numbers in the repository are spike measurements on one development machine and
are marked provisional in their files.

| Part | State |
|---|---|
| `router/` anti-capture router and toy Scenario 2 | first version, tested |
| `experiments/spikes/serving/` multi-adapter serving benchmarks | spike code |
| `experiments/spikes/persona/` persona-fidelity baseline probe | spike code |
| `experiments/spikes/synth/` synthesizer selection | Stage 0 checks on 18 candidates, then a level 5 screen on CivicReason; three synthesizers chosen and pinned |
| CivicReason (a separate repository) | used here at draft 0.3; it has moved on since, on its own roadmap |
| `configs/models.lock.yaml`, `configs/synthesizers.yaml` | seven citizen and three synthesizer checkpoints pinned by revision and file hash |
| `training/` DPO LoRA training | trained the three Tier-1 pilot adapters on Gemma 4 E4B |
| `eval_harness/` Suite A runner | first version, used for the pilot; Suites B to E not built yet |
| Population, personas, agents, runner packages | designed, not built yet |
| Simulator, guild engine, analysis | not built yet |

Choices made in Phase 1 (recorded, not results):

- Seven small open-weight model families passed the serving gates and the
  persona-fidelity floor and are kept as citizen models. The default base and
  pilot model is Gemma 4 E4B, with Qwen3.5-9B as the fallback.
- The adapter-composition equivalence check came out negative under FP8
  serving. Repeated on the trained pilot adapter it failed again under FP8 and
  passed under BF16, so all seven families are served in BF16.
- Three synthesizers are chosen, one per lineage and none sharing a lineage
  with a citizen model: Qwen4-35B-A3B, Muse-Glimmer-30B and Inkling-2-Mini.
  The pool, the procedure and the results are in
  `experiments/spikes/synth/SELECTION.md`.
- The specification (`PROJECT.md`) is tagged `prereg-baseline` (2026-12-21) and
  has been amended four times since; the version in force is
  `prereg-amendment-5` (2026-12-31). Later changes are registered deviations.
- The warm start of the router is 18 scripted quarters, not 4: the toy
  Scenario 2 failed its pre-registered test with 4 and passed with 18.

The Tier-1 pilot (one adapter on Gemma 4 E4B, a held-out slice, a rule
committed before the run) ended in GO on 2026-12-29
(`experiments/pilot/DECISION.md`). All seven families are load tested in BF16:
43.05 GPU-hours per seven-family run on one GB10 (provisional). Next is Phase 2,
the training data and adapters for all seven families.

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
in Stage 0. The full table (refusals, truncations, speeds, pauses, peak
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
CC BY 4.0 data). Items are generated by code from seeds, every answer is
computed and confirmed by an independent checker, and there is no judge
model. Its design is described in its own repository, which is the reference.
The runs recorded here used its draft 0.3; later drafts change the questions, so
their scores do not compare with these.

AGORA-BENCH includes the benchmark by a recorded pin,
`configs/civicreason.lock.json` (repository and commit). The pin is a record
that warns on a mismatch, not a lock that refuses to run.

The supplement was run as a screen at level 5 only, one scenario per module
(42 scored questions). It was not the full scored run first planned.

| Synthesizer | Level 5 score | Run on |
|---|---:|---|
| `Qwen/Qwen4-35B-A3B` | 78.8 | pinned local file |
| `meta-models/Muse-Glimmer-30B` | 78.1 | pinned local file |
| `thinkingmachines/Inkling-2-Mini` | 64.6 (81.6 hosted) | pinned local file |

These three are the synthesizers. The screen separates them from the
candidates that scored 15 or under; it does not order the three, and nothing
above level 5 was run. The full table, what the screen does and does not
show, and the departures from the plan are in
[LEVEL5_SCREEN.md](experiments/spikes/synth/LEVEL5_SCREEN.md).

## Quick start

Requires Linux, Python 3.12 and [uv](https://docs.astral.sh/uv/).

```bash
uv sync                      # router dependencies only (numpy, pyyaml, pytest)
uv run pytest router -q      # router and toy-scenario tests, CPU only
uv run pytest -q             # all tests except the GPU one
```

Training and serving need a GPU, a pinned vLLM container and model checkpoints.
See [docs/USAGE.md](docs/USAGE.md).

## Layout

| Path | Contents |
|---|---|
| `PROJECT.md` | the authoritative specification, tagged `prereg-baseline` and at each amendment since; a later change is a registered deviation |
| `configs/` | pinned model revisions and file hashes, server settings, seeds, data-licence log, benchmark pin |
| `scripts/` | `pin_models.py`, which writes the citizen lock file; `backup_runs.sh`, which saves raw runs to a private dataset |
| `data_gen/` | generators of the pilot's training dialogues and debate scenarios |
| `eval_harness/` | Suite A runner and its scenarios |
| `router/` | router package and the pre-registered toy scenario (`router/toy/`) |
| `training/` | adapter training |
| `experiments/pilot/` | the Tier-1 pilot: thresholds, results, decision record, spec amendment drafts |
| `experiments/spikes/` | Phase 1 spikes and their tracked result files |
| `tests/` | tests for the spikes, the pilot and result files |
| `docs/` | architecture and usage |
| `.planning/` | roadmap, requirements, per-plan summaries, research reports |

## Pre-registration

Thresholds and rules are committed before the runs they judge, and are not
edited afterwards; a changed rule is a new, separately committed version (for
example `router/toy/SPEC.md` and `SPEC_v2.md`). A clean falsification counts as
a successful outcome.

The git tag `prereg-baseline` marks the specification after the Phase 1 spikes.
Each later amendment has its own tag, and its changes and reasons are in
[CHANGELOG.md](CHANGELOG.md). A test (`tests/test_prereg_tag.py`) fails if
`PROJECT.md` differs from the latest of these tags.

## Documentation

- [docs/ARCHITECTURE.md](docs/ARCHITECTURE.md): components and diagrams, population inputs and formats, records and audit logging
- [docs/USAGE.md](docs/USAGE.md): how to run what exists today
- [experiments/pilot/DECISION.md](experiments/pilot/DECISION.md): the Tier-1 pilot, from the first measurement to the GO
- [experiments/spikes/synth/SELECTION.md](experiments/spikes/synth/SELECTION.md): synthesizer candidate pool, selection procedure, tests and Stage 0 results
- [experiments/spikes/synth/LEVEL5_SCREEN.md](experiments/spikes/synth/LEVEL5_SCREEN.md): the level 5 screen that chose the three synthesizers
- [experiments/spikes/serving/HARDWARE_OPTIONS.md](experiments/spikes/serving/HARDWARE_OPTIONS.md): sources for the hardware options table in the specification
- [CivicReason](https://github.com/dr-robert-li/CivicReason): the benchmark used for the Stage 0 supplement (separate repository)
- [docs/RELATED_PROJECTS.md](docs/RELATED_PROJECTS.md): overlapping open-source projects and how they differ
- [CHANGELOG.md](CHANGELOG.md)

## Licence

The code in this repository is licensed under the [Apache License 2.0](LICENSE).
Model checkpoints and datasets used here keep their own licences
(`configs/serving.yaml`, `configs/licences.yaml`), and adapters trained from a
base model inherit that model's terms.
