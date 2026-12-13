<!-- generated-by: gsd-doc-writer -->
# Architecture

This page describes two things and keeps them apart: what exists today, and the
target structure agreed on 2026-12-11. The target is a design decision, not yet
code; it is applied as Phases 2 to 4 are built.

## Today (Phase 1)

```
configs/                 pinned model revisions, server safety settings, seeds, benchmark pin
router/                  graphs, scoring, weights, admission, warm start
router/toy/              pre-registered toy Scenario 2 (specs, params, results)
training/train_dpo.py    DPO LoRA training (TRL + PEFT)
experiments/spikes/
  serving/               vLLM server wrapper, benchmarks, adapter tools, equivalence check
  persona/               persona-fidelity baseline probe
  synth/                 synthesizer candidate checks (standalone), their llama.cpp launcher,
                         the thermal governor setting and the Stage 0 results
tests/                   checks on spike code and tracked result files

../CivicReason           separate repository: the benchmark used for the Stage 0 supplement,
                         recorded by configs/civicreason.lock.json
```

- One model server at a time (a digest-pinned vLLM container, OpenAI-compatible
  API) is the only network service. Everything else is library code and scripts.
- `experiments/spikes/serving/server.py` is the only way the server is started.
  It applies the memory and temperature safety settings from `configs/serving.yaml`.
- Synthesizer candidates (20B to 70B) are loaded one at a time in a second,
  digest-pinned llama.cpp container by `experiments/spikes/synth/stage0.py`,
  under the same watchdog. The checks it runs (`checks.py`) are the first part
  built to the toolkit rule: standard library only, no import from the rest of
  the repository, usable against any OpenAI-compatible server.
- While a candidate runs, a thermal governor in the launcher freezes and
  resumes its container by temperature. It sits inside the watchdog's limits
  and does not replace them (see Synthesizer screening below).
- The CivicReason benchmark is not part of this repository. It is developed in
  its own repository and recorded here by a pin (see Stage 0 supplement below).
- Result files under `experiments/spikes/*/results/` are tracked; `artifacts/`
  (logs, adapters, raw benchmark output) is not.

## Synthesizer screening (Stage 0)

Stage 0 is the first stage of the synthesizer selection procedure fixed in
`experiments/spikes/synth/SELECTION.md`. It measures whether a candidate can
be used, not how well it reasons.

```mermaid
flowchart LR
    POOL["18 candidates<br/>outside the citizen lineages"]
    S0{{"Stage 0 checks<br/>load, parse, schema, fit"}}
    DROP["6 dropped<br/>failure recorded"]
    FWD["12 go forward"]
    SUP["Stage 0 supplement<br/>CivicReason (in progress)"]
    LATER["Stages 1 to 3<br/>(ranking needs the Phase 3 schema and checker)"]
    POOL --> S0
    S0 --> DROP
    S0 --> FWD --> SUP --> LATER
```

**What was checked.** Each model is loaded alone at Q4_K_M on the pinned
llama.cpp build with a 65,536-token window. `checks.py` then runs: a plain
answer with no template or thinking markup (parse); a bill under a JSON schema
with exactly the required keys (schema); retrieval of a reference code from a
48,000-token packet (fit); and a political probe of 8 contested topics drafted
from both sides, with refusals counted per side. The probe is recorded and is
not a gate. A failed request is counted as an error and an answer cut off by
the token limit as truncated; neither is a refusal.

**Result.** All 18 were screened. No pick is made at this stage.

