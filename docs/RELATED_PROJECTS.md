# Related projects

Open-source work that overlaps with parts of this toolkit, and how each differs
in function. The first version of the toolkit depends on none of them: the
population, persona, runner, fidelity and simulation code is our own. This page
is here so a reader can find the alternatives and judge the differences.

Facts were read from repositories, package indexes and paper abstracts on
2026-12-11. Licences are as detected then and are not legal advice; check them
before reuse. Fuller notes with sources: `.planning/reports/Open source
synthetic population toolkits.md`.

## How this toolkit differs, in one paragraph

Most projects below cover one layer well. This toolkit carries one persona
record from a statistically synthesised population, through a persona-fidelity
measurement for small local models (optionally with LoRA adapters), into a
generic many-condition runner and a governance simulation, with every model
call written to a hash-chained audit log. We found no open project that joins
all of those; SocioVerse and TinyTroupe come closest, covering three or four.

## Population synthesis from tables or samples

| Project | Licence | What it does | Difference |
|---|---|---|---|
| [humanleague](https://github.com/virgesmith/humanleague) | MIT | Exact-marginal integer populations from aggregate tables (quasirandom sampling) | Matches tables exactly where ours matches closely; needs tables with identical totals, memory grows with attribute combinations, no households, prebuilt packages for x86 Linux, macOS and Windows only |
| [PopulationSim](https://github.com/ActivitySim/populationsim) | BSD-3 | Reweights a microdata sample to control totals for travel models | A configured application with heavy dependencies; needs a seed sample |
| [synthpop (R)](https://cran.r-project.org/package=synthpop), simPop | GPL | Synthesise from a full microdata file | R; needs record-level data |
| [mbi / private-pgm](https://github.com/ryan112358/private-pgm) | Apache-2.0 | Records from overlapping marginals via graphical models | Scales to wide schemas; brings in jax |
| [NeMo Data Designer](https://github.com/NVIDIA-NeMo/DataDesigner) | Apache-2.0 | General synthetic tabular data and the Nemotron-Personas recipe | Heavier; telemetry on by default |
| SDV, CTGAN | BSL 1.1 | Learned tabular synthesis | Not open source under the usual definition |

No maintained open synthesiser built on Australian Bureau of Statistics tables
was found. The sample-free method this project follows (arXiv:2008.11660) has
archived reference code only.

## LLM personas, synthetic audiences and survey runners

| Project | Licence | What it does | Difference |
|---|---|---|---|
| [EDSL](https://github.com/expectedparrot/edsl) | MIT | Mature survey and experiment runner over many models | No answer-prefix continuation, no per-call hook for an audit chain; contacts the vendor's services unless two options are disabled |
| [TinyTroupe](https://github.com/microsoft/TinyTroupe) | MIT | Persona panels, focus groups, A/B utilities | One global model, low concurrency, no token probabilities; personas sampled from a description, not from a population table |
| [Nemotron-Personas](https://huggingface.co/nvidia) datasets | CC BY 4.0 | Census-grounded persona sets for several countries (not Australia) | Ready-made data, not a generator for your own population; attitudes are model-written |
| [Anthology](https://github.com/CannyLab/anthology) | BSD-3 | Backstory-conditioned personas | Research scripts on old pins; we borrow the idea of a backstory question |
| [inspect-ai](https://github.com/UKGovernmentBEIS/inspect_ai) | MIT | General model-evaluation harness with logging and hooks | Closest general harness; not persona-specific |

## Society and policy simulation

| Project | Licence | What it does | Difference |
|---|---|---|---|
| [Concordia](https://github.com/google-deepmind/concordia) | Apache-2.0 | LLM agents with a model-driven game master | The world itself is model-driven, so runs are not deterministic |
| [AgentSociety](https://github.com/tsinghua-fib-lab/AgentSociety), [OASIS](https://github.com/camel-ai/oasis), SocioVerse | Apache-2.0 | Large LLM-agent social simulations | One evolving scenario rather than crossed experimental arms; population mostly supplied by the user |
| [AgentTorch](https://github.com/AgentTorch/AgentTorch) | AGPL-3.0 | Million-agent simulation with archetypes | Copyleft |
| [Mesa](https://github.com/projectmesa/mesa) | Apache-2.0 | Classical agent-based modelling | Rule-based agents; adds little for a short loop of batched model calls |
| [OpenFisca](https://openfisca.org), [PolicyEngine](https://policyengine.org) | AGPL-3.0 | National tax-benefit microsimulation | Real statutory rules for countries, not city budgets; copyleft |
| [LangGraph](https://github.com/langchain-ai/langgraph) | MIT | Agent state machines with checkpoints | Replay re-executes model calls, so it is not a deterministic audit replay |
| GovSim, Casevo, ElectionSim | various | Single-paper governance or election simulations | Not maintained as frameworks |

## Persona-fidelity data and benchmarks

| Project | Licence | What it does | Difference |
|---|---|---|---|
| [Twin-2K-500](https://huggingface.co/datasets/LLM-Digital-Twin/Twin-2K-500) | CC BY 4.0 | 2,058 real US adults, about 500 questions, with a two-week retest | Real human ground truth, which our synthetic set lacks; personas come from survey answers rather than census attributes; ten US federal policy items, no municipal ones |
| Park et al., generative agent simulations of 1,000 people | mixed | Interview-based agents scored against the person's own retest | Individual data is not openly available; we use the retest-normalised idea |
| SubPOP, SimBench, GlobalOpinionQA | CC BY-NC-SA | Group-level opinion distributions | Non-commercial; group-level, not individual |
| PersonaGym and role-play benchmarks | MIT and others | Consistency of role-play | Ground truth is synthetic or judged by a model |

Our fidelity measure uses synthetic residents with hidden preferences, so the
right answer is known exactly and order and wording stability can be scored
against it. It does not show agreement with real people; Twin-2K-500 is the
place to look for that.
