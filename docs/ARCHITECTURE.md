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
  synth/                 synthesizer candidate checks (standalone) and their llama.cpp launcher
tests/                   checks on spike code and tracked result files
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
- Result files under `experiments/spikes/*/results/` are tracked; `artifacts/`
  (logs, adapters, raw benchmark output) is not.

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
- Every stochastic step takes a seed; the same seed reproduces a run.
- Rules that judge a run are committed before the run (see `README.md`).
