# Open-source society-simulation frameworks (classical ABM/microsimulation and LLM-agent simulators), state as of 11 December 2026

Reading notes for the report writer:

- **Repo metadata** (stars, licence as detected by GitHub, primary language, last push, archived flag) was pulled from the public GitHub REST API on 2026-12-11 for 49 repos. Where a row says "API", that is the source, and the repo URL is the citation. "Licence: none detected" means GitHub found no licence file at the repo root; it does not always mean the code is unlicensed.
- **[PK]** marks a descriptive statement that comes from my prior knowledge and was **not re-verified against a page in this session**. Treat [PK] items as leads, not as checked facts. Everything without [PK] was read from the cited page today.
- Most arXiv items were read at abstract level only; the fetch tool summarises pages with a small model, so exact numbers were only kept where the summary quoted them unambiguously.
- No GitHub repo checked shows a tagged release in its Releases section through the page fetch (the field came back empty for Mesa, AgentSociety, AgentTorch, OASIS, Concordia, Covasim, MiroFish). "Last push" is therefore the maintenance signal used throughout, not "last release".

## Which frameworks exist?

### Takeaway
There are two largely separate families. Classical frameworks (Mesa, NetLogo, Repast, GAMA, MATSim, ActivitySim, UrbanSim, Covasim/Starsim, OpenFisca, PolicyEngine) are mature, actively pushed in December 2026, and mostly take the population as an external input or from a sibling synthesiser package. LLM-agent simulators (AgentSociety, OASIS, Concordia, TinyTroupe, YuLan-OneSim, SocioVerse, AgentTorch's LLM archetypes) are active but young, and the dedicated democracy/legislature simulators found (Casevo, ElectionSim, NomicLaw, Democracy-in-Silico, PoliticalSim, Digital Pantheon) are paper-scale artefacts rather than maintained frameworks.

### Cited Findings

#### A. General-purpose ABM toolkits (rule-based agents; population is whatever the modeller codes)

| Name | Repo | Org | Licence | Language | Stars | Last push | Notes |
|---|---|---|---|---|---|---|---|
| Mesa | https://github.com/mesa/mesa (moved from projectmesa/mesa) | Mesa org (community) | Apache-2.0 | Python | 4.0k | active; Mesa 3 stable, Mesa 4 pre-releases | No built-in population synthesis mentioned |
| NetLogo | https://github.com/NetLogo/NetLogo | Northwestern CCL [PK] | GPL-2.0 | Scala | 1,207 | 2026-12-10 | BehaviorSpace parameter sweeps [PK] |
| Repast4Py | https://github.com/Repast/repast4py | Argonne National Laboratory [PK] | not auto-detected (BSD-style [PK]) | Python (MPI) | 75 | 2026-10-22 | Distributed HPC ABM [PK] |
| Repast Simphony | https://github.com/Repast/repast.simphony | Argonne [PK] | none detected at root (BSD-style [PK]) | Java | 102 | 2026-10-19 | |
| Agents.jl | https://github.com/JuliaDynamics/Agents.jl | JuliaDynamics | MIT | Julia | 931 | 2026-12-10 | |
| GAMA | https://github.com/gama-platform/gama | GAMA consortium (IRD and partners [PK]) | GPL-3.0 | Java (GAML DSL [PK]) | 124 | 2026-12-10 | GIS-heavy city models [PK] |
| FLAME GPU 2 | https://github.com/FLAMEGPU/FLAMEGPU2 | Univ. of Sheffield [PK] | AGPL-3.0 | CUDA/C++ | 157 | 2026-12-10 | GPU ABM, very large agent counts [PK] |
| OpenMOLE | https://github.com/openmole/openmole | ISC-PIF [PK] | AGPL-3.0 | Scala | 162 | 2026-12-08 | Not a simulator: model-exploration/calibration workflow engine wrapping any model [PK] |

- Mesa is Apache-2.0, 4.0k stars, 1.4k forks, 3,475 commits; describes itself as a Python alternative to NetLogo, Repast or MASON; features listed are modular components, browser visualisation, built-in analysis tools and an example library; Mesa 4 is in active development with pre-releases. The repo page does not mention batch_run, mesa-llm, mesa-geo, mesa-frames or population synthesis. — [mesa/mesa](https://github.com/mesa/mesa)
- Metadata for NetLogo, Repast4Py, Repast Simphony, Agents.jl, GAMA, FLAME GPU 2, OpenMOLE as in the table. — [NetLogo](https://github.com/NetLogo/NetLogo); [repast4py](https://github.com/Repast/repast4py); [repast.simphony](https://github.com/Repast/repast.simphony); [Agents.jl](https://github.com/JuliaDynamics/Agents.jl); [gama](https://github.com/gama-platform/gama); [FLAMEGPU2](https://github.com/FLAMEGPU/FLAMEGPU2); [openmole](https://github.com/openmole/openmole)
- A position paper submitted to JASSS (Taillandier et al., arXiv 2507.19364, revised February 2026) surveys multi-agent simulation platforms and argues for hybrid models that bring LLMs into established platforms such as GAMA and NetLogo rather than replacing them. (Search-result summary; paper not opened.) — [arXiv 2507.19364](https://arxiv.org/html/2507.19364v2)

#### B. Transport, land use and city

| Name | Repo | Org | Licence | Language | Stars | Last push | What / population |
|---|---|---|---|---|---|---|---|
| MATSim | https://github.com/matsim-org/matsim-libs | matsim-org (TU Berlin, ETH Zurich [PK]) | none detected at root (GPL-2.0-or-later [PK]) | Java | 658 | 2026-12-10 | Agent-based daily travel plans; population is an external plans file, usually from a separate synthesis pipeline (eqasim) |
| ActivitySim | https://github.com/ActivitySim/activitysim | ActivitySim consortium of US agencies | BSD-3-Clause | Python | 256 | 2026-12-11 | Activity-based travel demand; population from sibling PopulationSim |
| PopulationSim | https://www.github.com/ActivitySim/populationsim | same consortium | not checked | Python | not checked | not checked | Population synthesiser: seed sample + control totals, list balancing, integerisation by linear programming |
| UrbanSim (UDST) | https://github.com/UDST/urbansim | UDST / UrbanSim Inc. [PK] | BSD-3-Clause | Python | 561 | 2026-10-26 | Land use, real-estate and location choice [PK]; population from sibling `UDST/synthpop` [PK] |
| SUMO | https://github.com/eclipse-sumo/sumo | Eclipse Foundation / DLR [PK] | EPL-2.0 | C++/Python | 4,320 | 2026-12-10 | Microscopic traffic; not a society model [PK] |
| SILO | https://github.com/msmobility/silo | TU Munich [PK] | GPL-2.0 | Java | 28 | 2026-12-03 | Land-use/demography microsimulation coupled to MATSim [PK] |

- eqasim is described as a modular, open-source pipeline that generates synthetic populations and their travel demand from publicly available data (census records and travel surveys) and converts them into MATSim input formats. — [arXiv 2001.08535](https://arxiv.org/pdf/2001.08535)
- MATSim scenarios usually simulate a sample of the population (around 10% to 30% depending on population size) and scale results up; one Luxembourg study used approximately 2%. — [hEART 2023 paper 4604](https://orbilu.uni.lu/bitstream/10993/57928/1/hEART_2023_paper_4604.pdf)
- The Open Berlin MATSim scenario was calibrated with an automated traffic-count-based procedure (Cadyts adjusts the probabilities of individual plans from counts). — [Ziemke et al. 2019](https://svn.vsp.tu-berlin.de/repos/public-svn/publications/vspwp/2019/19-01/ZiemkeEtAl2019OpenBerlinScenarioVSPWP.pdf); [Rakow et al. 2024](https://svn.vsp.tu-berlin.de/repos/public-svn/publications/vspwp/2024/24-22/RakowEtAl_MATSimBerlinEWGT.pdf)
- PopulationSim is an open-source population synthesiser implemented in the ActivitySim framework, originally created for the Oregon Department of Transportation; it takes a seed sample and control totals, and uses linear programming to convert final weights to integers before expanding the seed sample. — [PopulationSim docs](https://activitysim.github.io/populationsim); [RSG blog](https://rsginc.com/blog/activitysim/)
- In 2026 PopulationSim is still the production synthesiser feeding ActivitySim at US planning agencies: SANDAG's August 2026 modelling forum lists it as the component producing ActivitySim inputs (with ActivitySim upgraded to v1.5.1), and MWCOG's Gen3 Model v1.1.0 (spring 2026) uses a PopulationSim-generated synthetic population. — [SANDAG forum deck 2026-08-25](https://www.sandag.org/-/media/SANDAG/Documents/PDF/data-and-research/transportation-modeling/presentation-transportation-modeling-forum-2026-08-25.pdf); [MWCOG Gen3](https://www.mwcog.org/transportation/data-and-tools/modeling/gen3/)

#### C. Epidemics

| Name | Repo | Org | Licence | Language | Stars | Last push | Population |
|---|---|---|---|---|---|---|---|
| Covasim | https://github.com/starsimhub/covasim (moved from InstituteforDiseaseModeling) | Institute for Disease Modeling / Starsim | MIT | Python | 290 | superseded, unsupported | Built-in (`population.py`: age, contacts; country age and household-size data shipped); SynthPops is the separate detailed synthesiser [PK] |
| Starsim | https://github.com/starsimhub/starsim | same | MIT | Python | 45 | 2026-12-11 | Successor general disease-modelling framework |
| FRED (public) | https://github.com/PublicHealthDynamicsLab/FRED | Univ. of Pittsburgh PHDL | **Custom EULA, non-commercial/educational/research only (not an OSI open-source licence)** | C++ | 83 | 2024-05-10 (API) | External: RTI U.S. Synthetic Population 2010 v1 |
| JUNE | https://github.com/IDAS-Durham/JUNE | Durham University | GPL-3.0 | Python | 58 | 2026-04-14 | Census-based England population built in [PK] |
| OpenABM-Covid19 | https://github.com/BDI-pathogens/OpenABM-Covid19 | Oxford Big Data Institute | GPL-3.0 | C/Python | 129 | 2025-10-09 | Built-in network generator [PK] |

- Covasim's README states "Covasim is now part of the Starsim framework" and that the authors make no representation that they will provide support, address issues or accept pull requests. It has `Intervention`, `Scenarios`, `MultiSim`, `Analyzers` and `Fit` classes, plus calibration examples using Optuna. Interventions listed: social distancing, school closures, testing, contact tracing, quarantine, vaccination. It was used "in over a dozen countries", with the US, UK and Australia named for policy work and a Vietnam border-reopening study cited. CLI example uses 20,000 agents for 360 days. — [starsimhub/covasim](https://github.com/starsimhub/covasim)
- Public FRED is distributed under an End User License Agreement "FOR NON-COMMERCIAL, EDUCATIONAL OR RESEARCH PURPOSES ONLY"; it is "several check-ins behind" the lab's private version; Epistemix owns, maintains and updates the commercial FRED, which has the newest features. The U.S. population comes from the RTI International U.S. Synthetic Population 2010 (Version 1), with geolocated households, group quarters, schools and workplaces, downloadable per county and state. Builds on macOS and Linux only. — [PublicHealthDynamicsLab/FRED](https://github.com/PublicHealthDynamicsLab/FRED)

#### D. Tax-benefit microsimulation and economy

| Name | Repo | Org | Licence | Language | Stars | Last push | Agents / population |
|---|---|---|---|---|---|---|---|
| OpenFisca Core | https://github.com/openfisca/openfisca-core | Etalab / BetaGouv (France) | AGPL-3.0 | Python | 254 | 2026-12-08 | Static rules engine; no behaviour; population = external survey microdata or hand-built test cases |
| PolicyEngine US | https://github.com/PolicyEngine/policyengine-us | PolicyEngine (non-profit [PK]) | AGPL-3.0 | Python | 183 | 2026-12-11 | Static rules; population from sibling `policyengine-us-data` |
| PolicyEngine Core | https://github.com/PolicyEngine/policyengine-core | PolicyEngine | AGPL-3.0 | Python | 22 | 2026-12-11 | Fork of OpenFisca Core [PK] |
| Tax-Calculator | https://github.com/PSLmodels/Tax-Calculator | Policy Simulation Library | not auto-detected (CC0 [PK]) | Python | 329 | 2026-11-22 | US federal income/payroll tax; external microdata [PK] |
| BeforeIT.jl | https://github.com/bancaditalia/BeforeIT.jl | Bank of Italy | Apache-2.0 | Julia | 131 | 2026-11-11 | Macro ABM (households, firms, banks) for forecasting [PK] |
| AI Economist (Foundation) | https://github.com/salesforce/ai-economist | Salesforce Research | BSD-3-Clause | Python | 115 | 2023-08-20, **archived** | RL workers + RL tax planner; tiny population |
| TaxAI | https://github.com/jidiai/TaxAI | jidiai | none detected | Python | 72 | 2024-07-15 | RL households/government tax game [PK] |
| EconAgent | https://github.com/tsinghua-fib-lab/ACL24-EconAgent | Tsinghua FIB Lab | none detected | Python | 154 | 2024-08-16 | LLM households in a macro model |
| LLM Economist | https://github.com/sethkarten/LLM-Economist | academic (single maintainer) | MIT | Python | 130 | 2026-11-23 | LLM workers and LLM tax planner; census-calibrated personas [PK] |

- OpenFisca is free software under the GNU Affero GPL, written in Python; the engine is country-independent and ten countries' socio-fiscal systems are available; it is developed in France by Etalab and BetaGouv; it powers mesdroitssociaux.gouv.fr (eligibility for over 32 benefits) and leximpact.an.fr (a tool to simulate the impact of tax reforms). — [Interoperable Europe: OpenFisca](https://interoperable-europe.ec.europa.eu/collection/justice-law-and-security/solution/openfisca)
- LexImpact publishes AGPL-3.0 companion packages including `leximpact-survey-scenario` (computes the effect of French legislation on survey data) and a French state-budget simulation package. — [leximpact on Anaconda](https://anaconda.org/leximpact/repo); [leximpact-socio-fisca-simu-etat on PyPI](https://pypi.org/project/leximpact-socio-fisca-simu-etat)
- PolicyEngine's US microdata is a separate, public package (`policyengine-us-data`, versions up to at least 1.96.0 on PyPI): CPS records are combined and cloned to geographic variants, tax detail is imputed from the IRS PUF, and weights are fitted by L0-regularised optimisation against administrative targets at national, state and congressional-district levels; the docs cite calibration to over 7,000 targets; the dataset is distributed on Hugging Face and all source is on GitHub. — [policyengine-us-data introduction](https://policyengine.github.io/policyengine-us-data/introduction); [data page](https://policyengine.github.io/policyengine-us-data/data); [PyPI 1.96.0](https://pypi.org/project/policyengine-us-data/1.96.0/)
- AI Economist: two-level deep RL (agents and a government both learn); AI-driven tax policies improve the equality-productivity trade-off by 16% over baselines including the Saez framework; in MTurk experiments with human participants the AI policy gave a trade-off similar to Saez with higher inverse-income-weighted welfare. — [arXiv 2004.13332](https://arxiv.org/abs/2004.13332)
- The AI Economist repo is archived (read-only), last pushed August 2023. — [salesforce/ai-economist](https://github.com/salesforce/ai-economist)
- EconAgent (ACL 2024 main conference): LLM agents make work and consumption decisions in a macroeconomic environment, with a perception module for heterogeneous agents and a memory module for reflecting on market dynamics; authors report more realistic decisions and more reasonable macro phenomena than rule-based or learning-based agents. — [arXiv 2310.10436](https://arxiv.org/abs/2310.10436)

#### E. LLM-agent society simulators (general)

| Name | Repo | Org | Licence | Stars | Last push | What / population / scale |
|---|---|---|---|---|---|---|
| AgentSociety (1.x and 2) | https://github.com/tsinghua-fib-lab/AgentSociety | Tsinghua FIB Lab | Apache-2.0 except the `commercial` folder | 1,446 | 2026-12-10 | City (mobility, economy, social) in 1.x; general social-science "research environment" in 2. >10k agents (v1); up to 10,000 agents / 100M interactions (v2) |
| OASIS | https://github.com/camel-ai/oasis | CAMEL-AI | Apache-2.0 | 5,519 | 2026-12-07 | Social media (X/Twitter, Reddit). Profiles loaded from user JSON. Up to 1M agents claimed |
| Concordia | https://github.com/google-deepmind/concordia | Google DeepMind | Apache-2.0 | 1,970 | 2026-12-10 | Game-master-mediated generative ABM library; small casts (example: 4 agents) |
| Generative Agents ("Smallville") | https://github.com/joonspk-research/generative_agents | Stanford (Park et al.) | Apache-2.0 | 22,476 | 2024-08-05 (dormant) | Sandbox town; 25 hand-authored agents [PK] |
| genagents (1,000 people) | https://github.com/joonspk-research/genagents (repo has moved; redirect not followed) | Stanford (Park et al.) | not checked | not checked | not checked | Interview-based agents of 1,052 real US adults |
| SocioVerse | https://github.com/FudanDISC/SocioVerse | Fudan DISC | Apache-2.0 | 225 | 2026-02-08 | Survey-style simulation over a 10M real-user pool |
| YuLan-OneSim | https://github.com/RUC-GSAI/YuLan-OneSim | Renmin Univ. GSAI | Apache-2.0 | 253 | 2026-02-02 | 50+ scenarios in 8 domains; up to 100,000 agents claimed |
| TinyTroupe | https://github.com/microsoft/TinyTroupe | Microsoft | MIT | 7,762 | 2026-11-06 | Persona simulation for business insight; built-in persona factory; examples of ~50 agents |
| AgentTorch | https://github.com/AgentTorch/AgentTorch | MIT Media Lab | AGPL-3.0 | 664 | 2026-11-15 | Differentiable large-population models; 8.4M agents (NYC) with LLM archetypes |
| AgentScope | https://github.com/agentscope-ai/agentscope | Alibaba/ModelScope [PK] | Apache-2.0 | 37,411 | 2026-12-10 | General multi-agent platform; has published very-large-scale simulation work [PK] |
| GenSim | https://github.com/TangJiakai/GenSim | academic | none detected | 89 | 2024-12-14 | General LLM social simulation platform on AgentScope [PK] |
| EDSL | https://github.com/expectedparrot/edsl | Expected Parrot | MIT | 525 | 2026-12-11 | Survey-experiment DSL over LLM "agents" (no world model) [PK] |
| Sotopia | https://github.com/sotopia-lab/sotopia | CMU [PK] | MIT | 352 | 2026-06-05 | Dyadic social-interaction episodes, not populations [PK] |
| Y Social | https://github.com/YSocialTwin/YSocial | academic (Italy [PK]) | GPL-3.0 | 39 | 2026-12-01 | Social-media digital twin [PK] |
| AI Town | https://github.com/a16z-infra/ai-town | a16z-infra | MIT | 10,914 | 2026-12-08 | Smallville-style starter kit, not a research instrument [PK] |
| MiroFish | https://github.com/666ghj/MiroFish | individual; incubated by Shanda Group | AGPL-3.0 | 88,058 | 2026-10-16 | "Prediction engine" on OASIS; personas generated from seed documents via GraphRAG |
| WarAgent | https://github.com/agiresearch/WarAgent | academic | Apache-2.0 | 466 | 2024-03-05 (dormant) | Country-level agents in historical wars [PK] |

- AgentSociety 1.x is the original city simulation framework with gRPC-based environment integration, city-scale simulation on Ray, and urban modules for mobility, economy and social behaviour; AgentSociety 2 is the recommended version, described as an LLM-native research environment where "AI Social Scientists" and "Silicon Participants" collaborate, with hot-pluggable environment modules; licence is Apache-2.0 except the `packages/agentsociety/agentsociety/commercial` folder. — [tsinghua-fib-lab/AgentSociety](https://github.com/tsinghua-fib-lab/AgentSociety)
- AgentSociety v1 paper: over 10k agents, 5 million interactions; four social experiments (polarisation, inflammatory message spread, universal basic income, hurricane shocks). — [arXiv 2502.08691](https://arxiv.org/abs/2502.08691)
- An ACL 2025 industry-track paper reports AgentSociety supporting 30,000 agents faster than wall-clock time on 24 NVIDIA A800 GPUs. — [ACL 2025 industry.94](https://preview.aclanthology.org/landing_page/2025.acl-industry.94.pdf)
- AgentSociety 2 paper: up to 10,000 agents and 100 million interactions; each simulated agent has a persistent workspace (profile, state, memory, logs), a ReAct-style loop and four built-in skills (observation, cognition, plan, memory); environment modules can be generated from natural-language specifications; 66.5% reduction in LLM calls is reported. — [arXiv 2607.11895](https://arxiv.org/html/2607.11895)
- OASIS: Apache-2.0; supports up to one million agents (claim); platforms modelled on X and Reddit; 23 action types; interest-based and hot-score recommenders; profiles are loaded from user-supplied JSON (example file has 36 Reddit users); the only measured example on the repo page is 100 agents with costs extrapolated to 1,000 and 10,000. — [camel-ai/oasis](https://github.com/camel-ai/oasis); [arXiv 2411.11581](https://arxiv.org/abs/2411.11581)
- Concordia: Apache-2.0; simulations consist of entities built from components (instructions, memory, action selection); prefabs are entity templates; a Game Master entity simulates the environment and resolves natural-language actions; engines exist for turn-taking, simultaneous and asynchronous action; any LLM API with text sampling plus an embedder works. The page does not describe generating larger populations. — [google-deepmind/concordia](https://github.com/google-deepmind/concordia)
- Park et al. (arXiv 2411.10109): agents of 1,052 US adults built from two-hour AI-conducted interviews (American Voices Project protocol). — [arXiv 2411.10109](https://arxiv.org/abs/2411.10109)
- SocioVerse: user pool of about 10 million real users (1,006,517 from X with 30.2M posts; 9,158,404 from Rednote with 41.0M posts); bots and ads filtered by post frequency and text similarity; 15 demographic attributes inferred by LLM annotation, human verification and trained classifiers. — [arXiv 2504.10157v3](https://arxiv.org/html/2504.10157v3)
- YuLan-OneSim: Apache-2.0; 50+ default scenarios across 8 social-science domains; distributed architecture claimed to support up to 100,000 agents; code-free conversational scenario construction; includes an "AI Social Researcher" that goes from topic to report; most recent dated update on the README is 2025-06-27. — [RUC-GSAI/YuLan-OneSim](https://github.com/RUC-GSAI/YuLan-OneSim)
- TinyTroupe: MIT; release 0.7.0 dated 2026-03-28, 0.6.0 dated 2026-02-01 (added an empirical validator and cost tracking); default model gpt-5-mini; backends are OpenAI, Azure OpenAI and experimental Ollama; described as early-stage with an unstable API. — [microsoft/TinyTroupe](https://github.com/microsoft/TinyTroupe)
- AgentTorch: AGPL-3.0; PyPI install v0.6.0 per README; tagline refers to "millions of autonomous agents"; README example loads a prepared population named "astoria" and pairs it with a "movement" model via `envs.create`. — [AgentTorch/AgentTorch](https://github.com/AgentTorch/AgentTorch)
- AgentTorch paper (Chopra et al., "On the limits of agency in agent-based models"): 8.4 million agents representing New York City; introduces "LLM archetypes" to trade behavioural richness for scale; COVID-19 case study linking health behaviour and economic outcomes. — [arXiv 2409.10568](https://arxiv.org/abs/2409.10568)
- MiroFish: AGPL-3.0; simulation engine is OASIS; workflow is seed extraction, GraphRAG construction, entity-relationship extraction, persona generation, agent configuration injection; claims "thousands" of agents; needs an OpenAI-compatible API and a Zep Cloud key; **no accuracy metrics or comparison with real outcomes on the page**; about 88.1k stars. — [666ghj/MiroFish](https://github.com/666ghj/MiroFish)

#### F. LLM-agent simulators of governance, voting, deliberation and legislatures (2024-2026)

| Name | Repo / paper | Licence | Status | What |
|---|---|---|---|---|
| GovSim | https://github.com/giorgiopiatti/GovSim | MIT | 95 stars; last push 2025-01-19 (dormant) | Commons governance (shared-resource harvesting with negotiation) |
| Casevo | https://github.com/rgCASS/casevo | Apache-2.0 | 305 stars; last push 2026-03-04; v0.3.19 dated 2025-04-22 | Mesa-based LLM social simulation on networks; worked example is voters reacting to US presidential debates |
| ElectionSim | https://github.com/amazingljy1206/ElectionSim | MIT | 18 stars; last push 2025-08-04 | US presidential election simulation from a million-level social-media voter pool |
| SocioVerse (election task) | see section E | Apache-2.0 | | State-level US presidential election via questionnaire |
| Plurals | https://github.com/josh-ashkinaze/plurals | none detected by GitHub | 42 stars; last push 2026-09-11 | "Simulated social ensembles" for deliberation; personas from ANES [PK] |
| Habermas Machine | https://github.com/google-deepmind/habermas_machine | Apache-2.0 | 124 stars; last push 2025-01-21 | AI mediation of human deliberation (group statements); not a population simulator [PK] |
| NomicLaw | https://arxiv.org/abs/2508.05344 (AIES 2025) | not checked | paper artefact | Open-source multi-LLM collaborative law-making: propose, justify, vote loop across ten open-source models |
| Democracy-in-Silico | https://arxiv.org/html/2508.19562v1 | not checked | paper artefact | Agents deliberate, legislate and hold elections under stressors (budget crisis, scarcity); personas file open-sourced |
| PoliticalSim | https://arxiv.org/abs/2611.39340 (Nov 2026) | paper CC BY 4.0; code not located | paper | Voters, parliament representatives and institutions; factors can be switched on and off |
| Digital Pantheon | https://arxiv.org/pdf/2607.15095 (Jul 2026) | code not located | paper | Coalition formation, operationalised on Flemish politics after the 2019 election |

- GovSim: agents must balance exploiting a shared resource against sustaining it; all but the most powerful LLM agents fail to reach a sustainable equilibrium, with the highest survival rate below 54%; universalisation-based reasoning significantly improves sustainability; communication ablations show it is critical; environment, prompts and a web interface are open-sourced. — [arXiv 2404.16698](https://arxiv.org/abs/2404.16698)
- Casevo is built on Mesa (base classes extend Mesa's Agent and Model) and adds chain-of-thought, prompt templates, LLM interfaces, ChromaDB memory and logging; its election example uses 2020 debate transcripts in six rounds (public debate, neighbour talk, reflection, voting) with personas from the Pew Research political typology (nine profiles; the tutorial runs three agents). — [rgCASS/casevo](https://github.com/rgCASS/casevo)
- ElectionSim: "million-level voter pool" sampled from social media, "customized distributions", and a poll-based presidential election benchmark (PPE). — [arXiv 2410.20746](https://arxiv.org/abs/2410.20746)
- NomicLaw is described as an open-source multi-LLM framework for collaborative law-making with a propose, justify, vote loop. — [arXiv 2508.05344](https://arxiv.org/html/2508.05344v1)
- Democracy-in-Silico: agents engage in deliberation, legislation and elections under stressors; uses DeepSeek-R1 and GPT-4o; an open-sourced `personas.py` defines the personas. — [arXiv 2508.19562](https://arxiv.org/html/2508.19562v1)
- PoliticalSim simulates voters, parliament representatives and institutional interactions, allowing "controlled experiments that enable and disable individual political factors". — [arXiv 2611.39340](https://arxiv.org/abs/2611.39340)

#### G. Prominent closed systems (one line each)

- **Simile** (Stanford generative-agents team): proprietary platform; $100M Series A led by Index Ventures in early 2026 and a later $200M round, total reported $300M; partnered with Gallup for a probability-based panel. Sources disagree on how the rounds are labelled. — [Index Ventures](https://www.indexventures.com/perspectives/simulating-society-at-scale-our-investment-in-similes-200m-series-b/); [TAMradar](https://www.tamradar.com/funding-rounds/simile-series-b-200m)
- **Aaru**: founded March 2024; generates thousands of AI agents from public and proprietary data; customers reported to include Accenture, EY, IPG and political campaigns. — [Newcomer](https://newcomer.co/p/startups-target-the-tricky-task-of)
- **Artificial Societies**: Y Combinator-backed; reported to run half a million AI personas. Thinly sourced. — [Newcomer](https://newcomer.co/p/startups-target-the-tricky-task-of)
- **Epistemix (commercial FRED)**: owns and maintains the up-to-date FRED; the public repo lags it. — [PublicHealthDynamicsLab/FRED](https://github.com/PublicHealthDynamicsLab/FRED)

### Inferences
- "Open source" needs a per-row check: public FRED is source-available under a non-commercial EULA, AgentSociety excludes a `commercial` folder from Apache-2.0, and EconAgent, TaxAI, GenSim and (as detected) Plurals carry no detectable licence, which legally means all rights reserved.
- Star counts do not track research maturity. MiroFish (88k stars, no validation reported) and AI Town (10.9k) dwarf AgentSociety (1.4k), Concordia (2.0k) and every classical framework.
- Dormant or frozen as of December 2026: AI Economist (archived 2023), Generative Agents/Smallville (last push Aug 2024), EconAgent (Aug 2024), TaxAI (Jul 2024), WarAgent (Mar 2024), GovSim (Jan 2025), Habermas Machine (Jan 2025), public FRED (May 2024), Covasim (superseded by Starsim).
- No maintained open-source framework was found whose primary purpose is simulating municipal governance or a legislature with a demographically grounded population. The 2025-2026 items in section F are single-paper code drops; the closest maintained general bases are Casevo (Mesa plus LLM) and Concordia.

### Gaps
- GitHub API rate limit cut off metadata for `PolicyEngine/policyengine-uk`, `UDST/synthpop`, `tsinghua-fib-lab/OpenCity`, `google-deepmind/meltingpot`, `AB-CE/abce`, and `ActivitySim/populationsim`; the new location of `joonspk-research/genagents` was not followed.
- Tagged release versions and dates could not be read for most repos (the Releases field was empty in fetched pages). Only TinyTroupe (0.7.0, 2026-03-28), Casevo (0.3.19, 2025-04-22), ActivitySim (v1.5.1 in use by August 2026), AgentTorch (PyPI v0.6.0) and policyengine-us-data (>=1.96.0) have version evidence.
- All [PK] cells are unverified in this session, including the licences of MATSim, Repast and Tax-Calculator and the "25 agents" figure for Smallville.
- Not checked at all: EUROMOD/UKMOD, LIAM2, JAS-mine, openM++, MASON, POLARIS, SimMobility, BEAM, CityFlow, EpiHiper/Loimos, abcEconomics, Melting Pot, OpenCity, CitySim, Project Sid (Altera), AnyLogic and HASH. Their existence is [PK]; nothing about them is sourced here.
- "Simulating Democratic Deliberation" (EMNLP 2026 Findings) and VoteSim surfaced only as titles; neither content nor code availability was confirmed.
- Code location and licence for PoliticalSim, Digital Pantheon, NomicLaw and Democracy-in-Silico were not confirmed.

## Which of them are modular, i.e. let you swap the population, the agent model and the world model independently?

### Takeaway
Clean three-way separation is rare. The classical transport and tax-benefit stacks separate the **population** from the model most cleanly, because the population is a file produced by a different package (PopulationSim, eqasim, policyengine-us-data, RTI synthetic population). Among LLM simulators, Concordia separates **agent** from **world** most explicitly, OASIS and SocioVerse separate the **profile pool** from the platform, and AgentTorch pairs a named population with a named model; none of the LLM frameworks reviewed documents all three as independently swappable with a built-in demographically grounded synthesiser.

### Cited Findings
- **Population as a separate artefact (classical):**
  - PopulationSim is its own repository and takes only a seed sample and control totals; its output is consumed by ActivitySim. — [PopulationSim docs](https://activitysim.github.io/populationsim)
  - eqasim generates the synthetic population and converts it into MATSim input formats; MATSim itself consumes it. — [arXiv 2001.08535](https://arxiv.org/pdf/2001.08535)
  - PolicyEngine's calibrated microdata lives in a separate package and is distributed on Hugging Face; the rules engine is a different package. — [policyengine-us-data introduction](https://policyengine.github.io/policyengine-us-data/introduction)
  - FRED reads the RTI U.S. Synthetic Population 2010 as downloadable county and state files. — [PublicHealthDynamicsLab/FRED](https://github.com/PublicHealthDynamicsLab/FRED)
  - OpenFisca's engine is independent of the country package (ten country systems share it). — [Interoperable Europe: OpenFisca](https://interoperable-europe.ec.europa.eu/collection/justice-law-and-security/solution/openfisca)
- **Population bundled with the model:** Covasim builds its population inside `population.py` from shipped country age distributions and household sizes. — [starsimhub/covasim](https://github.com/starsimhub/covasim)
- **Agent vs world (LLM):**
  - Concordia: agents are assembled from components; the world is a separate Game Master entity; engines are a third interchangeable layer; the LLM is "bring your own". The repo page shows agents created one at a time from prefabs and says nothing about population generation. — [google-deepmind/concordia](https://github.com/google-deepmind/concordia)
  - OASIS: platform chosen by a parameter, model set through `ModelFactory`, each agent's model, tools and prompts customisable, action set configurable, profiles loaded from user files. — [camel-ai/oasis](https://github.com/camel-ai/oasis)
  - AgentSociety 2: environment modules are hot-pluggable and passed to a router; agents are workspace-bound records declared as metadata specs (id, profile, config). Neither the repo page nor the first 100k characters of the v2 paper describe a population generator. — [tsinghua-fib-lab/AgentSociety](https://github.com/tsinghua-fib-lab/AgentSociety); [arXiv 2607.11895](https://arxiv.org/html/2607.11895)
  - YuLan-OneSim: environments are selected by name in config, planning and memory strategies are configurable, LLM providers swappable (cloud API or local vLLM). Profile generation is not described on the repo page. — [RUC-GSAI/YuLan-OneSim](https://github.com/RUC-GSAI/YuLan-OneSim)
  - Casevo: model configured through a JSON file holding the network graph and the persona list, so personas and topology are data, not code. — [rgCASS/casevo](https://github.com/rgCASS/casevo)
- **Population layer with built-in generation (LLM):**
  - SocioVerse samples from its user pool per scenario: iterative proportional fitting on census and ANES marginals for elections; identical-distribution sampling from the audience joint distribution for news; regional allocation plus a log-normal/Pareto income mixture for the economic survey. — [arXiv 2504.10157v3](https://arxiv.org/html/2504.10157v3)
  - TinyTroupe: `TinyPersonFactory` generates agents by LLM from a description; `create_factory_from_demography()` builds a factory from a demographic JSON and creates a sampling plan for diversity. — [microsoft/TinyTroupe](https://github.com/microsoft/TinyTroupe)
  - AgentTorch: the README example loads a ready-made population ("astoria") and passes it together with a model to `envs.create`. How populations are built is not documented on the repo page. — [AgentTorch/AgentTorch](https://github.com/AgentTorch/AgentTorch)
  - MiroFish derives personas from uploaded seed material through entity extraction over a knowledge graph, not from demographic data. — [666ghj/MiroFish](https://github.com/666ghj/MiroFish)

### Inferences
- A rough modularity ranking from the evidence above. Population separable: ActivitySim/PopulationSim, MATSim/eqasim, PolicyEngine, OpenFisca, FRED, OASIS (user-supplied files), Casevo (JSON), SocioVerse (pool plus sampler), TinyTroupe (factory). Agent model separable from world: Concordia, OASIS, AgentSociety 2, YuLan-OneSim. World model separable: Concordia (Game Master), AgentSociety 2 (env modules), YuLan-OneSim (named environments).
- The population synthesisers with real statistical machinery (IPF, list balancing, integerisation, L0-regularised reweighting) all sit on the classical side or in SocioVerse. LLM frameworks mostly accept a list of persona dicts, which makes plugging an external synthetic population into them mechanically easy but leaves the synthesis step to the user.
- General ABM toolkits (Mesa, NetLogo, Repast, Agents.jl, GAMA) impose no separation at all: modularity is whatever the modeller builds. Casevo shows that an LLM layer can be put on Mesa with modest code.

### Gaps
- Whether AgentSociety 2 ships empirical profile datasets: the paper's dataset section (Section 5) lies beyond the 100k characters read.
- AgentTorch's population loader (census-based, which regions) is [PK] only; the repo page does not describe it and the docs site was not opened.
- UrbanSim/synthpop separation is [PK] only (API rate-limited).
- No source was found that benchmarks these frameworks against each other on modularity; the ranking above is my reading of each project's own documentation.

## Which include policy experimentation features (comparing many policy variants in parallel)?

### Takeaway
First-class "run N policy variants and compare" tooling exists mainly in the classical stack: Covasim (`Scenarios`, `MultiSim`), OpenFisca/PolicyEngine (reform vs baseline on the same population), and general sweep tools (OpenMOLE; NetLogo BehaviorSpace and Mesa batch running by prior knowledge). LLM frameworks mostly offer intervention hooks rather than a variant runner; TinyTroupe's in-place A/B runner and AgentSociety 2's AI-driven experiment workflow are the exceptions found.

### Cited Findings
- Covasim has an `Intervention` class, a `Scenarios` class and a `MultiSim` class in `run.py`, plus a `Fit` class for comparing the model to data. — [starsimhub/covasim](https://github.com/starsimhub/covasim)
- OpenFisca reforms can be expressed as parameter changes on a baseline system; LexImpact uses this to simulate the impact of tax reforms for the French National Assembly's tool (leximpact.an.fr) and ships a survey-scenario package. — [Interoperable Europe: OpenFisca](https://interoperable-europe.ec.europa.eu/collection/justice-law-and-security/solution/openfisca); [leximpact on Anaconda](https://anaconda.org/leximpact/repo)
- AI Economist is itself a policy search: an RL planner learns dynamic tax schedules against RL agents and is compared with baselines including Saez. — [arXiv 2004.13332](https://arxiv.org/abs/2004.13332)
- AgentTorch claims "conditional interventions" and gradient-based optimisation through differentiable simulation; the paper refers to "predictive and counterfactual analyses". No specific variant-comparison tool is described on the repo page. — [AgentTorch/AgentTorch](https://github.com/AgentTorch/AgentTorch); [arXiv 2409.10568](https://arxiv.org/abs/2409.10568)
- AgentSociety v1 ran a universal-basic-income experiment and a hurricane shock; v2 supports surveys, interactive interviews and behavioural games, implements interventions as environment operations, and offers experiment design, hypothesis generation, configuration and replay through a VS Code extension. Built-in side-by-side policy comparison is not described. — [arXiv 2502.08691](https://arxiv.org/abs/2502.08691); [arXiv 2607.11895](https://arxiv.org/html/2607.11895); [tsinghua-fib-lab/AgentSociety](https://github.com/tsinghua-fib-lab/AgentSociety)
- OASIS: scripted `ManualAction` alongside `LLMAction`, stepped via `env.step`, and an Interview action for questioning agents. No variant runner. — [camel-ai/oasis](https://github.com/camel-ai/oasis)
- TinyTroupe: `InPlaceExperimentRunner` for controlled experiments such as A/B tests in a single file; `Proposition` checks; simulation-state and LLM-call caching; cost tracking. — [microsoft/TinyTroupe](https://github.com/microsoft/TinyTroupe)
- MiroFish lets users inject variables during a run and returns a prediction report. — [666ghj/MiroFish](https://github.com/666ghj/MiroFish)
- PoliticalSim allows experiments that "enable and disable individual political factors". — [arXiv 2611.39340](https://arxiv.org/abs/2611.39340)
- GovSim compares conditions (with and without universalisation reasoning, with and without communication) across models. — [arXiv 2404.16698](https://arxiv.org/abs/2404.16698)
- Democracy-in-Silico varies institutional designs and stressors (budget crisis, resource scarcity). — [arXiv 2508.19562](https://arxiv.org/html/2508.19562v1)

### Inferences
- Tax-benefit microsimulation is the only family where "many variants on one fixed population" is cheap by construction: the population is static, rules are deterministic, so a variant costs one vectorised pass. In LLM simulators each variant costs a full run of LLM calls, which is why caching (TinyTroupe; AgentSociety 2's reported 66.5% call reduction) appears instead of sweep tooling.
- None of the LLM frameworks reviewed documents common-random-numbers or paired-population designs across policy arms (same agents, same seeds, different policy). That appears to be an unfilled niche.

### Gaps
- NetLogo BehaviorSpace, Mesa batch running, MATSim scenario comparison and Starsim's scenario tooling were not read from primary pages today ([PK] only).
- The PolicyEngine API and its reform-comparison workflow were not found in the one search run; only the data pipeline is sourced.
- OpenMOLE's methods (calibration, sensitivity analysis, diversity search) are [PK].

## Which have been validated against real-world data, and how?

### Takeaway
Classical frameworks are validated by calibration to administrative or observed aggregates (traffic counts, case curves, tax and benefit totals). LLM simulators are mostly validated by reproducing known qualitative patterns; the quantitative exceptions found are SocioVerse (state-level US election, 0.922 accuracy), Park et al.'s 1,052 interview agents (69.4% GSS accuracy against a 79.5% human test-retest), AgentSociety 2's disaster-mobility RMSE, and TinyTroupe's statistical validator. A 2025 systematic review judges validation in this field to be poorly addressed.

### Cited Findings
- **Critical review:** Larooij and Törnberg's systematic review of generative ABMs finds validation "poorly addressed", with many studies relying solely on subjective "believability", and argues LLMs will likely "exacerbate rather than resolve" long-standing ABM problems of calibration and validation; the black-box nature of LLMs limits causal interpretation. — [arXiv 2504.03274](https://arxiv.org/abs/2504.03274)
- **Independent check on LLM urban simulation:** a 2026 paper, "When Plausible Is Not Realistic", evaluates human mobility in LLM-based urban simulation (describing AgentSociety as an open-source OpenStreetMap-based framework) and argues for systematic mobility-grounded validation. (Search summary only.) — [arXiv 2606.13835](https://arxiv.org/pdf/2606.13835)
- **MATSim:** Open Berlin scenario calibrated automatically against traffic counts. — [Ziemke et al. 2019](https://svn.vsp.tu-berlin.de/repos/public-svn/publications/vspwp/2019/19-01/ZiemkeEtAl2019OpenBerlinScenarioVSPWP.pdf)
- **Covasim:** `Fit` class compares model to data, with Optuna calibration examples; used for policy work in the US, UK and Australia. — [starsimhub/covasim](https://github.com/starsimhub/covasim)
- **PolicyEngine US data:** weights calibrated to over 7,000 administrative targets at national, state and congressional-district level. The project's own conclusion lists limitations: temporal inconsistency between sources, imputation assumptions, calibration trade-offs and validation challenges, and CPS income under-reporting at the top. — [policyengine-us-data introduction](https://policyengine.github.io/policyengine-us-data/introduction); [conclusion](https://policyengine.github.io/policyengine-us-data/conclusion)
- **AI Economist:** validated with human participants on MTurk, not against observed economies. — [arXiv 2004.13332](https://arxiv.org/abs/2004.13332)
- **Park et al. 1,052 agents:** GSS accuracy 60.4% from demographics only, 69.4% from interviews, 69.3% from surveys, 72.8% combined, against 79.5% two-week human test-retest agreement; an open-weight model fine-tuned on other participants' self-reports reached 75.2%; neither approach reduced hyper-rationality in economic games. (Figures from the current arXiv abstract, which has evidently been revised since the 2024 original.) — [arXiv 2411.10109](https://arxiv.org/abs/2411.10109)
- **SocioVerse:** US presidential election at state level, Qwen2.5-72b and DeepSeek-V3 both 0.922 accuracy (share of states called correctly), vote-share RMSE 0.037 and 0.046; Llama3-70b 0.843 and 0.064; GPT-4o excluded from this task for cost. Also a breaking-news feedback task (NRMSE and KL divergence over six Likert dimensions; models answer more negatively than real users) and a Chinese national economic survey (NRMSE against official statistics over nine categories; better in developed regions). — [arXiv 2504.10157v3](https://arxiv.org/html/2504.10157v3)
- **AgentSociety 2:** reproduces more than 95% of qualitative patterns from prior studies across seven case studies; macro-level disaster mobility RMSE of 0.0073 to 0.0188 across two disaster scenarios and three crisis stages. — [arXiv 2607.11895](https://arxiv.org/html/2607.11895)
- **YuLan-OneSim:** reproduces Axelrod-model convergence and polarisation; in a Brazil housing case simulated prices match the real multimodal pattern and long tail but underestimate the mid-range (0.45 to 0.55). — [RUC-GSAI/YuLan-OneSim](https://github.com/RUC-GSAI/YuLan-OneSim)
- **TinyTroupe:** `SimulationExperimentEmpiricalValidator` compares simulation output with real survey data using t-tests or KS tests. This is a tool for users, not a published validation result. — [microsoft/TinyTroupe](https://github.com/microsoft/TinyTroupe)
- **OASIS:** replicates information spreading, group polarisation and herd effects on X and Reddit; the abstract gives no quantitative comparison. — [arXiv 2411.11581](https://arxiv.org/abs/2411.11581)
- **ElectionSim:** introduces a poll-based presidential election benchmark (PPE) and reports "effectiveness and robustness"; no numbers in the abstract. — [arXiv 2410.20746](https://arxiv.org/abs/2410.20746)
- **EconAgent:** claims "more reasonable macroeconomic phenomena" than rule-based and learned baselines; abstract gives no empirical fit. — [arXiv 2310.10436](https://arxiv.org/abs/2310.10436)
- **GovSim:** no real-world validation; it is a benchmark of LLM cooperation (best survival rate below 54%). — [arXiv 2404.16698](https://arxiv.org/abs/2404.16698)
- **MiroFish, Concordia, Casevo:** no validation against real outcomes described on their repo pages. — [666ghj/MiroFish](https://github.com/666ghj/MiroFish); [google-deepmind/concordia](https://github.com/google-deepmind/concordia); [rgCASS/casevo](https://github.com/rgCASS/casevo)

### Inferences
- Validation types, strongest to weakest as evidenced here: (1) calibration to administrative totals and counts with stated targets (PolicyEngine, MATSim, Covasim); (2) individual-level held-out prediction against the same real people (Park et al.); (3) aggregate outcome match on a real event (SocioVerse election, AgentSociety 2 mobility, YuLan-OneSim housing); (4) reproduction of stylised facts (OASIS, EconAgent, AgentSociety v1); (5) none (MiroFish, most section F items).
- SocioVerse's 0.922 state accuracy should be read against the fact that most US states are not competitive; share of states called correctly is a forgiving metric, and vote-share RMSE (0.037 to 0.064) is the more informative number.
- For governance, deliberation and legislative simulators specifically, no outcome-level validation against real deliberative or legislative records was found in what was read; Digital Pantheon's grounding in the 2019 Flemish coalition formation is the nearest, unverified beyond the search summary.

### Gaps
- AgentTorch's NYC COVID validation data and metrics are not in the abstract; the full paper was not opened.
- Exact numbers for SocioVerse's news and economic tasks could not be mapped reliably from the results tables.
- EconAgent's reproduction of specific regularities (Phillips curve, Okun's law) is [PK]; the abstract does not state it.
- ElectionSim, PoliticalSim and Casevo validation details require the full papers (arXiv 2410.20746, 2611.39340, 2412.19498), which were not read.
- The Larooij and Törnberg review's counts (papers reviewed, share validating against data) are not in the abstract.
- Validation practice for ActivitySim, UrbanSim, OpenFisca, JUNE, OpenABM-Covid19 and BeforeIT.jl was not sourced today.

## What licences apply?

### Takeaway
Three licence clusters. Permissive (Apache-2.0, MIT, BSD-3) covers most LLM simulators and the US transport and land-use stack. Network copyleft (AGPL-3.0) covers the whole tax-benefit family plus AgentTorch, FLAME GPU 2, OpenMOLE and MiroFish. Classic copyleft (GPL-2.0/3.0) covers NetLogo, GAMA and the UK epidemic models. Several research code drops have no licence, and public FRED is non-commercial only.

### Cited Findings
Licences as detected by the GitHub API on 2026-12-11 unless another source is given; each repo URL is the citation.

- **Apache-2.0:** [Mesa](https://github.com/mesa/mesa); [AgentSociety](https://github.com/tsinghua-fib-lab/AgentSociety) (except its `commercial` folder); [OASIS](https://github.com/camel-ai/oasis); [Concordia](https://github.com/google-deepmind/concordia); [Generative Agents](https://github.com/joonspk-research/generative_agents); [SocioVerse](https://github.com/FudanDISC/SocioVerse); [YuLan-OneSim](https://github.com/RUC-GSAI/YuLan-OneSim); [Casevo](https://github.com/rgCASS/casevo); [Habermas Machine](https://github.com/google-deepmind/habermas_machine); [AgentScope](https://github.com/agentscope-ai/agentscope); [BeforeIT.jl](https://github.com/bancaditalia/BeforeIT.jl); [WarAgent](https://github.com/agiresearch/WarAgent)
- **MIT:** [TinyTroupe](https://github.com/microsoft/TinyTroupe); [GovSim](https://github.com/giorgiopiatti/GovSim); [Covasim](https://github.com/starsimhub/covasim); [Starsim](https://github.com/starsimhub/starsim); [Agents.jl](https://github.com/JuliaDynamics/Agents.jl); [AI Town](https://github.com/a16z-infra/ai-town); [EDSL](https://github.com/expectedparrot/edsl); [Sotopia](https://github.com/sotopia-lab/sotopia); [LLM Economist](https://github.com/sethkarten/LLM-Economist); [ElectionSim](https://github.com/amazingljy1206/ElectionSim)
- **BSD-3-Clause:** [ActivitySim](https://github.com/ActivitySim/activitysim); [UrbanSim](https://github.com/UDST/urbansim); [AI Economist](https://github.com/salesforce/ai-economist)
- **AGPL-3.0:** [AgentTorch](https://github.com/AgentTorch/AgentTorch) (README notes that network-deployed services must release source); [OpenFisca Core](https://github.com/openfisca/openfisca-core); [PolicyEngine US](https://github.com/PolicyEngine/policyengine-us); [PolicyEngine Core](https://github.com/PolicyEngine/policyengine-core); [OpenMOLE](https://github.com/openmole/openmole); [FLAME GPU 2](https://github.com/FLAMEGPU/FLAMEGPU2); [MiroFish](https://github.com/666ghj/MiroFish)
- **GPL-3.0:** [GAMA](https://github.com/gama-platform/gama); [JUNE](https://github.com/IDAS-Durham/JUNE); [OpenABM-Covid19](https://github.com/BDI-pathogens/OpenABM-Covid19); [Y Social](https://github.com/YSocialTwin/YSocial)
- **GPL-2.0:** [NetLogo](https://github.com/NetLogo/NetLogo); [SILO](https://github.com/msmobility/silo)
- **EPL-2.0:** [SUMO](https://github.com/eclipse-sumo/sumo)
- **Non-commercial EULA (not open source in the OSI sense):** [FRED public release](https://github.com/PublicHealthDynamicsLab/FRED)
- **No licence detected by GitHub:** [EconAgent](https://github.com/tsinghua-fib-lab/ACL24-EconAgent); [TaxAI](https://github.com/jidiai/TaxAI); [GenSim](https://github.com/TangJiakai/GenSim); [Plurals](https://github.com/josh-ashkinaze/plurals); [MATSim](https://github.com/matsim-org/matsim-libs) and [Repast Simphony](https://github.com/Repast/repast.simphony) (both are licensed, but the licence file is not at the repo root [PK]); detected as "other" (NOASSERTION): [Repast4Py](https://github.com/Repast/repast4py), [Tax-Calculator](https://github.com/PSLmodels/Tax-Calculator)

### Inferences
- A toolkit that wants permissive licensing can depend on, vendor or adapt Mesa, Concordia, OASIS, AgentSociety (minus the `commercial` folder), SocioVerse, TinyTroupe, Casevo, ActivitySim/PopulationSim-family code and Covasim/Starsim without copyleft obligations. Linking AgentTorch, OpenFisca, PolicyEngine or MiroFish code brings AGPL-3.0 terms, including source release for network services.
- Code licence and data licence are separate questions. SocioVerse's code is Apache-2.0 but the paper does not say the 10M-user pool is released; PolicyEngine's enhanced CPS is public but derives partly from IRS PUF imputations; FRED's population is the RTI dataset with its own terms. None of the data terms were checked.

### Gaps
- Exact licence text for MATSim, Repast, Tax-Calculator and Plurals was not opened; the bracketed values in section B and D tables are [PK].
- Licences of PopulationSim, eqasim, synthpop, policyengine-us-data, genagents, NomicLaw, Democracy-in-Silico and PoliticalSim code were not checked.
- What the AgentSociety `commercial` folder contains and under what terms was not checked.
- Data licences (RTI synthetic population, SocioVerse pool, Park et al. agent bank, PolicyEngine enhanced CPS) were not checked.
