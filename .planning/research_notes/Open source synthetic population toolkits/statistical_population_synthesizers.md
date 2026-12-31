# Open-source statistical synthetic population generators (state as of 2026-12-11)

Method note for the report writer. Repository facts (licence, language, stars, last push, latest release, archived flag) were read from the GitHub REST API, CRAN (crandb) and PyPI JSON on 2026-12-11; the link given is the page those facts belong to. "Last push" is the date of the most recent push to any branch, which can be a dependency bump rather than real development. Method descriptions are quoted from the repo/package description where one exists; where I added method detail from background knowledge it is listed under Inferences, not Cited Findings. Fifteen-call budget: READMEs were mostly not opened, so claims about input formats are thin and flagged in Gaps.

## Which tools exist?

### Takeaway
About 30 open tools exist across four families: transport-planning synthesizers (PopulationSim, PopGen, SynthPop, eqasim), statistical-agency/microsimulation packages (simPop, synthpop, humanleague, mlfit, mipfp), national pipelines (SPC, RTI, UrbanPop/Likeness, SPEW, GenSynthPop) and general tabular synthesizers (SDV/CTGAN, synthcity, mbi, MOSTLY AI SDK). The census-specific pipelines are the most numerous; the truly schema-agnostic ones are the small fitting libraries and the tabular synthesizers.

### Cited Findings

#### A. Transport-planning population synthesizers

