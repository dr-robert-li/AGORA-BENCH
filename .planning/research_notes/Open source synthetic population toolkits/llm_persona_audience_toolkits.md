# Open-source LLM synthetic persona / synthetic audience toolkits and persona datasets (state as of 11 December 2026)

Method note for the report writer: stars, licences, last-push dates and release tags were read from the GitHub REST API and the Hugging Face Hub API on 2026-12-11; the cited repo or dataset URL is the source for those fields. "Licence" is the SPDX id GitHub detects unless stated otherwise. Paper facts come from arXiv abstract pages only (full papers were not read), so validation numbers are limited to what abstracts state.

## Which tools exist?

### Takeaway
There are roughly five families: (1) persona-simulation libraries for small panels and focus groups (TinyTroupe, Concordia, Sotopia, Althing/synthpanel), (2) survey and experiment runners (EDSL, Anamnesis, Anthology, the Twin-2K-500 pipeline, SSR), (3) large-scale society simulators (AgentSociety 2, OASIS, MiroFish, Y Social, SocioVerse, AgentTorch), (4) open persona datasets (NVIDIA Nemotron-Personas, PersonaHub, Twin-2K-500, Anthology backstories, the genagents GSS agent bank), and (5) fine-tuned "human-simulator" models and benchmarks (SubPOP, Centaur, Be.FM, SimBench). The actively maintained ones in late 2026 are TinyTroupe, Concordia, EDSL, AgentSociety 2, OASIS, Y Social, AgentTorch and the Nemotron-Personas series; the two Stanford repos and OpinionQA have not been touched since 2024.

### Cited Findings

#### A. Persona-simulation libraries (panels, interviews, focus groups, multi-agent conversation)