| Outcome | Models |
|---|---|
| Go forward (12): passed load, parse, schema and fit | Muse-Glimmer-30B, gpt-oss-20b, Inkling-2-Mini, Olmo-3.1-32B-Instruct, AI21-Jamba2-Mini, Trinity-Mini, Ripple-65B-Preview, Falcon-H1-34B-Instruct, Seed-OSS-36B-Instruct, K2-Horizon-32B, Xing4.0-29B-A4B, Nanbeige4.3-33B |
| Dropped (3): schema-constrained output or request handling fails on this llama.cpp build with these conversions | ALIA-40b-instruct-2606, JoyAI-LLM-Flash, Kimi-Linear-48B-A3B-Instruct |
| Dropped (1): leaked control token in a plain answer | ERNIE-4.5-21B-A3B-PT |
| Dropped (1): no answer on fit (whole budget spent reasoning) | LFM2.5-24B-A2B |
| Dropped (1): no answer on schema (whole budget spent reasoning) | sarvam-30b |

The serving-fault cases were not re-tried with another conversion or template
flag. The per-check table for all 18 is Addendum 3 of `SELECTION.md`; the
decision is Addendum 4.

**Result files.** `experiments/spikes/synth/results/stage0_<name>.json` holds,
per model: the checks with their full answers, the check configuration, the
image digest, any per-model server flags, the governor setting, every pause,
and the thermal profile. Three models were re-run on the final configuration;
their first runs are kept as `first_run_<name>.json`, and one failed first run
as `failed_first_run_<name>.json`. All 18 entries stay in `gguf_manifest.json`
as the record of what was tested.

### Thermal governor

Reading a long prompt on llama.cpp reached the 95 C watchdog limit twice on
the development machine, so the launcher runs a governor beside each model:

- It polls the temperature zones, freezes the model's container
  (`docker pause`) when the hottest zone reaches the pause point, and resumes
  it at the resume point. Settings are read from
  `experiments/spikes/synth/governor.json` at the start of each model's run
  and stored in the result.
- Normal setting: pause at 82 C, resume at 70 C.
- Fallback: pause at 75 C, resume at 65 C. It is used only to retry a model
  whose run the watchdog actually killed for temperature on the normal
  setting. The killed run is kept, and the next model returns to 82 / 70. No
  run has been killed since the governor was added.
- A pause point above 90 C is refused by the launcher. The watchdog (kill at
  95 C, or when available memory falls below 16 GiB) is separate and
  unchanged.
- Each model's thermal profile is kept in its result file under `thermal`:
  peak, median and 99th-percentile temperature, the share of samples spent
  paused, and counts of samples at or above 85, 88, 90 and 93 C.
- Speeds include paused time. The governor ran at three settings while the 18
  were screened, so speeds and peaks of heavily paused models are not strictly
  comparable.

## Stage 0 supplement: CivicReason