- **PopulationSim** — ActivitySim consortium; BSD-3-Clause (licence file text confirmed; GitHub shows NOASSERTION); Python (repo language reported as Jupyter Notebook); 71 stars; last push 2026-11-30; latest release v0.10.0 on 2025-11-03 (same version on PyPI). Description: "An Open Platform for Population Synthesis". — [GitHub](https://github.com/ActivitySim/populationsim), [PyPI](https://pypi.org/project/populationsim/)
- PopulationSim originated from Oregon DOT's wish for a shared open platform adaptable to statewide, regional and urban transport planning. — [relatedrepos mirror of README](https://relatedrepos.com/gh/ActivitySim/populationsim)
- Conflict: an ecosyste.ms listing and a web search summary still show v0.5.1 "over 4 years ago" as latest; the GitHub releases API returned v0.10.0 (2025-11-03). The API is the primary source; the aggregator is stale. — [GitHub releases](https://github.com/ActivitySim/populationsim/releases); contradicted by [ecosyste.ms](https://science.ecosyste.ms/projects/78176)
- Active agency forks of PopulationSim: BayAreaMetro/populationsim (last push 2026-10-29) and RSGInc/populationsim (last push 2026-11-05). — [BayAreaMetro fork](https://github.com/BayAreaMetro/populationsim), [RSG fork](https://github.com/RSGInc/populationsim)
- **PopGen (ASU)** — legacy PopGen 2.0: `foss-transportationmodeling/popgen`, MIT on GitHub (PyPI metadata says Apache 2.0, a conflict), Python, 17 stars, last push 2018-10-10; PyPI latest is 2.0b2 uploaded 2015-09-24. Description: "A synthetic population generator for advanced microsimulation models of urban systems". — [GitHub](https://github.com/foss-transportationmodeling/popgen); licence contradicted by [PyPI](https://pypi.org/project/popgen/)
- PopGen implements both IPU and entropy-maximisation, selectable per run. — [SCAG-hosted TRB paper](https://scag.ca.gov/sites/main/files/file-attachments/populationsynthesizerpaper_trb.pdf)
- **PopGen3** — `tomnetutc/PopGen3`, Python 3 rewrite with CLI from the same ASU group (Pendyala); "Synthetic population generation and survey weighting in Python (IPF + IPU/entropy, household-person controls)"; no licence file detected; 3 stars; last push 2026-11-13. — [GitHub](https://github.com/tomnetutc/PopGen3)
- **SynthPop (UDST / UrbanSim)** — BSD-3-Clause; Python; 115 stars; last push 2021-11-16; latest release v0.1.1 on 2018-11-12 (PyPI `synthpop` 0.1.1, 2018-11-13). Description: "Synthetic populations from census data". — [GitHub](https://github.com/UDST/synthpop), [PyPI](https://pypi.org/project/synthpop/)
- **eqasim / synpp** — `eqasim-org/synpp`: MIT, Python, 22 stars, v1.8.1 released 2026-11-13; "Synthetic population pipeline code for eqasim" (a pipeline/caching runner, not a fitting algorithm). — [GitHub](https://github.com/eqasim-org/synpp)
- `eqasim-org/eqasim-france` (formerly `ile-de-france`; the old name redirects): GPL-2.0, Python, 74 stars, v1.6.0 released 2026-10-19, last push 2026-12-09; "An open synthetic population of Île-de-France for agent-based transport simulation". — [GitHub](https://github.com/eqasim-org/eqasim-france)
- Other eqasim regional pipelines: eqasim-switzerland (GPL-2.0, last push 2026-12-10), eqasim-california (GPL-2.0, last push 2025-12-01), eqasim-sao-paulo (GPL-2.0, last push 2023-07-06); eqasim-java simulation side GPL-2.0, last push 2026-12-10. — [eqasim-switzerland](https://github.com/eqasim-org/eqasim-switzerland), [eqasim-california](https://github.com/eqasim-org/eqasim-california), [eqasim-sao-paulo](https://github.com/eqasim-org/eqasim-sao-paulo), [eqasim-java](https://github.com/eqasim-org/eqasim-java)
- A 2026 preprint describes a diary-matching algorithm whose code is openly available as part of the eqasim-switzerland pipeline. — [arXiv 2611.41212](https://arxiv.org/pdf/2611.41212)
- **SPGen** (SMART Infrastructure Facility, Univ. of Wollongong) — GPL-3.0, Java, 3 stars, last push 2016-07-25; applied to New South Wales with 2006 census data. — [GitHub](https://github.com/smart-facility/SPGen)
- **Gen\*** (ANR Genstar) — Java "Generation of Synthetic Populations Library"; no licence detected by GitHub; 20 stars; last push 2022-11-16. — [GitHub](https://github.com/ANRGenstar/genstar)

#### B. Statistical-agency and microsimulation packages (R / Python / C++)

- **simPop** (Statistics Austria; Templ, Meindl, Kowarik et al.) — CRAN 2.1.3 published 2024-01-08, GPL (>= 2); GitHub repo `statistikat/simPop` has 33 stars and last push 2026-01-20. Title: "Simulation of Complex Synthetic Data Information". — [CRAN metadata](https://crandb.r-pkg.org/simPop), [GitHub](https://github.com/statistikat/simPop)
- The simPop paper groups population-synthesis approaches into synthetic reconstruction, combinatorial optimisation and model-based generation. — [Templ et al. 2017](https://digitalcollection.zhaw.ch/bitstream/11475/5698/3/2017_Templ_Simulation_of_synthetic_complex_data_R_package_simPop.pdf)
- **synthpop (R)** (Nowok, Raab, Dibben) — CRAN 1.9-3 published 2026-09-10, GPL-2 | GPL-3; GitHub 62 stars, last push 2026-09-10. Title: "Generating Synthetic Versions of Sensitive Microdata for Statistical Disclosure Control". — [CRAN metadata](https://crandb.r-pkg.org/synthpop), [GitHub](https://github.com/bnowok/synthpop)
- **Python ports of R synthpop**: (1) `py-synthpop` 0.1.2, uploaded 2020-01-29, homepage `hazy/synthpop` (that repo returned 404 on 2026-12-11); (2) `python-synthpop` 0.1.2, EUPL-1.2, uploaded 2025-05-25, by NGO Algorithm Audit, repo last push 2025-06-06, 5 stars; (3) `duonl/synthpop-py`, "A redesign of Synthpop in Python", EUPL-1.2, 6 stars, last push 2026-12-10. — [py-synthpop PyPI](https://pypi.org/project/py-synthpop/), [python-synthpop PyPI](https://pypi.org/project/python-synthpop/), [NGO-Algorithm-Audit repo](https://github.com/NGO-Algorithm-Audit/python-synthpop), [duonl/synthpop-py](https://github.com/duonl/synthpop-py)
- **humanleague** (Andrew P. Smith; SPENSER lineage) — "Microsynthesis using quasirandom sampling and/or IPF"; C++ core with Python and R bindings; MIT (CRAN: "MIT + file LICENCE"; repo licence file is the MIT year/holder stub); 19 stars; PyPI v2.4.5 released 2026-08-29; CRAN 2.3.2 published 2024-10-23; last push 2026-12-07. — [GitHub](https://github.com/virgesmith/humanleague), [CRAN metadata](https://crandb.r-pkg.org/humanleague), [PyPI](https://pypi.org/project/humanleague/)
- **SPENSER components**: `nismod/household_microsynth` (MIT, Python, 11 stars, last push 2022-09-26; "microsynthesising household populations from census data, including communal and unoccupied residences"); `nismod/microsimulation` (MIT, Python, 21 stars, last push 2021-03-18); `alan-turing-institute/daedalus` (MIT, last push 2021-01-20; UK local-authority-level dynamic microsimulation); `vivarium_population_spenser` (GPL-3.0, last push 2020-10-30). — [household_microsynth](https://github.com/nismod/household_microsynth), [microsimulation](https://github.com/nismod/microsimulation), [daedalus](https://github.com/alan-turing-institute/daedalus), [vivarium_population_spenser](https://github.com/alan-turing-institute/vivarium_population_spenser)
- The original SPENSER model is made up of five separate GitHub repositories, each running one part of the simulation. — [SPC technical overview](https://alan-turing-institute.github.io/uatk-spc/understanding_technical_overview.html)
- **neworder** (same author as humanleague) — "A dynamic microsimulation framework for python"; MIT; 21 stars; last push 2026-12-07. A simulation framework, not a synthesizer. — [GitHub](https://github.com/virgesmith/neworder)
- **mlfit** (successor to MultiLevelIPF) — "Implementation of algorithms that extend IPF to nested structures" (household + person controls); GPL-3; R; CRAN 0.5.3 published 2021-10-08; repo last push 2026-12-03; 14 stars. — [GitHub](https://github.com/mlfit/mlfit), [CRAN metadata](https://crandb.r-pkg.org/mlfit)
- **mipfp** — "Multidimensional Iterative Proportional Fitting and Alternative Models"; GPL-2; CRAN 3.2.3 published 2026-08-22. — [CRAN metadata](https://crandb.r-pkg.org/mipfp)
- **ipfp** — "Fast Implementation of the Iterative Proportional Fitting Procedure in C"; Apache-2.0; CRAN 1.0.2 published 2022-05-05. — [CRAN metadata](https://crandb.r-pkg.org/ipfp)
- **ipfn** (Python) — "Iterative Proportional Fitting for Python with N dimensions"; MIT; 108 stars; PyPI 1.4.4 uploaded 2021-12-30; repo last push 2024-05-10. — [GitHub](https://github.com/Dirguis/ipfn), [PyPI](https://pypi.org/project/ipfn/)
- **rakeR** (GPL-3, CRAN 0.2.1, 2017-10-10), **sms** (GPL-3, CRAN 2.3.1, 2015-11-15), **synthACS** (MIT, CRAN 1.7.1, 2022-10-26; tied to US ACS data) — older R spatial-microsimulation packages still on CRAN. — [rakeR](https://crandb.r-pkg.org/rakeR), [sms](https://crandb.r-pkg.org/sms), [synthACS](https://crandb.r-pkg.org/synthACS)
- **Spatial Microsimulation with R** (Lovelace & Dumont book code) — MIT; 128 stars; last push 2018-05-01. — [GitHub](https://github.com/Robinlovelace/spatial-microsim-book)
- **SynC** — R supplementary code for "SynC: A Unified Framework for Generating Synthetic Population with Gaussian Copula"; no licence detected; 21 stars; last push 2020-11-09. — [GitHub](https://github.com/winstonll/SynC)

#### C. National / regional pipelines

- **SPC – Synthetic Population Catalyst** (Alan Turing Institute, Urban Analytics Technology Platform) — MIT; 26 stars; latest release v2.1.0 on 2023-10-26; last push 2026-08-03. UK-specific; builds on SPENSER outputs. — [GitHub](https://github.com/alan-turing-institute/uatk-spc), [docs](https://alan-turing-institute.github.io/uatk-spc/understanding_technical_overview.html)
- **RTI U.S. Synthetic Household Population code** — `RTIInternational/rti_synth_pop`; Python; licence file is CC BY-NC-SA 4.0 (non-commercial, so not open source in the OSI sense); 24 stars; release v1 on 2024-06-18; last push 2025-12-26. Builds populations from US Census TIGER and ACS data with placement using ORNL LandScan USA. — [GitHub](https://github.com/RTIInternational/rti_synth_pop)
- RTI's 2019 dataset: more than 120 million households and 303 million individuals, built from ACS 2015–2019 5-year estimates; described in a Scientific Data paper (Jan 2025). — [RTI publication page](https://www.rti.org/publication/a-national-synthetic-populations-dataset-for-the-united-states), [DOAJ record](https://doaj.org/article/ef24b02cff3e407fa21843d42e1e70e3)
- **UrbanPop / Likeness (ORNL)** — the open code is the Likeness toolkit under the `likeness-pop` GitHub organisation: `livelike` ("A Population Synthesizer for High Demographic Resolution Analysis"; PyPI 1.5.3, 2026-02-12; 16 stars; last push 2026-12-06) and `pymedm` (P-MEDM in Python via jax/jaxopt; PyPI 2.2.8, 2026-02-10; last push 2026-11-02). Licence file header: "Copyright (c) 2025, UT-Battelle, LLC ... Open Source License" (GitHub reports NOASSERTION; exact terms not read). — [livelike](https://github.com/likeness-pop/livelike), [pymedm](https://github.com/likeness-pop/pymedm), [pymedm PyPI](https://pypi.org/project/pymedm/)
- Likeness comprises pymedm / pmedm_legacy (population synthesis), livelike and actlike (activity allocation); method is Penalized Maximum-Entropy Dasymetric Modeling on US ACS data. — [SciPy 2022 proceedings](https://proceedings.scipy.org/articles/majora-212e5952-014), [SciPy 2023 update](https://proceedings.scipy.org/articles/gerudo-f2bc6f59-00c)
- UrbanPop scales synthetic populations and activity spaces to county, state or nationwide US coverage on ORNL HPC. — [ORNL UrbanPop page](https://research.ornl.gov/urbanpop/)
- **SPEW** (CMU; Richardson, Ventura et al.) — R package; no licence detected by GitHub; 14 stars; last push 2017-11-03. — [GitHub](https://github.com/leerichardson/spew), [arXiv 1701.02383](https://arxiv.org/pdf/1701.02383)
- **GenSynthPop (R)** — `TabeaSonnenschein/GenSynthPop`; "functions that help create a spatially explicit synthetic population based on s[tratified census data]"; licence file is the MIT year/holder stub (GitHub reports "other"); 12 stars; last push 2026-11-09. — [GitHub](https://github.com/TabeaSonnenschein/GenSynthPop)
- **GenSynthPop-Python** — "A sample-free tool to construct Synthetic Populations and Households from mixed-aggregation [data]"; GPL-3.0; 5 stars; last push 2024-09-26. Companion dataset repo: synthetic population for The Hague South-West (GPL-3.0, last push 2024-06-21). — [GenSynthPop-Python](https://github.com/A-Practical-Agent-Programming-Language/GenSynthPop-Python), [The Hague dataset](https://github.com/A-Practical-Agent-Programming-Language/Synthetic-Population-The-Hague-South-West)
- **SynthPops** (Institute for Disease Modeling) — "Create synthetic populations for COVID-19 epidemic analyses" (contact-network populations: households, schools, workplaces); MIT; Python; 50 stars; release v1.8.0 on 2021-05-08; last push 2026-06-04. — [GitHub](https://github.com/synthpops/synthpops)
- **Synthea** (MITRE, `synthetichealth`) — "Synthetic Patient Population Simulator"; Apache-2.0; Java; 3,516 stars; rolling `master-branch-latest` release dated 2026-11-25. Simulates patient life histories and medical records rather than fitting census marginals. — [GitHub](https://github.com/synthetichealth/synthea)

#### D. Australian tools (ABS Census)

- **Sample-free method of arXiv:2008.11660** (Wickramasinghe, Singh, Padgham; RMIT) — builds a Melbourne population from ABS census joint marginals without a microdata sample; 4.5 million persons in 1.8 million households in about three minutes; CSV output; code hosted on GitHub. — [arXiv 2008.11660](https://arxiv.org/abs/2008.11660)
- The matching repo is `agentsoz/synthetic-population`: "Full synthetic population for Melbourne's 4+ million residents"; Java; no licence detected by GitHub; 12 stars; last push 2023-12-21; **archived**. — [GitHub](https://github.com/agentsoz/synthetic-population)
- A later Melbourne activity-based model reports its output population (unique persons in unique households assigned to known street addresses) is made available through its GitHub repository. — [arXiv 2111.10061](https://arxiv.org/pdf/2111.10061)
- `matsim-melbourne/demand` — "MATSim Melbourne demand"; MIT; R; 6 stars; last push 2026-09-02. — [GitHub](https://github.com/matsim-melbourne/demand)
- `danhphan/auspopsyn` — "Australian Population Synthesis"; Apache-2.0; Jupyter; 0 stars; last push 2021-08-22. — [GitHub](https://github.com/danhphan/auspopsyn)
- SPGen (section A) was applied to New South Wales with 2006 census data. — [GitHub](https://github.com/smart-facility/SPGen)
- A BITRE staff paper (May 2020) states Australia had no fully validated, operational, open-access microsimulation model and that spatial microdata is a major barrier. — [BITRE staff paper](https://www.bitre.gov.au/sites/default/files/documents/bitre-staff-paper-for-pop-syn-may-2020.pdf)
- NATSEM publishes SA2-level 2016 synthetic estimates (small-area indicators from a reweighted survey; not person records). — [data.gov.au](https://data.gov.au/data/dataset/c6e6e42d-1e27-4fd2-a928-398ccc70719e)

#### E. General tabular synthesizers (learn from a sample)

- **SDV (Synthetic Data Vault)** — DataCebo; Python; 3,619 stars; v2.2.0 released 2026-11-06; last push 2026-12-08. Licence is **Business Source License 1.1** (licensor DataCebo, Inc.), which is source-available, not OSI open source. — [GitHub](https://github.com/sdv-dev/SDV), [licence file](https://github.com/sdv-dev/SDV/blob/main/LICENSE)
- **CTGAN** — DataCebo; "Conditional GAN for generating synthetic tabular data"; 1,582 stars; v0.13.0 released 2026-10-30; also Business Source License 1.1. — [GitHub](https://github.com/sdv-dev/CTGAN)
- **Copulas** — DataCebo; "A library to model multivariate data using copulas"; 660 stars; PyPI 0.15.0 on 2026-10-30; GitHub reports NOASSERTION (licence text not read; likely the same BSL). **SDMetrics** is MIT (266 stars). — [Copulas](https://github.com/sdv-dev/Copulas), [SDMetrics](https://github.com/sdv-dev/SDMetrics)
- **synthcity** (van der Schaar lab) — "A library for generating and evaluating synthetic tabular data for privacy, fairness and data augmentation"; Apache-2.0; 703 stars; PyPI 0.2.12 on 2025-05-08; last push 2026-04-21. — [GitHub](https://github.com/vanderschaarlab/synthcity)
- **MOSTLY AI Synthetic Data SDK** — Apache-2.0; 806 stars; last push 2026-12-03; engine repo also Apache-2.0. — [SDK](https://github.com/mostly-ai/mostlyai), [engine](https://github.com/mostly-ai/mostlyai-engine)
- **mbi / Private-PGM** (McKenna) — "general-purpose tools for estimating discrete distributions from noisy observations of their marginals"; Apache-2.0; 121 stars; last push 2026-11-30. — [GitHub](https://github.com/ryan112358/mbi)
- **DataSynthesizer** — MIT; 280 stars; last push 2026-07-15. — [GitHub](https://github.com/DataResponsibly/DataSynthesizer)
- **SmartNoise SDK** (OpenDP) — "differentially private processing of tabular and relational data"; MIT; 307 stars; last push 2026-12-05. — [GitHub](https://github.com/opendp/smartnoise-sdk)
- **pgmpy** — Bayesian-network toolkit usable for BN-based synthesis; MIT; 3,398 stars; last push 2026-12-10. — [GitHub](https://github.com/pgmpy/pgmpy)
- **TabDDPM** (MIT, 568 stars, last push 2024-07-13) and **TabSyn** (Apache-2.0, 211 stars, last push 2024-07-15) — diffusion models for tabular data; research code, not maintained since 2024. — [TabDDPM](https://github.com/yandex-research/tab-ddpm), [TabSyn](https://github.com/amazon-science/tabsyn)
- **GReaT / be_great** — "synthesizing tabular data using pretrained large language models"; MIT; 377 stars; last push 2026-11-15. — [GitHub](https://github.com/tabularis-ai/be_great)
- Archived: `gretelai/gretel-synthetics` (archived, last push 2025-06-24) and `microsoft/synthetic-data-showcase` (MIT, Rust, archived, last push 2026-09-22). — [gretel-synthetics](https://github.com/gretelai/gretel-synthetics), [synthetic-data-showcase](https://github.com/microsoft/synthetic-data-showcase)

#### F. Newer work, 2024–2026 (LLM- and diffusion-based)

- **LLM-Population-Generator** (Newcastle Univ.; PLOS ONE 2026, "A large language model framework for sample-free population synthesis") — generates household-structured populations from aggregate demographic data with an LLM; MIT; Python; 0 stars; v1.0.0 tagged; last push 2026-03-27. Companion experiments repo MIT, last push 2026-04-14. — [paper record](https://paperity.org/p/371549529/a-large-language-model-framework-for-sample-free-population-synthesis), [library](https://github.com/MJones235/LLM-Population-Generator), [experiments](https://github.com/MJones235/Synthetic-Population-Experiments)
- **LLMSynthor** (McGill) — turns a pretrained LLM into a macro-aware simulator producing micro-records that match target macro-statistics. Repo has 20 stars, last push 2025-07-03, **no licence**, and its top-level contents are only `README.md` and `resources` (no code visible on 2026-12-11). — [arXiv 2505.14752](https://arxiv.org/html/2505.14752v2), [GitHub](https://github.com/YihongT/LLMSynthor)
- "Using Zero-Shot LLM-Generated Survey Data for Geographically Explicit Population Synthesis" (2026) feeds LLM-generated health survey records into a conventional IPF workflow at census-tract level and concludes it is promising as supplementary input but not a replacement for real survey data. — [arXiv 2605.27401](https://arxiv.org/abs/2605.27401)
- "LLM for feasible and diverse population synthesis" (May 2025) treats LLMs as semantically informed population generators. — [arXiv 2505.04196](https://arxiv.org/pdf/2505.04196v1)
- "Generating Feasible and Diverse Synthetic Populations Using Diffusion Models" (Aug 2025) proposes a diffusion-based synthesizer aimed at structural zeros; it cites Kang et al., WSC 2023, as earlier diffusion work. No code link found. — [arXiv 2508.09164](https://arxiv.org/pdf/2508.09164)
- Masked diffusion for travel diaries (Oct 2026), code at `PascalJD/diarybridge-release` (1 star, last push 2026-10-12). Synthesises diaries, not the base population. — [arXiv 2610.17109](https://arxiv.org/pdf/2610.17109), [GitHub](https://github.com/PascalJD/diarybridge-release)
- **DATGAN** code (`glederrey/SynthPop`) — GAN with expert-knowledge DAG for synthetic populations; no licence detected; last push 2022-12-21. — [GitHub](https://github.com/glederrey/SynthPop)
- **NVIDIA NeMo Data Designer** — Apache-2.0; 2,453 stars; v1.2.0 released 2026-12-10; generates synthetic data "from scratch or from seed data". It is the pipeline behind the Nemotron-Personas datasets, which sample demographic attributes from official statistics and then generate persona narratives with LLMs. — [GitHub](https://github.com/NVIDIA-NeMo/DataDesigner), [NVIDIA design note](https://docs.nvidia.com/nemo/datadesigner/latest/dev-notes/designing-nemotron-personas.md)
- `joelnmdyer/synthpop` — "Populating agent-based models with agents who give rise to dynamics and scenarios of inter[est]"; MIT; 9 stars; last push 2025-01-16. — [GitHub](https://github.com/joelnmdyer/synthpop)

#### G. Reviews

- Chapuis, Taillandier & Drogoul (JASSS 2022) review synthetic-population generation methods and practice across JASSS papers 2011–2021. — [HAL copy](https://hal.inrae.fr/hal-04106638/file/6.pdf)
- Müller & Axhausen (2010) summarise population synthesizers as sharing a fitting stage and an allocation stage. — [ETH research collection](https://www.research-collection.ethz.ch/mapping/eserv/eth:1650/eth-1650-01.pdf)
- Ramadan & Sisiopiku give a chronological critical review of population synthesis for activity-based transport models. — [IntechOpen](https://www.intechopen.com/online-first/67163)

### Inferences
- Method attributions not quoted above come from background knowledge of the literature and were not re-verified this session: PopulationSim uses entropy-maximising list balancing with multi-level geographies and integerisation; SynthPop (UDST) uses IPF/IPU on ACS + PUMS; simPop combines IPF/calibration, model-based generation and simulated annealing; R synthpop uses sequential CART/parametric models fitted to a microdata sample; SPC and SPENSER use humanleague's quasirandom integer IPF (QISI); eqasim uses census-sample reweighting plus statistical matching to travel surveys; SPEW uses sampling from PUMS with IPF options; Synthea uses rule-based disease modules.
- "popsynth" on PyPI is an astrophysical population-synthesis code, not a demographic tool; GitHub searches for "population synthesis" are dominated by stellar codes, so demographic tools are easier to find under "synthetic population".
- The LLM/diffusion work of 2024–2026 is research-grade: the repos found have 0–20 stars, one has no code, and none has a second release.

### Gaps
- READMEs were not opened for most repos, so exact input file formats (e.g. which control tables, seed-sample layout) are not documented here.
- Could not confirm the licence of SPEW, Gen\*, PopGen3, SynC or `agentsoz/synthetic-population`; GitHub detects none, which legally means all rights reserved unless a licence is stated elsewhere in the repo.
- Did not confirm that `agentsoz/synthetic-population` is the exact repo cited in arXiv:2008.11660 by reading the paper's link; the match rests on organisation, description and the paper's statement that code is on GitHub.
- Did not read the full UT-Battelle licence text for livelike/pymedm, nor the Copulas/RDT licence files.
- No code found for the diffusion paper arXiv 2508.09164 or for Kang et al. WSC 2023.
- No Australian-specific tool maintained in 2026 was found beyond `matsim-melbourne/demand`; no national ABS-based open synthesizer was found.
- Closed/commercial tools for contrast were not researched with sources this session. From memory only, unverified: Replica (US synthetic population + mobility, commercial), PTV Visum/population synthesis modules, Caliper TransCAD population synthesis, Gretel and Tonic (commercial tabular synthesis), Aaru and similar LLM-persona simulation vendors. The report writer should treat these as unsourced.

## Which are generic enough to synthesise non-census populations?

### Takeaway
The schema-agnostic options are the fitting libraries (humanleague, ipfn, mipfp, ipfp, mlfit), PopulationSim/PopGen3 if a seed sample and control tables are supplied, and every sample-based tabular synthesizer (R synthpop, simPop, synthcity, MOSTLY AI SDK, mbi, DataSynthesizer, SDV under BSL). Pipelines such as SPC, RTI, UrbanPop/Likeness, eqasim, SynthPop (UDST), SPEW and SynthPops are tied to one country's census products.

### Cited Findings
- humanleague's interface is defined on arrays of marginals ("Microsynthesis using quasirandom sampling and/or IPF") with no census-specific schema. — [GitHub](https://github.com/virgesmith/humanleague)
- ipfn, mipfp and ipfp are pure N-dimensional IPF implementations over arbitrary arrays. — [ipfn](https://github.com/Dirguis/ipfn), [mipfp](https://crandb.r-pkg.org/mipfp), [ipfp](https://crandb.r-pkg.org/ipfp)
- mlfit extends IPF "to nested structures", i.e. any two-level grouping (household–person in its own framing). — [GitHub](https://github.com/mlfit/mlfit)
- PopGen3 describes itself as "synthetic population generation and survey weighting" with household-person controls, i.e. a general reweighting tool over user-supplied controls. — [GitHub](https://github.com/tomnetutc/PopGen3)
- PopulationSim v0.5.1 release notes added absolute-weight constraints for survey weighting, showing use beyond census synthesis. — [GitHub releases](https://github.com/ActivitySim/populationsim/releases)
- mbi estimates discrete distributions from (noisy) marginals alone, with no microdata sample required. — [GitHub](https://github.com/ryan112358/mbi)
- R synthpop is framed as generating synthetic versions of any sensitive microdata, not census data specifically. — [CRAN metadata](https://crandb.r-pkg.org/synthpop)
- SDV handles "single table, multi table and sequential data". — [PyPI](https://pypi.org/project/sdv/)
- NeMo Data Designer generates data "from scratch or from seed data", with user-defined columns. — [GitHub](https://github.com/NVIDIA-NeMo/DataDesigner)
- Tied to specific national inputs: RTI code (US TIGER + ACS + LandScan USA), synthACS (ACS), SPC and SPENSER (UK), eqasim-france (French census and surveys), livelike (US ACS). — [RTI](https://github.com/RTIInternational/rti_synth_pop), [synthACS](https://crandb.r-pkg.org/synthACS), [SPC](https://github.com/alan-turing-institute/uatk-spc), [eqasim-france](https://github.com/eqasim-org/eqasim-france), [livelike](https://github.com/likeness-pop/livelike)
- GenSynthPop-Python is described as sample-free and working from "mixed-aggregation" tables, which suggests arbitrary stratified marginals. — [GitHub](https://github.com/A-Practical-Agent-Programming-Language/GenSynthPop-Python)

### Inferences
- For a customer base or firmographic population from marginals only (no sample), the practical open choices are humanleague (integer populations directly from marginals), ipfn/mipfp (fractional joint table, then sample), mbi (graphical-model fit to marginals) and GenSynthPop (conditional-table chaining). None assumes "person" or "household" semantics.
- For a population from a sample plus marginals, PopulationSim and PopGen3 work on any attribute schema, but their two-level household/person structure maps naturally only to nested entities (e.g. company → establishments, account → users).
- For a population from a sample alone, synthcity, MOSTLY AI SDK, R synthpop and simPop are the permissively or copyleft-licensed options; SDV/CTGAN need a BSL check for production use.
- Copula and deep generative models need a real sample; they cannot start from published marginals, which is the usual situation for census-style inputs.

### Gaps
- No source found that demonstrates any of the transport synthesizers being applied to firms or customers; generality here is inferred from their interfaces.
- Did not verify how much census-specific configuration PopulationSim requires in practice.

## Which are actively maintained vs. abandoned?

### Takeaway
Actively maintained in late 2026: PopulationSim, humanleague, eqasim/synpp, R synthpop, Likeness (livelike/pymedm), Synthea, SDV/CTGAN, MOSTLY AI SDK, mbi, NeMo Data Designer, mipfp. Dormant or abandoned: SynthPop (UDST), legacy PopGen, SPEW, SPGen, Gen\*, the SPENSER repos, the RMIT Melbourne synthesizer (archived), TabDDPM/TabSyn.

### Cited Findings
- Active (release in 2025–2026): PopulationSim v0.10.0 (2025-11-03); humanleague v2.4.5 (2026-08-29); synpp v1.8.1 (2026-11-13); eqasim-france v1.6.0 (2026-10-19); R synthpop 1.9-3 (2026-09-10); mipfp 3.2.3 (2026-08-22); livelike 1.5.3 (2026-02-12); pymedm 2.2.8 (2026-02-10); SDV v2.2.0 (2026-11-06); CTGAN v0.13.0 (2026-10-30); Data Designer v1.2.0 (2026-12-10); Synthea rolling build (2026-11-25). — [PopulationSim](https://github.com/ActivitySim/populationsim/releases), [humanleague](https://pypi.org/project/humanleague/), [synpp](https://github.com/eqasim-org/synpp), [eqasim-france](https://github.com/eqasim-org/eqasim-france), [synthpop](https://crandb.r-pkg.org/synthpop), [mipfp](https://crandb.r-pkg.org/mipfp), [livelike](https://pypi.org/project/livelike/), [pymedm](https://pypi.org/project/pymedm/), [SDV](https://github.com/sdv-dev/SDV), [CTGAN](https://github.com/sdv-dev/CTGAN), [Data Designer](https://github.com/NVIDIA-NeMo/DataDesigner), [Synthea](https://github.com/synthetichealth/synthea)
- Slow but alive: simPop (CRAN 2.1.3 from 2024-01-08; repo push 2026-01-20); SPC (last release v2.1.0 2023-10-26; push 2026-08-03); mlfit (CRAN 2021; push 2026-12-03); synthcity (PyPI 2025-05-08; push 2026-04-21); GenSynthPop R (push 2026-11-09); PopGen3 (push 2026-11-13, no releases checked); RTI code (v1 2024-06-18; push 2025-12-26); SynthPops (release 2021; push 2026-06-04). — [simPop](https://github.com/statistikat/simPop), [SPC](https://github.com/alan-turing-institute/uatk-spc), [mlfit](https://github.com/mlfit/mlfit), [synthcity](https://github.com/vanderschaarlab/synthcity), [GenSynthPop](https://github.com/TabeaSonnenschein/GenSynthPop), [PopGen3](https://github.com/tomnetutc/PopGen3), [RTI](https://github.com/RTIInternational/rti_synth_pop), [SynthPops](https://github.com/synthpops/synthpops)
- Dormant/abandoned: SynthPop UDST (last release 2018, last push 2021-11-16); legacy PopGen (2018-10-10); SPEW (2017-11-03); SPGen (2016-07-25); Gen\* (2022-11-16); household_microsynth (2022-09-26); nismod/microsimulation (2021-03-18); daedalus (2021-01-20); SynC (2020-11-09); auspopsyn (2021-08-22); GenSynthPop-Python (2024-09-26); TabDDPM and TabSyn (mid-2024); ipfn (2024-05-10). — [SynthPop](https://github.com/UDST/synthpop), [PopGen](https://github.com/foss-transportationmodeling/popgen), [SPEW](https://github.com/leerichardson/spew), [SPGen](https://github.com/smart-facility/SPGen), [Gen*](https://github.com/ANRGenstar/genstar), [household_microsynth](https://github.com/nismod/household_microsynth), [GenSynthPop-Python](https://github.com/A-Practical-Agent-Programming-Language/GenSynthPop-Python), [ipfn](https://github.com/Dirguis/ipfn)
- Explicitly archived: `agentsoz/synthetic-population`, `gretelai/gretel-synthetics`, `microsoft/synthetic-data-showcase`. — [agentsoz](https://github.com/agentsoz/synthetic-population), [gretel](https://github.com/gretelai/gretel-synthetics), [Microsoft](https://github.com/microsoft/synthetic-data-showcase)
- RSG noted that official PopulationSim releases had fallen behind ActivitySim, its main dependency (older statement; v0.10.0 in Nov 2025 postdates it). — [RSG](https://rsginc.com/report-publication/populationsim-software/)

### Inferences
- Star counts are low across the whole census-synthesis family (PopulationSim 71, UDST SynthPop 115, humanleague 19) compared with general tabular synthesizers (SDV 3.6k, Synthea 3.5k, Data Designer 2.5k). Stars understate institutional use: PopulationSim is run by US planning agencies through their own forks.
- A small IPF library with no recent commits (ipfn, ipfp) is low-risk to depend on because the algorithm is fixed; a dormant pipeline tied to census file layouts (SynthPop UDST, SPEW) is high-risk because the inputs change with each census.

### Gaps
- Commit activity was judged from last-push dates only; no contributor counts or issue-response times were checked.
- Notable-user lists were not verified per tool. Sourced users: Oregon DOT (PopulationSim origin), Bay Area MTC and RSG (active forks), Alan Turing Institute and Leeds (SPENSER/SPC), ORNL (Likeness). Other commonly cited users were not checked.

## What licences apply, and are ready-made synthetic population datasets openly released?

### Takeaway
Licences split into permissive (BSD-3: PopulationSim, UDST SynthPop; MIT: humanleague, synpp, SPC, ipfn; Apache-2.0: Synthea, synthcity, mbi, MOSTLY AI, Data Designer), copyleft (GPL: simPop, R synthpop, mlfit, mipfp, eqasim pipelines, GenSynthPop-Python; EUPL-1.2: Python synthpop ports) and non-open (SDV and CTGAN under BSL 1.1; RTI code under CC BY-NC-SA 4.0). Several ready-made national datasets are published under CC BY 4.0.

### Cited Findings
- SDV and CTGAN licence files are Business Source License 1.1 with DataCebo, Inc. as licensor. — [SDV licence](https://github.com/sdv-dev/SDV/blob/main/LICENSE), [CTGAN repo](https://github.com/sdv-dev/CTGAN)
- RTI's synthesis code is licensed CC BY-NC-SA 4.0. — [GitHub](https://github.com/RTIInternational/rti_synth_pop)
- RTI offers its 2010 national and state baseline synthetic population datasets free for non-commercial use. — [RTI SynthPop page](https://www.rti.org/impact/synthpop)
- Nemotron-Personas-USA: about 6 million personas aligned with US Census Bureau and BLS statistics, released under CC BY 4.0; the wider collection spans seven countries and nine language variants with about 53 million personas. — [Hugging Face blog](https://huggingface.co/blog/nvidia/nemotron-personas-usa), [NVIDIA design note](https://docs.nvidia.com/nemo/datadesigner/latest/dev-notes/designing-nemotron-personas.md)
- SynPop-DE: about 40 million German households built with generative neural networks, open on Zenodo (v0.1, 2026-05-31, about 17.5 GB). — [Zenodo](https://zenodo.org/records/20439916)
- Sweden: synthetic population of agents, households and activity-travel patterns, published open access under CC BY. — [Chalmers full text](https://research.chalmers.se/publication/535909/file/535909_Fulltext.pdf)
- Canada: open-source synthetic population of individuals and households for 2021, 2023 and 2030, CC BY 4.0. — [PMC article](https://pmc.ncbi.nlm.nih.gov/articles/PMC11458621/)
- Great Britain: synthetic population dataset for small-area health and socio-economic outcomes (Scientific Data 2022), CC BY 4.0. — [White Rose eprint](https://eprints.whiterose.ac.uk/id/eprint/183169/)
- World Bank synthetic census of an imaginary country: 10,003,891 individuals, CC BY 4.0, for training and simulation. — [World Bank Microdata Library](https://microdata.worldbank.org//catalog/5908)
- SPEW outputs are on Zenodo as per-country datasets in the "Synthetic populations for regions of the World" community; inputs include IPUMS-International microdata. — [Zenodo community](https://zenodo.org/communities/synpop_world/about), [example record](https://zenodo.org/record/574059)
- The Hague South-West synthetic population is published as a GPL-3.0 repository. — [GitHub](https://github.com/A-Practical-Agent-Programming-Language/Synthetic-Population-The-Hague-South-West)
- eqasim-france describes itself as "an open synthetic population of Île-de-France". — [GitHub](https://github.com/eqasim-org/eqasim-france)
- ORNL's UrbanPop page and paper describe the framework as open and reproducible but state no data licence. — [ORNL](https://research.ornl.gov/urbanpop/)

### Inferences
- BSL 1.1 and CC BY-NC-SA both restrict commercial or production use, so SDV, CTGAN and the RTI code fail a strict "open-source only" filter even though their source is public.
- GPL-licensed pipelines (eqasim, simPop, synthpop, mlfit) constrain redistribution of derived code but not of the generated datasets.
- Repos with no detected licence (SPEW, Gen\*, PopGen3, SynC, LLMSynthor, agentsoz) cannot safely be reused or vendored.
- No openly licensed ready-made Australian synthetic population was found; the Melbourne population is in an archived repo with no stated licence.

### Gaps
- Licence of GLOPOP-S (global synthetic population) was not stated in the result found; its repo was not located.
- Licence and country list of the non-US Nemotron-Personas datasets were not confirmed (whether Australia is included is unknown).
- Licences of the SPEW Zenodo records, the SynPop-DE record and the RTI 2019 dataset were not read from their record pages.
- Whether eqasim distributes generated population files or only the pipeline (inputs must be obtained from French agencies) was not checked.
