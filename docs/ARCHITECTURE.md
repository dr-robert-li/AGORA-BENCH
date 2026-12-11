# Architecture

This page describes two things and keeps them apart: what exists today, and the
target structure agreed on 2026-12-11. The target is a design decision, not yet
code; it is applied as Phases 2 to 4 are built.

## Today (Phase 1)

```
configs/                 pinned model revisions, server safety settings, seeds
router/                  graphs, scoring, weights, admission, warm start
router/toy/              pre-registered toy Scenario 2 (specs, params, results)
training/train_dpo.py    DPO LoRA training (TRL + PEFT)
experiments/spikes/
  serving/               vLLM server wrapper, benchmarks, adapter tools, equivalence check
  persona/               persona-fidelity baseline probe
tests/                   checks on spike code and tracked result files
```

- One model server at a time (a digest-pinned vLLM container, OpenAI-compatible
  API) is the only network service. Everything else is library code and scripts.
- `experiments/spikes/serving/server.py` is the only way the server is started.
  It applies the memory and temperature safety settings from `configs/serving.yaml`.
- Result files under `experiments/spikes/*/results/` are tracked; `artifacts/`
  (logs, adapters, raw benchmark output) is not.

## Target: a toolkit of independent parts

AGORA-BENCH becomes one study assembled from parts that can be installed and
used separately.

| Package | Does | Depends on |
|---|---|---|
| population | synthesises a population from any attribute schema plus marginals or microdata; a city is one bundle type | nothing |
| personas | turns a person record into a narrative, memory and stake vector | population |
| agents | runs a persona against any OpenAI-compatible endpoint, with or without adapters; writes the audit log | personas |
| training | builds adapters | nothing |
| fidelity benchmark | scores any model on persona fidelity | personas, agents |
| runner | applies any number of stimuli or conditions to a population in parallel | personas, agents |
| society simulation | world model and scenarios (optional: not every population needs one) | population, agents |
| governance | router and guild engine | society simulation |
| study (AGORA-BENCH) | arms, hypotheses, confirmatory runs, analysis | all of the above |

Rules:

- **One-way dependencies.** A package imports only packages above it in the
  table. Nothing imports the study layer.
- **Three shared records.** A persona record, a stimulus (question, policy,
  message, product) and a response record. Parts recombine through these.
- **Hidden ground truth stays out of the persona.** A citizen's hidden utility
  belongs to the benchmark and study layers. Personas work without it, and no
  agent ever sees it.
- **Libraries, not services.** The model server stays the only network service.
- **No external toolkit dependencies in the first version.** Population
  synthesis, personas, runner, fidelity measure and simulation are our own
  code; alternatives are described in [RELATED_PROJECTS.md](RELATED_PROJECTS.md).
- **Nothing generic is built before the study needs it.** The runner grows out
  of the persona probe and is used by the study's own evaluation suites.

## Audit logging

Every model call made through the agents package is recorded, whichever part
of the toolkit made it. A response record carries:

- the full prompt as sent
- model and adapter revision hashes, server image and quantisation
- sampling settings and seed
- the raw output, with token probabilities where they are read
- a timestamp and the code commit
- the hash of the previous record (append-only, hash-chained)

The persona probe already writes this form of log
(`experiments/spikes/persona/results/answers/`, checked with
`probe.verify_answer_log`). Prompts contain the persona, so logs built from an
organisation's own data need access control.

## Reproducibility

- Model revisions, container digest and library versions are pinned.
- Every stochastic step takes a seed; the same seed reproduces a run.
- Rules that judge a run are committed before the run (see `README.md`).