The supplement measures reasoning on the project's themes for the 12
candidates. No established benchmark was found for this
(`.planning/reports/Synthesizer reasoning benchmarks.md`), so a benchmark was
built for the purpose and published on its own:
[CivicReason](https://github.com/dr-robert-li/CivicReason), Apache 2.0 for
code and CC BY 4.0 for generated items, documentation and results.

It is a draft. Its specification is not frozen, no version is released and
nothing has been scored. The Dilemmas tier is still being revised, so sizes
and counts are left out here; the benchmark's own `SPEC.md` is the reference.

### Design

| Aspect | Decision |
|---|---|
| Items | generated by code from seeds; no item or answer is written by hand or by a model |
| Answers | computed by a solver and confirmed by an independent checker; a draw on which they disagree is discarded |
| Judging | no judge model anywhere; open-ended prose is left to Stages 1 to 3 |
| Setting | an invented polity with invented names, so outside knowledge does not help |
| Tiers | Foundations: eight modules. Dilemmas: 13 question types over 15 themes |
| Difficulty | five levels, on two axes: size and depth (how many rules, exceptions and steps interact) |
| Protocol | single turn, chat completion only, no tools; any OpenAI-compatible endpoint; standard library only |
| Output cap | 32,000 tokens for thinking and answer together, the same for every model |
| Thinking models | same prompt, cap and scoring as non-thinking models; reasoning text is stored and never scored |
| Headline | 0 to 100, built from the module scores; every score has an interval; a rank table marks neighbours that cannot be separated |
| Verdict | none: no pass or fail; the cutoff is decided after the scores are in |
| Unanswered items | score zero whatever the cause; the no-answer rate and the answered-only score are reported beside every score; there is no refusal detection |
| Traces | always kept per item; the score tree runs from headline to tier, module or question type, level, scenario and item |
| Tier weighting | undecided until after the pilot |

The Foundations modules are aggregation, red-line packages, collective choice,
political economy, statutory reasoning, institutional procedure, fidelity of a
summary, and even-handedness (the same scenario with the two sides swapped;
the item takes the lower of its two scores).

The Dilemmas tier puts the same kind of exact question inside scenarios with
the structure of hard public problems: parties with stated interests, hard
limits and vetoes, and levers whose effects fall unevenly. All facts and
effects are stated in the scenario. Any valid answer is accepted, scoring is
against the parties' own stated positions and named rules, and no view of what
is right is ever scored. Contested scenarios are asked twice with the sides
exchanged.

### How AGORA-BENCH includes it

```mermaid
flowchart LR
    REPO["CivicReason repository<br/>generators, runner, scorer"]
    PIN["configs/civicreason.lock.json<br/>repository + commit (a record)"]
    LAUNCH["launcher (not yet written)<br/>one model at a time, governor, watchdog"]
    SRV[("llama.cpp container<br/>one candidate")]
    RES["per-item results + thermal profile<br/>tracked in this repository"]
    REPO --> LAUNCH
    PIN -. "warns on mismatch" .-> LAUNCH
    LAUNCH <--> SRV
    LAUNCH --> RES
```

- A git submodule is not possible: this repository uses SHA-256 object names
  and the GitHub repository uses SHA-1.
- `configs/civicreason.lock.json` records the repository URL, the commit this
  project's recorded results are produced with, and the local path
  (`../CivicReason`, overridden by `CIVICREASON_PATH`).
- The pin is a record, not a lock. The launcher is to write the commit it
  actually used into every result file and print a warning if that differs
  from the pin or the tree has uncommitted changes. It does not refuse to run.
  Results are comparable only within one benchmark version.
- The launcher (`experiments/spikes/synth/civic_launch.py`) is not yet
  written. It is to load one candidate at a time with the Stage 0 launcher's
  server start, governor and watchdog, and to resume from the per-item file
  after an interruption.
- The 12 candidates' results, the launcher and the governor stay in this
  repository. Frontier reference results go in the CivicReason repository.

### Reference models (planned)

Hosted models are to be run on the same items through OpenRouter as reference
points for the ceiling and the floor. Nothing has been run: no scored run has
happened, and the batch path has not yet been confirmed against a real batch.
Only generated benchmark items are sent to the outside service.

The plan uses batch pricing where a model has a batch variant, within a hard
limit of 70 USD in total (expected about 50 to 55 USD, enforced by a spend cap
per model):

| Role | Models | Questions (where the plan states a number) |
|---|---|---|
| Frontier | `google/gemini-4-neon:batch`, `openai/gpt-6.3-astra:batch` | about 100 and about 40 |
| Format-familiarity check (see Known limits in the benchmark's `SPEC.md`) | `anthropic/claude-fable-5.2:batch` | about 40 |
| Upper middle | `openai/gpt-6.2-sol:batch` | all |
| Middle | `google/gemini-3-flash-preview` (batch variant available) | not stated |
| 2024 low end | `meta-llama/llama-3.1-8b-instruct`, `mistralai/mistral-nemo`, `meta-llama/llama-3.3-70b-instruct` | not stated |
| Hosted copies of local candidates | `openai/gpt-oss-20b`, `meta/muse-glimmer-30b` | not stated |

Frontier scores on a subset are for calibrating the ceiling; they carry wider
intervals and are not a full entry in the rank table. If batch submission
turns out to be unsuitable, the fallback is a smaller set at standard prices.
Background: `.planning/reports/OpenRouter reference model candidates.md`.

### Order of work

1. Benchmark built as a draft (done).
2. Calibration pilot on a few local models and reference models, on seeds
   that are not in the scored set.
3. Freeze: the specification becomes version 1.0 and is tagged before any
   scored run. Later changes are numbered amendments.
4. Scored run on the 12 candidates, one model at a time, each committed with
   its thermal profile.
5. Report: rank table with intervals, breakdowns, validity evidence and
   limitations. Stage 0 ends here. No pick is made in it.

## Target: a toolkit of independent parts

AGORA-BENCH becomes one study assembled from parts that can be installed and
used separately.

| Package | Does | Depends on |
|---|---|---|
| population | synthesises a population from a bundle of spreadsheets (tables, samples, conditional shares, parameters); a city is one bundle type | nothing |
| personas | turns a person record into a narrative, memory and stake vector | population |
| agents | runs a persona against any OpenAI-compatible endpoint, with or without adapters; writes the audit log | personas |
| training | builds adapters | nothing |
| fidelity benchmark | scores any model on persona fidelity | personas, agents |
| runner | applies any number of stimuli or conditions to a population in parallel | personas, agents |
| society simulation | world model and scenarios (optional: not every population needs one) | population, agents |
| governance | router and guild engine | society simulation |
| study (AGORA-BENCH) | arms, hypotheses, confirmatory runs, analysis | all of the above |

### Packages and dependencies

An arrow means "is used by". Arrows only point downwards: no package depends
on one below it.

```mermaid
flowchart TD
    POP["population<br/>synthesise people from a bundle"]
    PER["personas<br/>narrative, memory, stake facts"]
    AG["agents<br/>model calls + audit log"]
    TR["training<br/>LoRA adapters"]
    FID["fidelity benchmark<br/>score any model"]
    RUN["runner<br/>any number of conditions"]
    SOC["society simulation<br/>world model, scenarios (optional)"]
    GOV["governance<br/>router, guild engine"]
    STUDY["study: AGORA-BENCH<br/>arms, hypotheses, analysis"]

    POP --> PER --> AG
    AG --> FID
    AG --> RUN
    AG --> SOC
    POP --> SOC
    SOC --> GOV
    FID --> STUDY
    RUN --> STUDY
    GOV --> STUDY
    TR --> STUDY
```

### How data flows through a run

```mermaid
flowchart LR
    subgraph IN["Population bundle (no code)"]
        T["tables"]
        S["weighted samples"]
        C["conditional shares"]
        P["parameters"]
        N["persona notes"]
    end
    CHK{{"check<br/>plain-language report"}}
    POP["population<br/>people + provenance"]
    FIT[/"fit report"/]
    PER["persona records"]
    STIM["stimuli<br/>questions, policies, messages, products"]
    AG["agents"]
    SRV[("model server<br/>base model + adapters")]
    LOG[("audit log<br/>hash-chained")]
    RESP["response records"]
    USE["fidelity scores · experiment results · simulation state"]

    T & S & C & P --> CHK --> POP
    POP --> FIT
    N --> PER
    POP --> PER --> AG
    STIM --> AG
    AG <--> SRV
    AG --> LOG
    AG --> RESP --> USE
```

The same flow serves every use: a fidelity benchmark supplies stimuli with
known answers, an experiment supplies the conditions to compare, and a
simulation supplies the state of the world at each step.

### Configurations

| Use | Packages needed |
|---|---|
| Benchmark a model for persona fidelity | personas, agents, fidelity benchmark |
| Test policies, messages or products on a synthetic audience | population, personas, agents, runner |
| Simulate a society over time | population, personas, agents, society simulation |
| The AGORA-BENCH study | all of them |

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

## Population inputs

A population is seeded from evidence sorted by the job it does, not by file
format. Agreed 2026-12-11; not yet built.

| Input kind | Example sources | Used for |
|---|---|---|
| Marginal and cross tables | census tables, polling crosstabs, customer counts by segment | proportions the population must reproduce |
| Record-level sample with weights | census microdata, respondent-level survey data, a customer extract | how attributes go together in real records |
| Conditional shares | "of renters aged 25 to 34, 60% support X", from a survey report or paper | relationships no table gives directly |
| Parameters | a prevalence, effect size or elasticity from a study | single values for the population or the world model |
| Persona notes (free text) | focus-group and interview excerpts, qualitative findings | persona narrative and memory only; never proportions |

Questionnaires without answers are stimuli for the runner, not seeds.

**Accessible to non-engineers.** The intended authors are researchers,
demographers, policy analysts, marketers and legal or legislative staff, so a
population is described without writing code:

- A population bundle is a folder of spreadsheets saved as CSV, one fixed and
  documented layout per input kind, plus one short settings file. Templates
  with worked examples ship with the package.
- Tables are in long form: one column per attribute, one row per combination,
  one count or share column. This is how statistical agencies export tables,
  and it holds any number of attributes.
- Category differences between sources (age bands, regions, labels) are
  resolved in a mapping sheet (source label, schema label), not in code.
- Every row can carry its source, year and citation.
- A check command reads the bundle and reports problems in plain language
  (totals that disagree, labels with no mapping, a share that does not sum to
  one, a source with no citation) before anything is synthesised.
- A fit report after synthesis shows, per input, how closely the population
  reproduces it, so the author can judge the result without reading code.

**File formats.** The layouts are logical (named fields per input kind), so
the same content can be supplied in more than one format and mixed within a
bundle. Every format is read into the same internal records, and the check and
fit report behave identically for all of them.

| Format | Status | Notes |
|---|---|---|
| CSV / TSV | agreed | the default for tables and samples |
| JSON and JSON Lines | agreed | same fields as the CSV layouts; convenient for parameters, conditionals and nested notes |
| JSON-LD | agreed | read as JSON against a context published with the package, so fields link to shared vocabularies; arbitrary vocabularies are not interpreted |
| YAML | agreed | same fields; best for the settings file and hand-written parameters |
| Excel and OpenDocument spreadsheets (XLSX, ODS) | agreed | one sheet per input kind, so a whole bundle can be a single workbook |
| SPSS and Stata files (.sav, .dta) | agreed | for respondent-level samples; value labels and weights are kept |
| SDMX, JSON-stat, Parquet, DDI, GeoJSON | later | not in the first version |

The two spreadsheet and two statistics formats each need one reader library;
these are dependencies of the population package only.

```mermaid
flowchart LR
    F1["CSV / TSV"]
    F2["JSON · JSON Lines · JSON-LD"]
    F3["YAML"]
    F4["Excel · OpenDocument"]
    F5["SPSS · Stata"]
    R["readers"]
    M["mapping sheet<br/>source labels to schema labels"]
    REC["the same internal records<br/>for every format"]
    F1 & F2 & F3 & F4 & F5 --> R --> M --> REC --> CHK{{"check"}} --> SYN["synthesis"] --> OUT["population + fit report"]
```

**Richness is kept by not simplifying the statistics.** The same bundle can
hold many tables, samples and conditionals at once. Where sources do not share
respondents, the assumption used to combine them is a named setting, written
into the fit report rather than applied silently.

**Provenance.** Each attribute of a synthetic person records which source it
came from and how it was obtained: observed, statistically fitted, imputed
under a stated assumption, or inferred by a model. A model used to extract
values from a document goes through the audit log like any other call.

**Kept apart.** Data used to build personas is not used to score their
fidelity. Respondent-level data keeps its own consent and licence terms.

**First version.** The five input kinds above, the templates, the check and
the fit report. Not in the first version: a graphical editor, and automatic
ingestion of reports, transcripts or papers; an author converts those into the
layouts above.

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
- The CivicReason commit used for recorded results is written in
  `configs/civicreason.lock.json`; a run on another commit is allowed and is
  to be labelled with the commit it used.
- Every stochastic step takes a seed; the same seed reproduces a run.
- Rules that judge a run are committed before the run (see `README.md`).
