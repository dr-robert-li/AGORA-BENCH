# Reusable open resources for (A) the persona-fidelity benchmark and (B) the society/governance simulation layer

Research date: 2026-12-11. Nothing was installed and no project code from any of these sources was executed.

## How to read this note

- **Verified** means I read it today in the primary source: the Hugging Face dataset API and card, the PyPI JSON API, the GitHub API, raw source files, the docs page, or the paper PDF. The source is named beside each fact.
- **[computed]** marks two numbers I calculated myself from the published Twin-2K-500 response CSVs (about 6 MB of files). They are not the authors' figures.
- **[not verified]** marks anything taken from memory, inferred, or not opened.
- Licence readings here are mine. `configs/licences.yaml` only lets a named person set `confirmed`, so every data source below should enter that file as `open`.
- Effort figures are my estimates, not measurements.

## Recommendation in brief

| Part | Decision | Main reason |
|---|---|---|
| (A) human ground truth | **Load Twin-2K-500 optionally**, pinned to a dataset revision, through a small adapter. Keep the synthetic hidden-utility set beside it. | The only source found that is openly licensed (CC BY 4.0), ungated, individual-level, and has a retest wave. It contains 10 policy-support items with retest. |
| (A) scoring | **Borrow the design** from Park et al. (accuracy divided by the person's own retest consistency) and from the Twin-2K-500 pipeline (range-normalised accuracy, random baseline). Write the code ourselves. | Both pipelines are unpackaged scripts with conflicting pins; the formulas are a few lines. |
| (A) everything else | **Do not use in v1**: Park et al. data, SubPOP, OpinionQA, GlobalOpinionQA, SimBench. | Access-controlled, non-commercial share-alike, or unlicensed; all but Park are group-level with no retest. |
| (B) simulation core, deliberation state machine, audit log, replay | **Write ourselves** on the standard library. | None of the frameworks gives deterministic replay from logs; each would be bypassed for the parts that matter. |
| (B) Concordia, LangGraph, GovSim, Casevo | **Borrow the design only.** | See the per-framework notes. |
| (B) Mesa | **Do not adopt.** | Adds pandas and scipy for a 16-step loop whose agent calls must be batched outside Mesa anyway. |
| (B) PolicyEngine / OpenFisca | **Do not use.** | AGPL-3.0, heavy, and the rules are national tax-benefit systems, not city finances. |

## Part A: human ground truth for the fidelity benchmark

### What the existing probe needs

Read from `experiments/spikes/persona/probe.py`: the probe asks pairwise "Option A / Option B" questions, reads the first-token letter probability after the prefix "I would choose Option", uses two framings and writes a hash-chained answer log. Ground truth today is a hidden utility per synthetic citizen. A human source therefore has to supply (1) a persona per real person, (2) closed-choice items whose answer is one option, (3) that person's answer, and ideally (4) the same person's answer to the same item at a later date.

### Twin-2K-500

Sources: [dataset card and API](https://huggingface.co/datasets/LLM-Digital-Twin/Twin-2K-500), [authors' code](https://github.com/tianyipeng-lab/Digital-Twin-Simulation), [paper](https://arxiv.org/abs/2505.17479).

**Verified facts**

- **Licence.** The card's metadata and its licence section both say CC BY 4.0. The dataset is not gated. Last modified 2026-03-28; revision `f883165a3026fde855dfd448e0cd16443ab257b6`.
- **Size on disk.** The whole repository is 733 MB (API file sizes summed). The benchmark needs only three files, about 6.3 MB:
  - `question_catalog_and_human_response_csv/question_catalog.json` (214 KB)
  - `question_catalog_and_human_response_csv/wave1_3_response.csv` (5.5 MB, 2,058 rows by 761 columns)
  - `question_catalog_and_human_response_csv/wave4_response.csv` (0.63 MB, 2,058 rows by 127 columns)
  - The text-label versions of the two CSVs are 21 MB and 4.7 MB. The persona parquet files are 203 MB (`full_persona`) and 189 MB (`wave_split`).
- **Waves.** Four waves. Waves 1 to 3 were a week apart. Wave 4 came two weeks after wave 3 and repeated a subset of earlier questions "providing a measure of test-retest reliability" (card).
- **Persona fields.** 2,058 US participants. The catalog lists 256 question blocks, about 500 questions answered per person: 14 demographics (region, sex, age, education, race, religion, party, ideology, income, household, employment), about 279 personality items (including the 44-item Big Five), 85 cognitive items, 34 economic-preference items. The parquet configs give each person as `persona_text`, `persona_json` and a shorter `persona_summary`.
- **What the retest wave covers.** Every one of the 126 wave-4 answer columns also exists in the waves 1 to 3 CSV (I compared the headers). They are:
  - 40 pricing questions, each a two-option purchase choice;
  - 10 policy-support items on a five-point oppose/support scale (block "False consensus", `QID287`): carbon tax, clean-energy spending for low-income communities, carbon-free electricity by 2035, Medicare for All, a public option, a path to citizenship, paid family leave, a 2% wealth tax, more deportations, Medicare vouchers;
  - the same 10 policies as "what percentage of the public supports this" sliders (`QID290`);
  - heuristics-and-biases tasks (framing, Allais, anchoring, sunk cost, outcome bias and others). Many are between-subject, so each person answered one condition. For example `QID192` has 1,051 answers out of 2,058.
- **Question formats and first-token reading.** Of the 126 retest columns, 108 are single-choice (68 single-select multiple-choice questions plus 40 matrix rows) with 2 to 10 options. These can be shown as lettered options and read from first-token probabilities. The other 18 columns are sliders or typed numbers and cannot.
- **How the authors score.** `evaluation/mad_accuracy_evaluation.py` computes, per column, accuracy = 1 − |prediction − reference| / (column range), and averages it. The reference in that script is the waves 1 to 3 answer. The human ceiling is wave 4 scored against waves 1 to 3 the same way. A uniform-random baseline is drawn once. The headline ratio is "llm accuracy / wave4 accuracy". Typed numbers are first mapped to deciles.
- **How the authors prompt.** One prompt per person holding the whole persona and all wave-4 questions, sent to `gpt-4.1-mini` at temperature 0 with `max_tokens: 16384`, then parsed from text (`text_simulation/configs/openai_config.yaml`, `llm_helper.py`). No token probabilities are used.
- **The authors' code.** Apache-2.0, last pushed 2025-08-05, not a package (`package-mode = false`), pins `numpy ^1.24` and `datasets ^2.18`. This project pins `numpy>=2.5`.

**Retest ceilings I calculated [computed]**

From the two numeric CSVs, exact agreement between each person's waves 1 to 3 answer and their wave 4 answer:

| Item set | People | Exact agreement | Share choosing the most common answer |
|---|---|---|---|
| 10 policy-support items (five options) | 2,058 | 0.616 mean (0.512 to 0.674 by item) | 0.397 mean |
| 40 pricing items (two options) | 2,058 | 0.839 mean | 0.559 mean |

For the policy items, answers were within one scale point 86% to 93% of the time and the mean correlation between waves was 0.73. The last column is what a model scores by always giving the most common answer, so a fidelity score has to beat it to show any knowledge of the individual.

**Caveats**

- **Leakage.** The card says `full_persona` uses the wave 4 answers for repeated questions. The waves 1 to 3 CSV also contains each person's earlier answers to the retest questions. The adapter must drop the 126 target columns from the persona, or it hands the model the answer.
- **Persona length.** The authors send the full persona to a large-context model. I did not measure the token length of `persona_text` or `persona_summary` [not verified]. The parquet sizes (about 90 KB compressed per person across four text fields) suggest the full text is far too long for a 7 to 9B model's working budget, so a compact persona has to be built from the CSV and catalog.
- **Civic coverage is thin.** Ten items, all US federal topics. None is a municipal trade-off (housing, transit, rates), and none is pairwise.
- **Which wave first asked the policy items** was not established. The docs list the block under wave 4 only, yet the waves 1 to 3 CSV holds a different set of answers for it (agreement is 0.62, not 1.0), so two measurements exist.
- **Public since May 2025.** Aggregate results may be in model training data. Memorised individual rows are unlikely but cannot be ruled out.

**Use under Apache-2.0 distribution.** CC BY 4.0 permits redistribution with attribution and a note of changes, so the three files (or an extract) could be bundled as separately licensed data. It stays CC BY data and does not become Apache-2.0. Loading by pinned revision avoids shipping third-party data at all and is the simpler default. `huggingface_hub` is already in the `train` dependency group.

**Adapter code needed** (estimate: 150 to 250 lines, one file, one test):

1. Fetch the three files at the pinned revision and check a SHA-256 of each.
2. Turn catalog entries into items: id, question text, option list. Keep the 108 single-choice retest columns.
3. Build a compact persona per person from waves 1 to 3 columns, excluding the 126 targets.
4. Render each item in the probe's existing lettered-option format. Reuse `ask`, `read_letters` and the hash-chained log from `probe.py`.
5. Score: exact accuracy and range-normalised accuracy against wave 4; ceiling from waves 1 to 3 versus wave 4; accuracy divided by ceiling; the most-common-answer baseline.
6. Flattening: per item, the spread of model answers across people against the spread of human answers, overall and by party (`QID20`) and ideology (`QID22`).

Option-order and wording stability need no human data. They are properties of the model and reuse the perturbations the probe already has.

### Park et al., revised release (arXiv 2411.10109 v4, 16 Nov 2026)

Sources: [arXiv record](https://arxiv.org/abs/2411.10109), the v4 PDF (text extracted locally and read), [genagents repo](https://github.com/StanfordHCI/genagents), [OSF project](https://osf.io/t6g7k/files/osfstorage).

**Verified facts**

- **Open:** "the code for every simulation and analysis, the simulation harness, the study instruments, and all aggregate results" on OSF. The OSF project is public, modified 2026-11-16, and holds one file, `gabm-pipeline-replication.zip` (14 MB). Its licence field reads "Other" with no holder named. I did not open the zip [not verified].
- **Access-controlled:** participants' de-identified answers to the fixed instruments (GSS items, Big Five, economic games, experiment items), each simulation's answers and the demographic table "are available to researchers for academic use through the study's data access process".
- **Not released:** "Neither the interview data nor the simulations built from them have been released publicly".
- **Fine-tuned model:** two Qwen3.5-27B adapters trained with LoRA. The paper does not say the adapters are released.
- **genagents repository:** MIT, last pushed 2024-11-18. It holds code, one example interview agent (an author), and 14,020 files of "demographic agent banks", described as over 3,000 agents built from GSS demographics with fictional names. Those are synthetic profiles, not ground truth. Its README still says the full agent bank "is not publicly available at the moment".
- **Scoring:** accuracy for categorical and ordinal items, mean absolute error for numeric items, correlation across constructs. The preregistered "normalized accuracy" divides each by the participant's own two-week consistency. The retest re-administered all measures except the interview. GSS raw accuracy was 72.8% for the best prompt-based simulation and 75.2% for the fine-tuned model, against 79.5% retest.

**Use.** Cannot be bundled or auto-loaded. A loader would only be worth writing after someone on the project is granted access, and the terms of that access are unknown. Borrow the metric design.

### SubPOP

Sources: [repo](https://github.com/JosephJeesungSuh/subpop), [dataset API](https://huggingface.co/datasets/jjssuh/subpop).

- **Code:** BSD-3-Clause, last pushed 2025-04-21, README targets Python 3.10. Most of the package is training code.
- **Data:** CC BY-NC-SA 4.0 and manually gated. The access form adds terms: research or personal non-commercial use only, named citations of Pew and NORC, and a disclaimer. Two files, 34.6 MB.
- **Content:** response distributions for 22 subpopulations. No individuals, no retest.
- The repo also carries a 10 MB `data/opinionqa/processed/opinionqa.csv` derived from Pew data. The BSD licence on the repo does not settle the terms of that file.
- **Use:** not bundled. An optional loader is possible where the user supplies their own access token, but it would add only a group-level distribution metric. Not needed for v1.

### OpinionQA

Sources: [repo](https://github.com/tatsu-lab/opinions_qa), [Pew terms](https://www.pewresearch.org/about/terms-and-conditions/).

- No licence file (GitHub API reports none). Last pushed 2024-05-02.
- The data sits on a CodaLab worksheet and includes "individualized human responses" from the Pew American Trends Panel, 1,498 multiple-choice questions.
- Pew's general dataset licence is "non-sublicensable, non-transferable" and bars publishing the data "in full or substantially in full". That page says American Trends Panel datasets are governed by their own terms, which I did not read [not verified].
- No retest.
- **Use:** do not bundle and do not auto-download. At most accept a path to a copy the user obtained themselves.

### GlobalOpinionQA and SimBench

- **GlobalOpinionQA:** CC BY-NC-SA 4.0, ungated, one 4.7 MB CSV of country-level answer percentages from the World Values Survey and Pew Global Attitudes. Unchanged since 2023. The card itself warns the surveys were not designed for evaluating language models. Source: [card](https://huggingface.co/datasets/Anthropic/llm_global_opinions).
- **SimBench:** CC BY-NC-SA 4.0 for framework and data, ungated, 14.8 MB. 7,167 population-level and 6,343 demographic-group test cases, each a group answer distribution. Its licence file lists OpinionQA, ChaosNLI and MoralMachineClassic as having "no licensing information" and included on a "transformative use" argument. Sources: [card](https://huggingface.co/datasets/pitehu/SimBench), [licence file](https://github.com/pitehu/SimBench_release/blob/main/LICENSE.md).
- **Use for both:** optional load only, never bundled. Group-level, no individuals, no retest, so neither can feed the individual-fidelity score. Not needed for v1.

### Other open data with civic content

| Source | Licence (verified) | What it holds | Retest | Fit |
|---|---|---|---|---|
| [Polis open data](https://github.com/compdemocracy/openData) | CC BY 4.0, with a set attribution statement | Real participants' votes on statements in civic consultations (Bowling Green, Seattle minimum wage, Austrian climate council, vTaiwan Uber and others), as `participants-votes.csv`, `votes.csv`, `comments.csv` | No | Civic and local, but I did not open the CSVs, so whether any demographics exist is [not verified]. A person's other votes could serve as the persona. More useful to part B for realistic opinion groups. |
| [Habermas Machine dataset](https://github.com/google-deepmind/habermas_machine) | Data CC BY 4.0, code Apache-2.0 | Opinion statements, ratings and preference rankings from mediated deliberation; about 450 MB in four parquet files | Not stated | Real deliberation records. Columns not inspected [not verified]. |
| General Social Survey panels | Terms page not read [not verified] | Policy and spending attitudes with re-interviews | Years apart, not weeks | The download page shows no licence text. Park et al. report that two-week consistency exceeded the GSS panel reliability on 108 of 131 shared items. |

I found no open dataset with municipal, pairwise civic choices and a short retest. That is a limited search, not proof of absence.

### Recommendation for A

**Load Twin-2K-500 optionally as the human ground truth, and keep the synthetic set.**

- **Why both.** Twin-2K-500 answers "does the model reproduce a real person's choices, relative to how well that person reproduces their own". The synthetic set stays the only source of municipal, pairwise items with a known correct answer, and the only place option-order and wording stability can be scored against truth.
- **What to report from the human set.** Accuracy, the retest ceiling, their ratio, and the most-common-answer baseline, separately for three groups: the 10 policy items, the 40 pricing items, and the single-choice heuristics tasks. The policy group is the one closest to the project's subject and should not be averaged away among 98 other columns.
- **Effort saved.** Collecting a two-wave human panel of this size is out of reach; the adapter is a few days of work [estimate].
- **Risks.**
  - Ten policy items give a noisy civic score. Report an interval.
  - The retest ceiling on the policy items is low (0.62 exact), so the gap between the baseline (0.40) and the ceiling is narrow.
  - Compact personas are our construction, so scores will not be comparable with the authors' published figures.
  - US sample only.
  - A named person still has to confirm the CC BY terms and the attribution wording in `configs/licences.yaml`.

## Part B: society and governance simulation layer

### The requirement that decides most of this

Deterministic replay from logs means: given the append-only log, re-running reproduces every state exactly. A language-model call is not reproducible on demand, so the only reliable design records every model response in the log and, on replay, feeds the recorded responses to a pure state-transition function. Every framework below was read against that requirement.

### Package facts (PyPI JSON API and GitHub API, read 2026-12-11)

| Package | PyPI name, latest version, date | Licence | Python | Required dependencies |
|---|---|---|---|---|
| Mesa | `mesa` 3.5.4, 2026-11-26 (4.0.0a1 pre-release 2026-11-30) | Apache-2.0 | >=3.12 | numpy, pandas, scipy, tqdm |
| Mesa-LLM | `mesa-llm` 0.3.2, 2026-04-26 | PyPI says MIT; GitHub says Apache-2.0 | >=3.12 | litellm, ollama, `mesa[rec]` (solara, altair, matplotlib, networkx), python-dotenv, rich, tenacity |
| Concordia | `gdm-concordia` 2.4.0, 2026-03-06 | Apache-2.0 | >=3.12 | absl-py, ipython, matplotlib, numpy, pandas, python-dateutil, reactivex, tenacity, termcolor |
| LangGraph | `langgraph` 1.3.2, 2026-12-10 | MIT | >=3.11 | langchain-core (which pulls langsmith, httpx, pydantic, jsonpatch, tenacity, uuid-utils), langgraph-checkpoint (ormsgpack), langgraph-prebuilt, langgraph-sdk (websockets), xxhash. SQLite storage is a separate package, `langgraph-checkpoint-sqlite` 3.2.0. |
| Casevo | Not on PyPI (404). Repo version 0.3.19, last pushed 2026-03-04 | LICENSE file is Apache-2.0; `pyproject.toml` says MIT | >=3.11 | `mesa==2.4.0`, chromadb |
| GovSim | Not on PyPI. Last pushed 2025-01-19 | MIT | conda scripts | pins `numpy==1.24.4`, pettingzoo, hydra, wandb, dash, sentence_transformers, plus a git submodule for model access |
| OpenFisca | `openfisca-core` 46.1.1, 2026-11-30 | AGPL-3.0-or-later | >=3.11 | numpy, numexpr, pendulum, psutil, pytest, dpath, sortedcontainers and others |
| PolicyEngine | `policyengine-core` 3.47.0 and `policyengine-us` 2.201.4, both 2026-12-10; `policyengine-uk` 3.1.0, 2026-12-11 | AGPL-3.0 | >=3.11 | h5py, pandas, plotly, ipython<9, huggingface-hub, pytables, pyvis, microdf and others. The US repo is about 935 MB. |

All listed PyPI packages declare Python 3.12 support. The project's `router` group today has only numpy, pyyaml and pytest.

### Mesa

Sources: `mesa/model.py`, `mesa/batchrunner.py`, `mesa/datacollection.py` at tag v3.5.4; repo listing on `main`.

- **Scheduler.** 3.5.4 has no scheduler classes at the top level. `Model` counts `steps`, holds a seeded `random` and `rng`, and agents are activated through `AgentSet`. `mesa.time` is now an event-scheduling package.
- **Data collection.** `DataCollector` calls reporter functions and keeps the results in in-memory dictionaries that convert to pandas frames.
- **Batch runs.** `batch_run` builds the parameter grid and runs models in a `multiprocessing` pool with the "spawn" start method, one seed per run.
- **Stability.** On `main` there is no top-level `batchrunner.py`, and 4.0 is in alpha, so this API is moving. Where it went was not checked [not verified].
- **Does it add value here?** Little.
  - A 16-step loop over four state variables is a `for` loop.
  - Agent activation calls one agent method at a time. Citizen decisions must go out as concurrent batches to one endpoint, so the activation mechanism would be bypassed.
  - A process pool does not help when every process queues on the same GPU server.
  - The collector is not an append-only log and does nothing for replay.
  - Seeding is one `random.Random(seed)`.
- **Reused if adopted:** step counter, seeded generators, pandas output. **Still custom:** everything else.
- **Decision:** do not adopt. Mesa-LLM is ruled out by its dependency weight and inconsistent licence metadata.

### Concordia

Sources: repo tree and README; `concordia/language_model/language_model.py`; `contrib/language_models/openai/gpt_model.py` and `base_gpt_model.py`; `contrib/language_models/vllm/vllm_model.py`; `environment/engines/sequential.py` and `simultaneous.py`.

- **Game-master and world separation.** Agents are entities built from components. A separate Game Master entity makes observations and resolves actions. Engines (sequential, simultaneous, asynchronous) order the turns. The Game Master is itself driven by model calls (`make_observation`, `resolve`, `next_acting`, `terminate`).
- **Local models.** The OpenAI wrapper passes an `api_base` argument to `openai.OpenAI(base_url=...)`, so an OpenAI-compatible local endpoint works. A second wrapper loads vLLM in-process and imports `LoRARequest`. The model interface is two methods, `sample_text` and `sample_choice`, both taking a `seed`. The vLLM `sample_choice` scores options by token log-probability.
- **Logging.** Engines fill a list of nested dictionaries per step and accept a `checkpoint_callback`. There is an HTML log viewer. I saw no hash chaining or replay-from-log facility in the files read.
- **Scale.** Examples use small casts. The README states no population-scale target.
- **Fit.** The world here is a typed, deterministic city model. A model-driven Game Master would make the world non-deterministic and add model calls per agent per step. Using Concordia would mean replacing the Game Master and the engine, which is most of the library.
- **Decision:** borrow the design. Keep the split between agent, world and engine, and the two-method model interface (`sample_text`, `sample_choice`). Write a deterministic world in place of the Game Master.

### LangGraph

Sources: [time travel](https://docs.langchain.com/oss/python/langgraph/use-time-travel), [checkpointers](https://docs.langchain.com/oss/python/langgraph/checkpointers.md), [functional API](https://docs.langchain.com/oss/python/langgraph/functional-api.md), repo LICENSE.

- **Licence:** MIT (LICENSE file and PyPI).
- **Checkpointing.** A snapshot of graph state is saved at each super-step. Outputs of nodes that finished inside a failed super-step are kept as pending writes and not re-run on resume.
- **Is replay deterministic? No, not by itself.**
  - Replaying from an earlier checkpoint: "Nodes after the checkpoint re-execute, including any LLM calls, API requests, and interrupts", and these "may return different results". Replay "re-executes nodes—it doesn't just read from cache".
  - Resuming an interrupted thread does restore saved results, but only for work wrapped in tasks: "Resume replay depends on serialization, determinism, and idempotency", and "Different runs can produce different results."
  - So exact replay exists only for the stored results of one thread, and only where the developer has put every model call in a task.
- **Is the store an audit log? No.** Checkpoints are serialised state snapshots in a database. The docs recommend pruning old ones and the saver interface has `delete_thread`. There is no hash chain.
- **Fit.** The append-only log with recorded model responses has to be written regardless. Once it exists, replay is "run the transition function over the log", and LangGraph contributes a graph runner for a state machine with a handful of stages, at the cost of about 15 packages including a tracing client.
- **Decision:** borrow the design: a durable record at each stage boundary, and each model response written as it arrives so a resumed run skips calls already logged. Write the state machine as an enum and a transition table.

### Casevo

- Mesa plus prompt chains, a ChromaDB memory and line-based logs; about 20 source files.
- Not installable from PyPI. Pins `mesa==2.4.0`, two major versions behind. Licence metadata disagrees with the LICENSE file.
- The election example's round order (public debate, neighbour talk, reflection, vote) is a usable pattern for deliberation stages.
- **Decision:** borrow the round structure only.

### GovSim

- Three commons-harvesting scenarios (fishery, pasture, pollution). It is a cooperation benchmark, not a governance model of a city.
- Dormant since January 2025, not packaged, and `numpy==1.24.4` conflicts with this project's `numpy>=2.5`.
- Worth copying as ideas: a concurrent environment with act, discuss and reflect phases; perturbation runs (an outsider agent, no communication); paraphrased-prompt variants as a robustness check (`fish_baseline_concurrent_paraphrase_1` and `_2` in its config folder).
- **Decision:** borrow the design.

### PolicyEngine and OpenFisca (as a source of tax-benefit rules)

- **Licence.** AGPL-3.0. Importing either into the toolkit and distributing the result would put the combined work under AGPL terms, including offering source to users of a network service. Apache-2.0 code may be included in an AGPL work, but not the reverse, so a hard dependency ends Apache-2.0-only distribution. Running it as a separate, separately installed program that emits a parameter table is the usual way to keep distance, and that still needs a named person's judgement. This is my reading, not legal advice.
- **Relevance.** The rules encoded are national and state income tax and benefit systems. The city model's state variables are housing, fiscal health, infrastructure and labour at city scale. Council rates and budgets are not what these packages model [not verified beyond package descriptions].
- **Weight.** Large dependency sets and, for the US package, a repository near 1 GB.
- **Decision:** do not use. If a tax or benefit rule is needed, encode that one rule from the legislation and cite it. Rates and thresholds are facts and carry no AGPL obligation.

### What stays custom whichever way this goes

- The city state model and its 16-step update.
- The typed JSON law format and its validator.
- The router that picks affected citizens into deliberation groups (`router/` already exists).
- The deliberation state machine.
- The append-only, hash-chained audit log. `probe.py` already has `write_answer_log` and `verify_answer_log` to build on.
- Batched model calls to the local endpoint with adapter selection.
- The replay runner.

No framework reviewed supplies any of these in a form that meets the replay requirement.

### Recommendation for B

**Write the layer ourselves on the standard library, and borrow four designs.**

1. From Concordia: agent, world and engine as separate parts, with a deterministic world.
2. From LangGraph: a durable record at every stage boundary, and per-call writes so a resumed run skips finished calls.
3. From Casevo: the round order for deliberation.
4. From GovSim: perturbation and paraphrase runs as built-in robustness checks.

- **Effort.** Adopting a framework saves little: the pieces a framework would cover (step loop, seeding, state machine runner) are perhaps 200 lines [estimate]. The pieces that take the time are custom either way.
- **What it avoids.** pandas, scipy, the LangChain dependency tree, an alpha-stage API change in Mesa, and any AGPL exposure.
- **Risks.**
  - Home-grown replay can be subtly wrong. Guard it with one test: run, replay from the log, and require an identical final state hash.
  - No community-maintained visualisation or batch tooling. Add only if a need appears.
  - If model responses are ever regenerated rather than read from the log, determinism is lost. The replay path must never call the model.

## Not verified

- Token length of Twin-2K-500 `persona_text` and `persona_summary`; contents of the parquet files.
- Which wave first asked the Twin-2K-500 policy-support block.
- Contents and licence terms of the Park et al. OSF zip; the data access process and its conditions; whether the Qwen adapters are released.
- Pew American Trends Panel terms; GSS terms; CodaLab contents for OpinionQA.
- Column contents of the Polis and Habermas Machine files.
- Where `batch_run` lives in Mesa 4; Mesa release notes.
- Concordia behaviour at hundreds of agents; whether any Concordia module offers replay from logs.
- LangGraph's tracing defaults; the durable-execution docs page (the fetch returned the persistence overview instead).
- What PolicyEngine and OpenFisca country packages contain beyond their package descriptions.
- No dataset was searched for beyond one general query plus the named sources.