| Tool | Org | Licence | Stars | Last push / release | What it does |
|---|---|---|---|---|---|
| [TinyTroupe](https://github.com/microsoft/TinyTroupe) | Microsoft | MIT | 7,762 | pushed 2026-11-06; v0.7.0 on 2026-03-28 | "LLM-powered multiagent persona simulation for imagination enhancement and business insights": customer interviews, focus groups, market-research surveys, synthetic data generation |
| [Concordia](https://github.com/google-deepmind/concordia) | Google DeepMind | Apache-2.0 | 1,970 | pushed 2026-12-10; v2.4.0 on 2026-03-06 | "A library for generative social simulation" (game-master-mediated multi-agent simulation) |
| [Sotopia](https://github.com/sotopia-lab/sotopia) | CMU (sotopia-lab) | MIT | 352 | pushed 2026-06-05; v0.1.5 on 2025-12-07 | "Open-ended Social Learning Environment" (ICLR 2024 spotlight): two-agent social scenarios with goal-based evaluation |
| [Generative Agents](https://github.com/joonspk-research/generative_agents) | Stanford (Park et al. 2023) | Apache-2.0 | 22,476 | pushed 2024-08-05 (stale) | The original 25-agent "Smallville" simulacra codebase |
| [genagents](https://github.com/StanfordHCI/genagents) | Stanford HCI (Park et al. 2024) | MIT | 644 | pushed 2024-11-18 (stale) | Interview-grounded agents of real people; answers categorical, numerical and open questions |
| [Althing (PyPI: `synthpanel`)](https://github.com/DataViking-Tech/Althing) | DataViking-Tech | MIT | 3 | pushed 2026-10-15; PyPI 1.7.0 uploaded 2026-07-20 | "Run synthetic focus groups and user research panels using AI personas. CLI tool, Python library, any LLM"; includes an MCP server |
| [AI Town](https://github.com/a16z-infra/ai-town) | a16z-infra | MIT | 10,914 | pushed 2026-12-08 | Deployable starter kit for a virtual town of AI characters (entertainment-oriented, not a research instrument) |
| [GenSim](https://github.com/TangJiakai/GenSim) | academic (NAACL 2025 demo) | none detected | 89 | pushed 2024-12-14 (stale) | "General Social Simulation Platform with LLM based Agents" |

- TinyTroupe's README states it needs Azure OpenAI or OpenAI APIs, defaults to `gpt-5-mini`, and that `TinyPersonFactory` generates agents with a plan-based approach "allowing better sampling of larger populations". — [TinyTroupe](https://github.com/microsoft/TinyTroupe)
- TinyTroupe added `SimulationExperimentEmpiricalValidator`, which compares simulation results against real empirical data with t-tests and KS-tests, with example notebooks validated against real survey data (bottled gazpacho survey; a ranking task on AI story-telling devices). — [TinyTroupe](https://github.com/microsoft/TinyTroupe)
- The TinyTroupe paper (Salem et al., first submitted 13 July 2025, v3 dated 9 June 2026) says existing multi-agent tools lack "fine-grained personas, population sampling, experiment support, and integrated validation"; the abstract reports quantitative and qualitative evaluations including "preliminary experiments that use real human behavior as a control" but gives no figures. — [arXiv 2507.09788](https://arxiv.org/abs/2507.09788)
- genagents ships two things publicly: the agent architecture and a "Demographic Agent Bank" of over 3,000 agents built from General Social Survey (GSS) demographic information with fictional names and addresses. The bank of 1,000+ agents built from real interviews is not public "due to participant privacy concerns"; the authors said they planned a restricted research API. It requires an OpenAI API key. — [genagents](https://github.com/StanfordHCI/genagents)
- The Park et al. paper was revised as recently as 16 November 2026 (v4) under the title "AI Simulations Grounded in Rich Self-Reports Increase Accuracy and Reduce Distortion". Its abstract reports GSS accuracy of 60.4% for demographic-only simulation, 69.4% for interview simulation, 69.3% for survey simulation and 72.8% for interview plus survey, against participants' own two-week test-retest agreement of 79.5%. A fine-tuned open-weight model reached 75.2%. Surveys and interviews did not improve prediction of incentivized economic choices. — [arXiv 2411.10109](https://arxiv.org/abs/2411.10109)
- Althing's README says personas and instruments are plain YAML, every response is schema-validated with per-turn cost telemetry, and it supports ensembles; it points to a companion benchmark site, synthbench.org. — [Althing](https://github.com/DataViking-Tech/Althing)

#### B. Survey and experiment runners

| Tool | Org | Licence | Stars | Last push / release | What it does |
|---|---|---|---|---|---|
| [EDSL](https://github.com/expectedparrot/edsl) | Expected Parrot (YC F25) | MIT | 525 | pushed 2026-12-11 | "Design, conduct and analyze results of AI-powered surveys and experiments. Simulate social science and market research" |
| [Anamnesis](https://github.com/DavidMChan/Anamnesis) | UC Berkeley authors (EMNLP 2026 demo) | README badge says AGPLv3; GitHub reports NOASSERTION | 2 | pushed 2026-10-16 | Web platform for backstory-conditioned survey simulation for non-programmers |
| [Anthology](https://github.com/CannyLab/anthology) | CannyLab, UC Berkeley (EMNLP 2024) | BSD-3-Clause | 37 | pushed 2026-02-10 | "Virtual Personas for Language Models via an Anthology of Backstories"; config-driven survey scripts |
| [Digital-Twin-Simulation](https://github.com/tianyipeng-lab/Digital-Twin-Simulation) | Columbia authors (Twin-2K-500) | Apache-2.0 | 58 | pushed 2025-08-05 | Pipeline that turns each participant's survey answers into a text persona and batch-simulates new questions |
| [semantic-similarity-rating](https://github.com/pymc-labs/semantic-similarity-rating) | PyMC Labs (with Colgate-Palmolive co-authors) | GitHub reports Apache-2.0; README text says MIT | 273 | pushed 2026-10-23 | SSR: maps free-text LLM answers to Likert distributions via embedding similarity, for purchase-intent testing |
| [survey-simulations](https://github.com/skrsteski/survey-simulations) | academic (ACL 2026) | MIT | 1 | pushed 2026-09-25 | Code for "Valid Survey Simulations with Limited Human Data: The Roles of Prompting, Fine-Tuning, and Rectification" |
| [data-driven-personas](https://github.com/amazon-science/data-driven-personas) | Amazon Science | Apache-2.0 | 2 | pushed 2026-10-21 | Code for "Data-Driven Personas for Survey Simulation" |
| [SubPOP](https://github.com/JosephJeesungSuh/subpop) | UC Berkeley (ACL 2025) | BSD-3-Clause | 53 | pushed 2025-04-21 | Fine-tunes LLMs on survey response distributions to predict subpopulation opinion distributions |
| [OpinionQA](https://github.com/tatsu-lab/opinions_qa) | Stanford (tatsu-lab) | none detected | 124 | pushed 2024-05-02 (stale) | Benchmark comparing LLM opinion distributions with Pew American Trends Panel groups |
| [folktexts](https://github.com/socialfoundations/folktexts) | socialfoundations (MPI) | MIT | 30 | pushed 2026-07-07 | "Evaluate uncertainty, calibration, accuracy, and fairness of LLMs on real-world survey data" |
| [SurveySim](https://github.com/gaoyu06/SurveySim) | individual | GPL-3.0 | 3 | pushed 2026-04-12 | Web app: "AI-powered mock survey platform that uses LLMs to simulate respondent feedback" |
| [synthetic-consumer-research](https://github.com/AryamanSi17/synthetic-consumer-research) | individual | MIT | 15 | pushed 2026-12-05 | Agent Skill (Claude Code, Codex, Cursor) that simulates consumer surveys with LLM personas and scores purchase intent |
| [parastore](https://github.com/intellicia-public/parastore) | intellicia | MIT | 397 | pushed 2026-05-21 | "Draw a store, generate LLM personas, and watch them shop": 3D sandbox for synthetic-consumer experiments |

- EDSL's README describes it as "an MIT-licensed Python library for surveys and simulations"; features listed include comparing models on the same survey, AI-led qualitative interviews alongside rating questions, order-effect tests (shuffled choices, reversed scales, question pools) and experimental shared-state markets/quotas. — [EDSL](https://github.com/expectedparrot/edsl)
- EDSL has two execution modes: remote inference on the Expected Parrot server (with caching) and local execution with the user's own provider keys. — [EDSL README](https://raw.githubusercontent.com/expectedparrot/edsl/main/README.md)
- Anamnesis implements the Anthology and Alterity backstory frameworks, samples from a pool of 34,907 backstories, supports open-ended generation, probabilistic demographic resampling and image/audio surveys, and requires an OpenRouter key or a vLLM endpoint plus Supabase and Docker. — [Anamnesis repo](https://github.com/DavidMChan/Anamnesis); [arXiv 2607.10628](https://arxiv.org/abs/2607.10628)
- Anamnesis validation: two case studies (segments of Pew American Trends Panel on political typology and biomedical issues; New Yorker Caption Contest preferences), with authors reporting closer agreement to real survey data than persona-prompting baselines. — [arXiv 2607.10628](https://arxiv.org/abs/2607.10628)
- Anthology shares approximately 10,000 pre-generated backstories on Hugging Face under BSD-3-Clause. — [Anthology](https://github.com/CannyLab/anthology); [anthology_backstory dataset](https://huggingface.co/datasets/SuhongMoon/anthology_backstory)
- SSR paper (Maier et al., October 2025): tested on 57 personal-care product surveys with 9,300 human responses; reports 90% of human test-retest reliability and KS similarity above 0.85. — [arXiv 2510.08338](https://arxiv.org/abs/2510.08338)
- SubPOP reports that fine-tuning on its survey dataset "reduces the distributional gap between human-LLM predictions by up to 46%"; the dataset is CC BY-NC-SA 4.0 and gated (manual approval). — [SubPOP](https://github.com/JosephJeesungSuh/subpop); [jjssuh/subpop](https://huggingface.co/datasets/jjssuh/subpop)
- Argyle et al., "Out of One, Many: Using Language Models to Simulate Human Samples" (Political Analysis): replication files with "the full data and code necessary to replicate the findings for each of the three studies" are linked from a co-author's page. — [BYU publication page](https://joshuagubler.byu.edu/publications/out-of-one-many-using-language-models-to-simulate-human-samples)
- Polypersona (arXiv, December 2025) pairs persona-conditioned small models with fidelity, diversity and persona-coherence metrics and states its implementation is released as an open-source toolkit; the authors frame it as augmenting, not replacing, real respondents. — [arXiv 2512.14562](https://arxiv.org/html/2512.14562v1)

#### C. Large-scale society and social-media simulators

| Tool | Org | Licence | Stars | Last push / release | What it does |
|---|---|---|---|---|---|
| [AgentSociety (now AgentSociety 2)](https://github.com/tsinghua-fib-lab/AgentSociety) | Tsinghua FIB-lab | Apache-2.0, except a `commercial` folder | 1,446 | pushed 2026-12-10; agentsociety2-v2.12.0 on 2026-11-24 | "LLM-native agent simulation platform designed for social science research"; Ray-based runtime, MCP support |
| [OASIS](https://github.com/camel-ai/oasis) | CAMEL-AI | Apache-2.0 | 5,519 | pushed 2026-12-07; v0.2.6 on 2026-11-02 | Social-media simulator (Twitter/X and Reddit style) "with One Million Agents" |
| [MiroFish](https://github.com/666ghj/MiroFish) | individual/community | AGPL-3.0 | 88,058 | pushed 2026-10-16; v0.1.2 on 2026-03-07 | "Swarm Intelligence Engine, Predicting Anything": builds a persona population from seed documents and simulates reactions; engine is OASIS |
| [Y Social](https://github.com/YSocialTwin/YSocial) | YSocialTwin (academic) | GPL-3.0 (interface template licensed separately) | 39 | pushed 2026-12-01; v4.1.0 on 2026-11-30 | "AI-driven Social Media Digital Twin powered by LLMs for Computational Social Science" |
| [SocioVerse](https://github.com/FudanDISC/SocioVerse) | Fudan DISC | Apache-2.0 | 225 | pushed 2026-02-08 | "World model for social simulation" with a pool of 10 million real-world users |
| [AgentTorch](https://github.com/AgentTorch/AgentTorch) | MIT Media Lab authors | AGPL-3.0; commercial licence on request | 664 | pushed 2026-11-15; no GitHub releases | "Large population models": differentiable ABM over millions of agents with LLM-described behaviour |
| [OpenCity](https://github.com/tsinghua-fib-lab/OpenCity) | Tsinghua FIB-lab | none detected | 15 | pushed 2026-05-27 | "Scalable Platform to Simulate Urban Activities with Massive LLM Agents" |

- AgentSociety 2 (arXiv, 11 June 2026, revised 15 July 2026) runs two roles in one runtime: "AI social scientists" (literature grounding, hypothesis generation, experiment design, simulation, interpretation, drafting) and "silicon participants". The abstract describes seven illustrative studies from lab experiments to social-media dynamics to urban scenarios and claims reproduction of "major qualitative patterns from prior studies"; no quantitative metrics in the abstract. — [arXiv 2607.11895](https://arxiv.org/abs/2607.11895)
- The AgentSociety README marks v1 documentation as "legacy" and recommends AgentSociety 2 (`pip install agentsociety2`). — [AgentSociety](https://github.com/tsinghua-fib-lab/AgentSociety)
- OASIS paper: models "up to one million users", with dynamic social networks, follow/comment actions and interest-based and hot-score recommenders; replicates information spreading, group polarization and herd effects on X and Reddit. — [arXiv 2411.11581](https://arxiv.org/abs/2411.11581)
- MiroFish extracts "seed information from the real world (such as breaking news, policy drafts, or financial signals)", then does entity-relationship extraction, persona generation and agent configuration; it credits OASIS as its simulation engine and requires a Zep Cloud API key for memory. — [MiroFish](https://github.com/666ghj/MiroFish)
- Y Social agents have demographics (age, gender, nationality, language, education), personality (political leaning, toxicity level, interests) and activity distributions (Uniform, Poisson, Geometric, Zipf); users can interview and chat with agents. — [Y Social](https://github.com/YSocialTwin/YSocial)
- SocioVerse (arXiv April 2025, v3 July 2025): pool of 10 million real individuals, four alignment components (environment, users, interaction mechanisms, behavioural patterns), simulations in politics, news and economics; abstract claims "diversity, credibility, and representativeness" without metrics. A SocioVerse dataset is on Hugging Face under Apache-2.0. — [arXiv 2504.10157](https://arxiv.org/abs/2504.10157); [Lishi0905/SocioVerse](https://huggingface.co/datasets/Lishi0905/SocioVerse)
- AgentTorch's "LLM archetypes" technique "balances behavioral complexity with computational efficiency"; the paper's COVID-19 case study simulates "8.4 million agents representing New York City". — [arXiv 2409.10568](https://arxiv.org/abs/2409.10568)

#### D. Openly released persona datasets

| Dataset | Org | Licence | Size | Last modified | Grounding |
|---|---|---|---|---|---|
| [Nemotron-Personas-USA](https://huggingface.co/datasets/nvidia/Nemotron-Personas-USA) | NVIDIA | CC BY 4.0 | 1M records, 6M persona descriptions, 0.94B tokens | 2025-12-16 | US Census Bureau American Community Survey aggregates |
| [Nemotron-Personas-Japan](https://huggingface.co/datasets/nvidia/Nemotron-Personas-Japan), [-India](https://huggingface.co/datasets/nvidia/Nemotron-Personas-India), [-Singapore](https://huggingface.co/datasets/nvidia/Nemotron-Personas-Singapore), [-Brazil](https://huggingface.co/datasets/nvidia/Nemotron-Personas-Brazil), [-France](https://huggingface.co/datasets/nvidia/Nemotron-Personas-France), [-Korea](https://huggingface.co/datasets/nvidia/Nemotron-Personas-Korea) | NVIDIA | CC BY 4.0 (each) | not checked per country | 2025-12 to 2026-06 | national statistics (per card family) |
| [Nemotron-Personas-El-Salvador](https://huggingface.co/datasets/nvidia/Nemotron-Personas-El-Salvador), [-Belgium](https://huggingface.co/datasets/nvidia/Nemotron-Personas-Belgium), [-Vietnam](https://huggingface.co/datasets/nvidia/Nemotron-Personas-Vietnam), [-UK](https://huggingface.co/datasets/nvidia/Nemotron-Personas-UK), [-Germany](https://huggingface.co/datasets/nvidia/Nemotron-Personas-Germany) | NVIDIA | not checked individually | not checked | 2026-06 to 2026-10 (newest: UK and Germany, 2026-10-20) | not checked |
| [Nemotron-Personas-Finance-Japan](https://huggingface.co/datasets/nvidia/Nemotron-Personas-Finance-Japan) | NVIDIA | CC BY 4.0 | 1M records, 9 personas per record (9M), 1.5B tokens, 49 columns | 2026-11-09 | Japanese census plus the 2019 National Survey of Family Income, Consumption and Wealth |
| [Twin-2K-500](https://huggingface.co/datasets/LLM-Digital-Twin/Twin-2K-500) | Columbia authors (Toubia, Gui, Peng et al.) | CC BY 4.0 | 2,058 US participants, about 500 questions, 4 waves | 2026-03-28 | real survey answers from a representative US panel |
| [PersonaHub](https://huggingface.co/datasets/proj-persona/PersonaHub) | Tencent AI Lab | data CC BY-NC-SA 4.0; code MIT per README badge (no LICENSE file detected by GitHub) | 200,000 personas preview; 370M "elite personas" released 2025-02-18 | 2025-09-26 | LLM-invented from web text |
| [FinePersonas-v0.1](https://huggingface.co/datasets/argilla/FinePersonas-v0.1) | Argilla | Llama 3 licence | not checked | 2024-12-11 | LLM-generated |
| [Anthology backstories](https://huggingface.co/datasets/SuhongMoon/anthology_backstory) | UC Berkeley | BSD-3-Clause | about 10,000 backstories | 2025-06-12 | LLM-generated life narratives, then matched to demographics |
| genagents GSS agent bank (in [repo](https://github.com/StanfordHCI/genagents)) | Stanford HCI | MIT (repo) | over 3,000 agents | 2024-11 | GSS demographic records with fictional names |
| [German General Personas](https://github.com/germanpersonas/German-General-Personas) | academic | none detected | 5,246 personas | 2026-01-22 | built from a representative German population survey sample |
| [SimBench](https://huggingface.co/datasets/pitehu/SimBench) | academic | CC BY-NC-SA 4.0 | not checked | 2025-10-27 | benchmark of human response distributions for simulation |

- Nemotron-Personas-USA is "grounded in distributions of self-reported demographic data in the US Census", produced with NeMo Data Designer using "a proprietary Probabilistic Graphical Model (PGM)" plus the Apache-2.0 `openai/gpt-oss-120b` model; the update raised it from 100k to 1M records and replaced `mistralai/Mixtral-8x22B-v0.1`. Fields include sex, age, marital status, education, occupation, city, state and zipcode, covering 50 states plus Puerto Rico and Virgin Islands. Names, addresses and enterprise-relevant persona fields (finance, healthcare) are excluded from the open release. — [Nemotron-Personas-USA card](https://huggingface.co/datasets/nvidia/Nemotron-Personas-USA)
- The Nemotron card states its intended use as improving diversity of synthetic data, mitigating bias and preventing model collapse for "Sovereign AI" and LLM training; the later Finance-Japan card adds "user simulation" to the list. — [USA card](https://huggingface.co/datasets/nvidia/Nemotron-Personas-USA); [Finance-Japan card](https://huggingface.co/datasets/nvidia/Nemotron-Personas-Finance-Japan)
- Nemotron-Personas-Finance-Japan was produced with the open-source PGM library NeMo SDG-PGMs and a model the card names as `gemma-4-31B-it` (Apache-2.0 per the card). — [Finance-Japan card](https://huggingface.co/datasets/nvidia/Nemotron-Personas-Finance-Japan)
- Twin-2K-500 contains full persona files (text, summary, JSON per participant), wave splits, a question catalogue with human responses, LLM simulation results (GPT-4.1, GPT-4.1-mini) and anonymized raw Qualtrics data. Waves 1-3 covered demographics, psychological scales, cognitive questions, economic preferences and behavioural-economics experiments; wave 4 repeated the heuristics-and-biases experiments for a test-retest baseline. Participants averaged 2.42 hours each. — [Twin-2K-500 card](https://huggingface.co/datasets/LLM-Digital-Twin/Twin-2K-500); [arXiv 2505.17479](https://arxiv.org/abs/2505.17479)
- PersonaHub's README says the released data was generated by GPT-4, Llama-3 and Qwen and "is intended for research purposes only". — [persona-hub](https://github.com/tencent-ailab/persona-hub)

#### E. Fine-tuned human-simulator models (adjacent)

- Centaur: code repo Apache-2.0 (264 stars, pushed 2025-07-01); model weights under the Llama 3.1 licence. — [repo](https://github.com/marcelbinz/Llama-3.1-Centaur-70B); [model](https://huggingface.co/marcelbinz/Llama-3.1-Centaur-70B)
- Be.FM-8B: Llama 3.1 licence, gated (auto-approval), last modified 2025-07-24. — [befm/Be.FM-8B](https://huggingface.co/befm/Be.FM-8B)
- SocSci210 dataset: on Hugging Face with no licence tag, last modified 2025-09-09. — [socratesft/SocSci210](https://huggingface.co/datasets/socratesft/SocSci210)
- A community LoRA adapter trained on Twin-2K-500 exists (`chi10969/twin2k-qwen2.5-0.5b-lora`), listed on the dataset page. — [Twin-2K-500 card](https://huggingface.co/datasets/LLM-Digital-Twin/Twin-2K-500)

### Inferences
- The field split in 2025-2026 into "survey-shaped" tools (EDSL, Anamnesis, SSR, Twin-2K-500) and "society-shaped" tools (OASIS, AgentSociety 2, MiroFish). The second group has far more stars (MiroFish 88k, OASIS 5.5k) but its published validation is qualitative pattern-matching, while the first group reports numeric agreement with human data.
- Star count does not track evidence: MiroFish is the most-starred project by a factor of ten and no validation evidence was found for it; SSR (273 stars) and Twin-2K-500 (58 stars for the code) have the most concrete human-comparison numbers.
- There is a long tail of 2026 single-author repos (most with 0-15 stars) doing persona-prompted surveys; several are packaged as agent skills or MCP servers rather than libraries, which is a 2026 packaging trend.

### Gaps
- Record counts and licences for the newer Nemotron-Personas country datasets (El Salvador, Belgium, Vietnam, UK, Germany) were not read from their cards; only existence and last-modified dates were confirmed.
- OpinionQA's data licence could not be established: the repo has no licence file and a search did not surface terms. Whether Argyle et al.'s replication archive is on Harvard Dataverse was not confirmed (only the author-page link was found).
- No repo URL was found for the Polypersona toolkit; only a third-party replication repo exists ([huikangjiang06/Polypersona_Replication_AND_MRP](https://github.com/huikangjiang06/Polypersona_Replication_AND_MRP)).
- DeepPersona ([thzva/Deeppersona](https://github.com/thzva/Deeppersona), 20 stars, no licence, pushed 2026-11-26) and PersonaGym ([repo](https://github.com/vsamuel2003/PersonaGym), MIT, EMNLP 2025, an evaluation benchmark) were found but not examined.
- No open-source clone of the commercial "Synthetic Users" product with meaningful adoption was found; the closest are Althing/synthpanel and small repos such as [seth-cohen18/synthetic-society](https://github.com/seth-cohen18/synthetic-society) (1 star).
- Full papers were not read, so validation figures in paper bodies (for example Twin-2K-500 individual-level accuracy, AgentTorch calibration results, SocioVerse election-prediction accuracy) are missing here.

## Which ground personas in real population statistics, and which let the user bring their own population?

### Takeaway
Only the NVIDIA Nemotron-Personas series is census-grounded at national scale with an open licence; Twin-2K-500, genagents, SocioVerse and German General Personas are grounded in real individuals' survey, interview or social-media data instead. Nearly every toolkit lets the user supply their own personas as structured traits or text, but only NeMo Data Designer (with SDG-PGMs) is an open tool for building a statistically grounded population from the user's own marginals or seed data.

### Cited Findings
- Census / national-statistics grounded: Nemotron-Personas-USA uses CC0 aggregated statistics from the American Community Survey; Finance-Japan uses Statistics Bureau of Japan census data plus a national household-finance survey. — [USA card](https://huggingface.co/datasets/nvidia/Nemotron-Personas-USA); [Finance-Japan card](https://huggingface.co/datasets/nvidia/Nemotron-Personas-Finance-Japan)
- Real-survey grounded (individual level): Twin-2K-500 personas are each participant's own answers to about 500 questions. — [Twin-2K-500 card](https://huggingface.co/datasets/LLM-Digital-Twin/Twin-2K-500)
- Real-interview grounded: genagents' main agents come from two-hour qualitative interviews (not public); the public bank is GSS demographics. — [genagents](https://github.com/StanfordHCI/genagents)
- Real social-media-user grounded: SocioVerse's 10M-user pool. — [arXiv 2504.10157](https://arxiv.org/abs/2504.10157)
- Survey-distribution grounded (group level): SubPOP fine-tunes on subpopulation response distributions; OpinionQA and Anamnesis compare against Pew ATP. — [SubPOP](https://github.com/JosephJeesungSuh/subpop); [arXiv 2607.10628](https://arxiv.org/abs/2607.10628)
- Backstory-grounded with demographic matching: Anthology generates backstories from LLMs and then surveys each backstory's demographics (age, education, gender, race, income) so it can be matched to a target population; Anamnesis adds "probabilistic demographic resampling". — [Anthology](https://github.com/CannyLab/anthology); [arXiv 2607.10628](https://arxiv.org/abs/2607.10628)
- Invented by LLM: PersonaHub, FinePersonas, TinyTroupe's `TinyPersonFactory` (LLM-generated from a text description of the population), MiroFish (personas generated from entities extracted from seed documents). — [persona-hub](https://github.com/tencent-ailab/persona-hub); [TinyTroupe](https://github.com/microsoft/TinyTroupe); [MiroFish](https://github.com/666ghj/MiroFish)
- Bring-your-own population:
  - EDSL: agents are built from arbitrary traits and grouped into an `AgentList`. — [EDSL README](https://raw.githubusercontent.com/expectedparrot/edsl/main/README.md)
  - TinyTroupe: personas can be specified in detail (nationality, age, occupation, personality, beliefs, behaviours) or sampled by factory. — [arXiv 2507.09788](https://arxiv.org/abs/2507.09788)
  - Althing/synthpanel: personas and instruments are plain YAML. — [Althing](https://github.com/DataViking-Tech/Althing)
  - Digital-Twin-Simulation: scripts convert persona data to text and combine personas with questions, so the same pipeline can take another respondent file. — [Digital-Twin-Simulation](https://github.com/tianyipeng-lab/Digital-Twin-Simulation)
  - NeMo Data Designer (Apache-2.0, 2,453 stars, pushed 2026-12-10): "Generate high-quality synthetic data from scratch or from seed data". NeMo SDG-PGMs (Apache-2.0, 16 stars, pushed 2026-05-29) is "a user-friendly Python library for building probabilistic graphical models (PGMs) to generate synthetic data". — [DataDesigner](https://github.com/NVIDIA-NeMo/DataDesigner); [SDG-PGMs](https://github.com/NVIDIA-NeMo/SDG-PGMs)
  - Amazon's data-driven-personas builds personas from external behavioural sources; the code is released but not the raw user-level traces or record-linked personas. — [arXiv 2610.05828](https://arxiv.org/pdf/2610.05828)
- Small census-grounded community projects exist for other countries, for example Korean census distributions for "pre-survey market hypothesis testing" (1 star) and Spanish CIS survey personas validated against the 2026 general election (0 stars). — [Choihello/synth-persona](https://github.com/Choihello/synth-persona); [sgarciba/synthetic-electorate-es](https://github.com/sgarciba/synthetic-electorate-es)
- A caution from the literature surfaced in search: scalable persona-generation methods have been found "significantly biased and non-representative of the real-world distribution", and synthetic personas "frequently regress toward the mean". — [arXiv 2512.14562](https://arxiv.org/html/2512.14562v1); [German General Personas paper](https://arxiv.org/html/2511.21722v1)

### Inferences
- "Census-grounded" in Nemotron-Personas means the structured attributes follow census joint distributions; the narrative persona text is LLM-written on top. Attitudes, preferences and behaviours are therefore invented, not measured. The dataset's stated purpose is training-data diversity, not opinion prediction, and no human-response validation was found for it.
- The NVIDIA PGM for the USA dataset is described as proprietary, while the later Finance-Japan card names an open-source PGM library. This suggests the pipeline became reproducible with open components during 2026, but it was not verified that SDG-PGMs ships the country-specific models.
- No open toolkit was found that takes a firmographic or customer-base table and produces a weighted persona population end to end; users would combine a population synthesizer (Data Designer/SDG-PGMs or classical methods) with a runner (EDSL, TinyTroupe, own code).

### Gaps
- AgentTorch's population construction from census data is not described in the abstract or README lines read; it could not be confirmed here.
- AgentSociety 2's persona construction method is not described in its abstract.
- Whether EDSL has a built-in loader that converts a human survey file into an agent list was not confirmed from sources read.
- Which German survey underlies German General Personas (and its licence) was not confirmed.

## Which support running many stimuli/conditions across a large population?

### Takeaway
EDSL is the only mature open library designed as a generic survey/experiment runner (questions, scenarios, agents and models crossed, with caching and randomization). Anamnesis and the Twin-2K-500 pipeline are narrower batch survey runners; TinyTroupe supports experiments at panel scale; the society simulators scale in agent count but run one evolving scenario rather than a crossed design.

### Cited Findings
- EDSL: designed for surveys and experiments; supports comparing "hundreds of models" on the same questions, randomization of choice order, scale reversal and question pools with results recording what each interview received; LLM calls are cached automatically. — [EDSL](https://github.com/expectedparrot/edsl); [EDSL README](https://raw.githubusercontent.com/expectedparrot/edsl/main/README.md)
- Anamnesis: runs surveys end to end against a sampled subset of 34,907 backstories with demographic filters and resampling. — [Anamnesis](https://github.com/DavidMChan/Anamnesis)
- Anthology: config-driven survey scripts with a `num_workers` parallelism option. — [Anthology](https://github.com/CannyLab/anthology)
- Digital-Twin-Simulation: shell scripts run "batch simulations for multiple personas", from a 5-persona test to all 2,058. — [Digital-Twin-Simulation](https://github.com/tianyipeng-lab/Digital-Twin-Simulation)
- SSR: validated across 57 product-concept surveys, i.e. a many-stimuli purchase-intent design. — [arXiv 2510.08338](https://arxiv.org/abs/2510.08338)
- TinyTroupe: paper lists "experiment support" and "population sampling" as design goals; agents are generated in parallel. — [arXiv 2507.09788](https://arxiv.org/abs/2507.09788); [TinyTroupe](https://github.com/microsoft/TinyTroupe)
- Althing/synthpanel: panel runs, ensembles and a "sampling mode"; a no-key quick poll is limited to 3 personas. — [Althing](https://github.com/DataViking-Tech/Althing)
- Scale ceilings claimed by simulators: OASIS up to 1,000,000 agents (README benchmarks 100, 1,000 and 10,000 agents by model); AgentTorch 8.4 million agents via archetypes; SocioVerse 10 million user pool; Nemotron-Personas-USA 1M records available as a population to draw from. — [OASIS](https://github.com/camel-ai/oasis); [arXiv 2409.10568](https://arxiv.org/abs/2409.10568); [arXiv 2504.10157](https://arxiv.org/abs/2504.10157); [USA card](https://huggingface.co/datasets/nvidia/Nemotron-Personas-USA)
- AgentSociety 2 runs on "a scalable Ray-based runtime". — [AgentSociety](https://github.com/tsinghua-fib-lab/AgentSociety)

### Inferences
- AgentTorch reaches millions of agents because one LLM call serves an archetype (a group of similar agents) rather than each agent; this trades individual heterogeneity for scale and is not the same thing as a million independent LLM respondents.
- For an "N personas x M stimuli x K conditions" design, cost and throughput are dominated by the inference backend, not the framework. None of the sources read gives throughput figures for crossed survey designs on local hardware.

### Gaps
- No published benchmark was found comparing these runners on throughput (responses per hour) or cost for large crossed designs.
- EDSL's practical upper limit on agents x scenarios per job was not found.

## Which work with local open-weight models and adapters rather than only hosted APIs?

### Takeaway
Local serving is well supported in Concordia, Y Social, OASIS, EDSL, Anamnesis and PersonaHub's demo; TinyTroupe's is explicitly experimental; genagents, Sotopia and the original Generative Agents are documented as OpenAI-only. Almost none of the frameworks handle fine-tuning or LoRA adapters themselves: adapter work lives in separate research code (SubPOP, Park et al.'s fine-tuned model, the ACL 2026 survey-simulations repo, Centaur, Be.FM) and is served to the frameworks through an OpenAI-compatible endpoint.

### Cited Findings
- Concordia ships language-model wrappers for Ollama, vLLM, Hugging Face, Together, Mistral, Groq, Amazon, Google, OpenAI and LangChain in `concordia/contrib/language_models`. — [Concordia](https://github.com/google-deepmind/concordia)
- Y Social: "Ollama, vLLM or any OpenAI-compatible server, with different models for different populations and per-user settings"; the LLM server runs outside the Docker image. — [Y Social](https://github.com/YSocialTwin/YSocial)
- OASIS: the repo includes `examples/twitter_simulation_vllm.py` and a models documentation page; the quick start uses an OpenAI key. — [OASIS](https://github.com/camel-ai/oasis)
- EDSL: the `edsl/inference_services/services` directory contains `ollama_service.py` and `openai_compatible_service.py` alongside OpenAI, Anthropic, Google, Bedrock, Azure, Groq, Mistral, Together, DeepInfra, OpenRouter, xAI and others; the README says users can "connect a local model server". — [EDSL](https://github.com/expectedparrot/edsl)
- Anamnesis: unified client for OpenRouter and vLLM. — [Anamnesis](https://github.com/DavidMChan/Anamnesis)
- PersonaHub: demo scripts for both GPT-4o and "open-sourced models (vllm)". — [persona-hub](https://github.com/tencent-ailab/persona-hub)
- TinyTroupe: "experimental/limited Ollama support"; its guide says it is "developed primarily following OpenAI models" and "might not work as expected" with others. — [TinyTroupe](https://github.com/microsoft/TinyTroupe); [Ollama guide](https://github.com/microsoft/TinyTroupe/blob/main/docs/guides/ollama.md)
- AgentSociety 2: needs "an LLM API key (OpenAI, Anthropic, or any litellm-supported provider)" and exposes a configurable `AGENTSOCIETY_LLM_API_BASE`. — [AgentSociety](https://github.com/tsinghua-fib-lab/AgentSociety)
- MiroFish: "supports any LLM API with OpenAI SDK format"; recommends Alibaba `qwen-plus`; also depends on Zep Cloud. — [MiroFish](https://github.com/666ghj/MiroFish)
- Althing/synthpanel: "Bring your own LLM key - Claude, OpenAI, Gemini, or local." — [Althing](https://github.com/DataViking-Tech/Althing)
- genagents: requires "an OpenAI API key with access to GPT-4 or GPT-3.5-turbo models". Sotopia's README lists `OPENAI_API_KEY` as required. — [genagents](https://github.com/StanfordHCI/genagents); [Sotopia](https://github.com/sotopia-lab/sotopia)
- Fine-tuning evidence: a fine-tuned open-weight model reached 75.2% GSS accuracy versus 72.8% for the best prompted interview-plus-survey condition (retest ceiling 79.5%), but did not reduce hyper-rationality in economic games. — [arXiv 2411.10109](https://arxiv.org/abs/2411.10109)
- SubPOP provides fine-tuning scripts and released weights (for example `jjssuh/llama-2-7b-subpop`, Llama 2 licence). — [SubPOP](https://github.com/JosephJeesungSuh/subpop); [model](https://huggingface.co/jjssuh/llama-2-7b-subpop)
- The ACL 2026 survey-simulations repo compares prompting, fine-tuning and post-hoc rectification with limited human data and releases all code and data. — [survey-simulations](https://github.com/skrsteski/survey-simulations); [arXiv 2510.11408](https://arxiv.org/html/2510.11408v2)
- The Nemotron-Personas datasets themselves were generated with open-weight models (`gpt-oss-120b` for USA). — [USA card](https://huggingface.co/datasets/nvidia/Nemotron-Personas-USA)

### Inferences
- Any framework that accepts an OpenAI-compatible base URL (AgentSociety 2 via litellm, MiroFish, EDSL's `openai_compatible_service`, Y Social) can in practice be pointed at vLLM or Ollama serving a LoRA-adapted model; the adapter is a serving-side concern. This was not tested here.
- No framework found offers per-persona or per-segment adapter routing as a first-class feature. Y Social's "different models for different populations" is the closest documented capability.
- The strongest published accuracy gains in 2025-2026 come from fine-tuning on human response data (SubPOP's 46% gap reduction, Park et al.'s 75.2%), not from richer prompting alone, which favours local open-weight setups.

### Gaps
- Sotopia local-model support was not confirmed either way beyond the README's OpenAI requirement.
- AgentTorch's LLM backend options were not identified from the README lines read.
- Whether MiroFish's Zep dependency can be replaced with a local memory store was not checked.
- No source was found documenting LoRA training inside TinyTroupe, EDSL, Concordia, OASIS or AgentSociety.

## What licences apply (code and data)?

### Takeaway
Most code is permissive (MIT or Apache-2.0), but four notable projects are copyleft (AgentTorch and MiroFish AGPL-3.0, Anamnesis AGPLv3 per its README, Y Social GPL-3.0). For data, NVIDIA Nemotron-Personas and Twin-2K-500 are CC BY 4.0 (commercial use allowed), while PersonaHub, SubPOP and SimBench are CC BY-NC-SA 4.0 (non-commercial) and fine-tuned simulator models inherit Llama licences.

### Cited Findings
- MIT (code): TinyTroupe, EDSL, genagents, Sotopia, Althing/synthpanel, AI Town, folktexts, survey-simulations, PersonaGym. — [TinyTroupe](https://github.com/microsoft/TinyTroupe); [EDSL](https://github.com/expectedparrot/edsl); [genagents](https://github.com/StanfordHCI/genagents); [Sotopia](https://github.com/sotopia-lab/sotopia); [Althing](https://github.com/DataViking-Tech/Althing); [AI Town](https://github.com/a16z-infra/ai-town)
- Apache-2.0 (code): Concordia, Generative Agents, OASIS, SocioVerse, Digital-Twin-Simulation, NeMo Data Designer, SDG-PGMs, amazon data-driven-personas, Centaur code. AgentSociety is Apache-2.0 "except for the `packages/agentsociety/agentsociety/commercial` folder". — [Concordia](https://github.com/google-deepmind/concordia); [OASIS](https://github.com/camel-ai/oasis); [AgentSociety](https://github.com/tsinghua-fib-lab/AgentSociety); [DataDesigner](https://github.com/NVIDIA-NeMo/DataDesigner)
- BSD-3-Clause: Anthology, SubPOP code. — [Anthology](https://github.com/CannyLab/anthology); [SubPOP](https://github.com/JosephJeesungSuh/subpop)
- AGPL-3.0: AgentTorch ("Any modifications or derivative works must also be licensed under AGPL-3.0"; commercial licence available on request) and MiroFish. — [AgentTorch](https://github.com/AgentTorch/AgentTorch); [MiroFish](https://github.com/666ghj/MiroFish)
- GPL-3.0: Y Social business logic (interface template licensed separately by Friendkit), YClient, SurveySim. — [Y Social](https://github.com/YSocialTwin/YSocial); [SurveySim](https://github.com/gaoyu06/SurveySim)
- Conflicting or missing licence signals: Anamnesis (README badge AGPLv3, GitHub detects NOASSERTION); semantic-similarity-rating (GitHub detects Apache-2.0, README says MIT); persona-hub code (README badge MIT, no licence detected by GitHub); OpinionQA, GenSim, German General Personas, DeepPersona, OpenCity (no licence detected). — [Anamnesis](https://github.com/DavidMChan/Anamnesis); [SSR](https://github.com/pymc-labs/semantic-similarity-rating); [persona-hub](https://github.com/tencent-ailab/persona-hub); [OpinionQA](https://github.com/tatsu-lab/opinions_qa)
- Data, CC BY 4.0: Nemotron-Personas USA, Japan, India, Singapore, Brazil, France, Korea, Finance-Japan ("The data may be freely used to train any model"); Twin-2K-500. — [USA card](https://huggingface.co/datasets/nvidia/Nemotron-Personas-USA); [Twin-2K-500](https://huggingface.co/datasets/LLM-Digital-Twin/Twin-2K-500)
- Data, CC BY-NC-SA 4.0: PersonaHub, SubPOP dataset (gated), SimBench. — [PersonaHub](https://huggingface.co/datasets/proj-persona/PersonaHub); [SubPOP data](https://huggingface.co/datasets/jjssuh/subpop); [SimBench](https://huggingface.co/datasets/pitehu/SimBench)
- Data, other: SocioVerse and OASIS datasets Apache-2.0; Anthology backstories BSD-3-Clause; FinePersonas under the Llama 3 licence; Sotopia dataset tagged only "cc". — [SocioVerse data](https://huggingface.co/datasets/Lishi0905/SocioVerse); [oasis-dataset](https://huggingface.co/datasets/echo-yiyiyi/oasis-dataset); [FinePersonas](https://huggingface.co/datasets/argilla/FinePersonas-v0.1); [cmu-lti/sotopia](https://huggingface.co/datasets/cmu-lti/sotopia)
- Models: Centaur and Be.FM-8B under the Llama 3.1 licence; SubPOP Llama-2 weights under the Llama 2 licence. — [Centaur](https://huggingface.co/marcelbinz/Llama-3.1-Centaur-70B); [Be.FM](https://huggingface.co/befm/Be.FM-8B)

### Inferences
- A commercially usable, permissively licensed stack exists: Nemotron-Personas (CC BY 4.0) or Twin-2K-500 (CC BY 4.0) as population, with EDSL, TinyTroupe or Concordia (MIT/Apache-2.0) as runner. Building on AgentTorch, MiroFish, Y Social or Anamnesis code would impose copyleft obligations, and AGPL extends them to network-served use.
- PersonaHub's non-commercial data licence plus its "research purposes only" statement makes it unsuitable as a base for a commercial audience product, despite its scale.
- Where GitHub's detected licence and the README disagree (SSR, Anamnesis), the LICENSE file in the repo should be read before reuse.

### Gaps
- Licences of the five newest Nemotron-Personas country datasets were not read individually.
- Licence terms of the underlying human data inside some datasets (Pew ATP in OpinionQA/SubPOP, GSS in genagents) were not examined; these sources have their own terms of use.

## What notable closed/commercial products exist (for contrast)?

### Takeaway
Commercial synthetic-audience products attracted very large funding in 2025-2026, led by Simile (from the Stanford generative-agents authors' line of work) and Aaru; their accuracy claims are self-reported.

### Cited Findings
- Simile: builds AI simulations ("agentic twins") of real consumers; raised $100M in February 2026 and a $200M Series B at a $2B valuation on 30 July 2026, led by Greenoaks. — [SiliconANGLE](https://siliconangle.com/2026/02/12/ai-digital-twin-startup-simile-raises-100m-funding/); [The Next Web](https://thenextweb.com/news/simile-200-million-agentic-twins-ai-market-research); [Dealroom](https://dealroom.co/news/142224-simile-raises-200m-series-b-at-2b-valuation-to-survey-ai-twins-of-consum/)
- Aaru: synthetic-research startup; Series A in December 2025 at a reported $1B "headline" valuation, with some investors entering on different terms. — [TechCrunch](https://techcrunch.com/2025/12/05/ai-synthetic-research-startup-aaru-raised-a-series-a-at-a-1b-headline-valuation)
- Helm, Artificial Societies and Rehearsals are named alongside Aaru as Simile's rivals. — [The Star](https://www.thestar.com.my/tech/tech-news/2026/07/31/to-know-what-your-customers-think-just-ask-their-ai-twins)
- Vectorial AI: raised a $3M seed to simulate consumers with AI. — [Dealroom](https://app.dealroom.co/news/note/vectorial-raises-3m-seed-to-simulate-consumers-with-ai)
- Expected Parrot: YC F25 company behind EDSL; sells hosted inference (one key for OpenAI, Anthropic and Google models) around the MIT library. — [EDSL](https://github.com/expectedparrot/edsl)
- Synthetic Users and Artificial Societies are cited by the Anamnesis authors as examples of commercial LLM population simulation. — [Anamnesis](https://github.com/DavidMChan/Anamnesis)
- NVIDIA: enterprise-oriented persona fields (finance, healthcare, names, addresses) are held back from the open Nemotron-Personas release and offered through its enterprise Data Designer channel. — [USA card](https://huggingface.co/datasets/nvidia/Nemotron-Personas-USA)
- Simile's accuracy figures come from the company itself and critics question whether AI stand-ins capture real behaviour. — [Enterprise DNA summary](https://enterprisedna.co/resources/ai-pulse/ai-pulse-2026-08-05-simile-which-builds-ai-simulations-of-consented-real-people)

### Inferences
- The commercial leaders differentiate on proprietary grounding data (consented interviews of real people at Simile) rather than on software; the open-source equivalents of the software exist, but an open interview-grounded agent bank at that scale does not (the Stanford 1,000-person bank remains restricted).

### Gaps
- Aaru's total funding is reported inconsistently ($50M+ versus about $88M) across secondary sources, some of them low-quality blogs; no primary figure was confirmed.
- No sourced one-liners were gathered for Synthetic Users (product details), Ditto, Evidenza, Qualtrics' synthetic panels, Toluna, Yabble or Electric Twin; they are known names in this market but were not researched in this pass.
