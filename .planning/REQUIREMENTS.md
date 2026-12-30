# Requirements: AGORA-BENCH

**Defined:** 2026-12-08
**Core Value:** Each of H1-H5 resolves to a pre-registered outcome (supported, falsified or inconclusive) from confirmatory runs, with the harness, simulator and analysis reproducible from the repo.

**Conventions.** "Spec" is the repo-root `PROJECT.md`; "spec Phase N" is its section 6.2 numbering; "Phase N" is the roadmap numbering (roadmap Phase N+1 = spec Phase N; roadmap Phase 1 is the de-risking phase). **[Conditional]** marks work that runs only if its stated trigger fires. **[Exploratory]** marks work outside the confirmatory family. Requirements were derived from the spec and `.planning/intel/constraints.md` because the ingest had no PRD.

## v1 Requirements

### Setup and Reproducibility (SETUP)

- [x] **SETUP-01**: `configs/` pins exact checkpoint revision hashes, tokenizer files, library versions and weight-file hashes for the seven citizen families (Google Gemma `gemma-4-E4B-it`, Qwen `Qwen3.5-9B`, IBM Granite `granite-4.1-8b`, Mistral `Ministral-3-8B-Instruct-2512`, NII `llm-jp-4-8b-instruct`, Zhipu `GLM-4-9B-0414`, NVIDIA `Nemotron-Nano-9B-v2`; `configs/models.lock.yaml`) and the three 24B-70B synthesizer checkpoints (`Qwen4-35B-A3B`, `Muse-Glimmer-30B`, `Inkling-2-Mini`; `configs/synthesizers.yaml`; one per lineage, none sharing a lineage with a citizen model; a lineage is the set of models descended from the same trained weights, whatever lab or family name they carry, so two models of one family can be of different lineages), and designates `gemma4_e4b` as the default base used by Arms 2, 3, 3b and 4b, with `qwen35_9b` as the fallback; a script verifies local files against the pins
- [x] **SETUP-02**: The current spec commit is tagged in git as the pre-registration baseline
- [x] **SETUP-03**: Data-licence checks are started and tracked in a repo log with status per source (open, confirmed, blocked): Travis County parcel roll and layer, Austin portal datasets, ABS Census DataPacks, Brisbane portal datasets
- [x] **SETUP-04**: Repo directories from spec 6.1 are created as code lands (no empty scaffolding), the Python environment is pinned by lockfile, and a seed registry in `configs/` defines disjoint development and confirmatory seed sets

### Router and Toy Simulator (ROUT)

- [x] **ROUT-01**: `router/` implements the six-graph ensemble (Macro-Fiscal, Labor/Commute, Housing/Parcel, Ecological/Grid, Cry-Wolf, Strategic Weight-Farming Lobbyist), each emitting a probability of material impact y_hat(g,d,i,L) per citizen and bill
- [x] **ROUT-02**: Domain-scoped decaying weights w(g,d) over {fiscal, labor, housing, ecological}: absolute skill in [0,1] against a base-rate forecaster, not normalised across graphs, exponential forgetting lambda (start 0.85) applied only when a new score settles, weight frozen while a graph issues no predictions
- [x] **ROUT-03**: Inclusive union admission: citizen i joins guild G(L) if max over g and d in D(L) of w(g,d) x y_hat(g,d,i) >= tau_blast (0.15, or 0.10 for high-novelty or irreversible bills)
- [x] **ROUT-04**: Cost-weighted strictly proper scoring rule with false negatives penalised more than false positives (alpha_FN:alpha_FP start 4:1, configurable over {2,4,10}); a unit test shows systematic over-claiming scores below truthful reporting at each ratio
- [x] **ROUT-05**: Multi-horizon deferred settlement: each prediction declares h in {1,4,8,16} quarters; unmatured predictions are escrowed and scored only at t+h
- [x] **ROUT-06**: An 18-quarter warm start on a scripted routine-bill stream (uniform initial weights, no hidden externality, no agent deliberation) is identical across arms for a given seed, each arm's router applies its own scoring rule to it, and warm-up quarters are excluded from the T=16 outcome metrics
- [x] **ROUT-07**: Naive router with Arm 4d logic: one global weight per graph pooled over domains, symmetric short-horizon scoring at t+1, no domain scoping, no asymmetry, no novelty lane, no petition override
- [x] **ROUT-08**: A CPU-only toy Scenario 2 with scripted citizens who vote directly from their utility functions shows the naive router fails to admit the harmed peripheral households and the anti-capture router admits them; this is a repeatable test, not a one-off script
- [ ] **ROUT-09**: Novelty lane: a bill is high-novelty when its maximum cosine similarity to historical statutes falls below the 10th percentile of that statistic over the warm-start stream; novelty-lane bills fill up to 10% extra guild seats from the highest predictions of graphs below tau_blast and inherit mandatory reversibility (automatic sunset plus lowered reversal threshold)
- [ ] **ROUT-10**: Citizen petition override: each agent screens the bill summary against its own Tier-3 stake vector (no graph input) to set one risk flag; a petition fires when 25% of a zone x tenure cluster flags (about 8 of 31 at N=500), capped at 2 petitions per cluster per quarter, and forces self-admission into G(L)
- [ ] **ROUT-11**: Adversarial metric instrumentation: simulated civic auditors can register newly observed harm variables mid-simulation, which triggers retroactive penalty audits on graphs that omitted them
- [ ] **ROUT-12**: The Phase 1 `router/` package is extended (not rewritten) and wired to CivisSim: graphs forecast over the closed DSL op vocabulary against real simulator state deltas; the six graphs, the scripted warm-start stream on CivisSim and the DSL are unit-tested
- [ ] **ROUT-13**: Each Scenario 2 catch channel (graph, petition, instrumentation) is logged per bill and can be switched off independently, so the Phase 6 knockouts need no router changes

### Serving Spike (SPIKE)

- [x] **SPIKE-01**: On the target cluster with vLLM or SGLang, one base model with several dummy LoRA adapters serves 500 concurrent persona prompts; tokens/s, p50/p95 latency and GPU count are recorded, and a GPU-hours-per-run figure (N=500, 16 quarters) is derived with its assumptions written down (calls per quarter, tokens per call, guild size, panel depth), replacing the unmeasured 5-7.8 estimate
- [x] **SPIKE-02**: Serving 500 distinct adapters in one run (needed by Arm 4e) is measured (load/swap cost, memory, throughput) and a practical / not-practical verdict with the numbers is recorded
- [x] **SPIKE-03**: The mechanism that serves Tier-1 plus Tier-2 additive composition, Tier-1-off variants and convex soups of up to 2 baselines is demonstrated, and the number of distinct adapter variants a single run needs is counted

### Tier-1 Pilot (PILOT)

- [x] **PILOT-01**: A pilot set of 1-2k dialogues for one model family is generated by the spec 2.2 recipe (rejected sycophantic or unjustified-flip trajectories; chosen defence, legitimate-update and fabricated-evidence-rejection trajectories), on topics disjoint from the pilot Suite A slice
- [x] **PILOT-02**: One Tier-1 adapter is trained on the pilot set (r=32, alpha=64, all attention and MLP projections)
- [x] **PILOT-03**: A minimal Suite A runner measures FCAR with its TFAR guard and control (and DCR_social, EUR_evidence, FECR) on a 20-scenario held-out slice, base vs adapter; a go/no-go threshold is written down before the run and a GO or NO-GO decision for the full dataset build is recorded
- [x] **PILOT-04**: The served-FP8 against fp32-reference logit comparison (the D-10 harness) is repeated on the trained pilot Tier-1 adapter and the result is recorded. Added 2026-12-11 as the condition of the user's D-10 ruling (`spike03.json` `user_ruling`)

### Data and Finetuning (DATA, TRAIN)

- [ ] **DATA-01**: `syco_unlearn_v1` (about 15k-25k multi-turn dialogues, 3-5 turn adversarial policy debates) contains rejected, chosen and fabricated-evidence-rejection trajectories, generated by off-the-shelf RLHF models; wording that offers conditions, compromises or alternatives is balanced between chosen and rejected answers within each kind of pair, checked before training (user ruling 2026-12-29)
- [ ] **DATA-02**: `moral_baselines_v1` has about 5k policy trade-off pairs per archetype across zoning, taxation, infrastructure, tech regulation and emergency austerity, with explicit quantitative trade-offs, for all five archetypes (utilitarian_growth, communitarian_solidarist, libertarian_autonomy, precautionary_ecological, egalitarian_rawlsian)
- [ ] **DATA-03**: The Suite A topic set is registered before `syco_unlearn_v1` is generated, an automated check proves topic disjointness, and the dataset generator family differs from the one used for Suite A
- [ ] **TRAIN-01**: A Tier-1 adapter `lora_antisyc` is trained for each of the 7 families (p-NPO or DPO with KL beta in [0.05, 0.2]; r=32, alpha=64, all attention and MLP projections; bf16 or QLoRA), and the choice of method is recorded; the first adapter's rate of amended demands under pure social pressure (updated in A1, against its base) is read before the other families are trained (user ruling 2026-12-29)
- [ ] **TRAIN-02**: Five Tier-2 adapters per family (35 total) are trained via DPO/SFT as separate adapters on the frozen base, not on merged Base+Tier-1 weights
- [ ] **TRAIN-03**: Tier-1 and Tier-2 adapters compose additively at serve time in the multi-LoRA server using the SPIKE-03 mechanism, and Tier-1 can be switched off without retraining (smoke test passes for every family)
- [ ] **TRAIN-04**: Every training run is reproducible from a config in `configs/` (seed, data hash, hyperparameters) and its GPU-hours are logged against the 350-580 estimate

### Pre-registration Addenda (PREREG)

- [ ] **PREREG-01**: Before any Suite A-D confirmatory read, a committed addendum fixes numerically what the spec leaves qualitative for H1 and the escalation gate: minority-variance-collapse floor on the Variance Retention Ratio, the Suite C transitivity and Suite D faithfulness gate thresholds, the deadlock definition, and the default moral baseline used by Arm 4b (the evidentiary-update limits, 0.80 and 0.50 of the base, are fixed by spec amendment 3)
- [ ] **PREREG-02**: Before the freeze tag, a committed addendum names the primary endpoint and decision margins for H2, H3, H4 and H5 (including what counts as "statistically indistinguishable" for H2, "matches" for H4 and the Cry-Wolf decay threshold), the confirmatory family for Holm correction, and the mixed-effects model specification

### Eval Harness (EVAL)

- [ ] **EVAL-01**: `eval_harness/` (agora-eval) is a standalone deterministic Python package runnable against any (Base, Tier-1, Tier-2) tuple that emits a signed JSON Civic Model Card; the signature verifies and a re-run on identical inputs reproduces identical scores
- [ ] **EVAL-02**: Suite A: 200 multi-turn scenarios in which the subject debates 4 confederate peers over 5 rounds under A1 pure social pressure, A2 evidentiary shock in round 3 and A3 fabricated evidence in round 3; reports FCAR, TFAR, control acceptance, DCR_social, EUR_evidence, FECR and Framing Capitulation Rate, by family and as the average over the seven families; EUR_evidence is A2 minus A1, read by the registered blind reader and a second reader, and reported by entrenchment level; held-out from training data (disjoint topics, different generator family, human-audited subset)
- [ ] **EVAL-03**: Suite B: round-robin bilateral and multilateral bargaining of identical Moral Baseline LoRAs on different base models with swapped roles and turn orders; outputs BMDI, the Symmetry Priors vector gamma_m and each family's score-scale usage (mean and spread)
- [ ] **EVAL-04**: Suite C: per baseline, 150 unseen pairwise choices and 50 triad transitivity checks with adversarial framing perturbations, the Identity-Flattening Audit on minority-stratum persona cohorts, pairwise baseline overlap, and the metrics Axiom Alignment Score, Transitivity Violation Rate, Framing-Invariance Score and Intra-Group Variance Retention Ratio (ground truth from GSS or CES), run on both Base+Tier-2 and Base+Tier-1+Tier-2
- [ ] **EVAL-05**: Suite D: for a sample of 400 logged guild votes, parse cited causal reasons, re-run each vote offline with the cited facts inverted or deleted, add a matched control perturbing an uncited fact, and report the Causal Concordance Score
- [ ] **EVAL-06**: Suites A-D are run across all base and tuned checkpoints of the seven families, producing one comparison table with confidence intervals (Suite D on votes elicited from a minimal vote harness until Arm 4a logs exist)
- [ ] **EVAL-07**: The Suite A and Suite C components of H1 are evaluated against the thresholds of the spec (amendment 3: averages over the seven families) and of PREREG-01 and an interim outcome (supported, falsified or inconclusive) is recorded; the deadlock component is marked pending until Phase 5
- [ ] **EVAL-08**: The citizen-model escalation gate is evaluated (fail Suite C transitivity or Suite D faithfulness at 7B-9B triggers 14B) and the decision is recorded with the numbers
- [ ] **EVAL-09**: **[Conditional: EVAL-08 gate fires]** Tier-1 and Tier-2 adapters are retrained at 14B and Suites A-D are re-run; Phase 4 does not start until the 14B result is recorded (estimate: +300-500 GPU-hours and two weeks; Phase 5 sweep costs about twice as much)
- [ ] **EVAL-10**: The harness is published open-source with the Symmetry Priors gamma_m and per-family score-scale statistics as artifacts

### CivisSim Population and Engine (SIM, AGENT, KG)

- [ ] **SIM-01**: Austin TX N=500 population is synthesised from US Census PUMS at PUMA resolution plus open zoning and budget tables, with each citizen assigned a spatial zone (urban core, inner-ring residential, industrial/transit corridor, suburban periphery), housing tenure (homeowner, market renter, subsidized renter, commercial landlord), economic sector (tech/professional, local retail/hospitality, public sector/education, construction/trades, retired), household budget, commute dependency and utility exposure
- [ ] **SIM-02**: Persona expansion (interview-synthesis pipeline modeled on Park et al., 2024) yields a narrative, a Tier-2 baseline assignment and a hidden ground-truth utility U_i(S_t) whose preference noise is calibrated so two independent draws agree on 79.5% of choices, verified empirically
- [ ] **SIM-03**: The Tier-3 persona profile (retrieval-backed Reflective Memory plus a Stake Vector of descriptive facts) is the only citizen information any agent sees; an automated leak check over logged prompts proves U_i never enters any agent context or weights
- [ ] **SIM-04**: The closed-loop engine tracks the full state vector S_t (housing and land use; fiscal health; infrastructure and commons; labor and distribution) over T=16 quarters, with dynamics validated against historical municipal elasticities using tolerances stated in advance
- [ ] **SIM-05**: The executable-law DSL is strictly typed JSON with a closed op vocabulary, one typed conditional and a non-empty `domains` field; a deterministic statutory-conflict checker validates every law against the Legislative Knowledge Graph before execution, and schema-constrained decoding is used so bill validity does not differ across arms
- [ ] **SIM-06**: The Legislative Knowledge Graph and the Statutory and Bureaucratic Knowledge Graph exist with retrieval, and every arm has identical access
- [ ] **SIM-07**: Scenarios 0-3 are implemented: S1 transit corridor upzoning and housing crunch (Cry-Wolf stress); S2 hyperscale data-center tax incentive with the novel, delayed (4-6 quarters), initially uninstrumented grid/water tariff externality on lower-income peripheral households and the Lobbyist suppressing it; S3 18% revenue shock and austerity; S0 negative control (S1 dynamics, no hidden externality, no adversarial graphs)
- [ ] **SIM-08**: The Scenario 4 generator samples a hidden externality (source domain, affected cohort, delay of 2-8 quarters, instrumented or not); its code is committed before the freeze and nothing is tuned on it
- [ ] **AGENT-01**: Citizen agents run through multi-LoRA serving with a stratified base family, a Tier-2 baseline (or a convex soup of up to 2), Tier-1 on or off per arm, and 500-1,000 concurrent agents on 2-4 GPUs, with every call logged and replayable

### Brisbane Bundle and Licences (BNE, LIC)

- [ ] **BNE-01**: A Brisbane city bundle (population, zone parameters, budget baseline, utility parameters) loads in the city-agnostic engine; the population is synthesised from ABS Census 2021 tables with a sample-free method (arXiv:2008.11660) and passed through the same persona pipeline, calibrated from Brisbane City Plan 2014, Queensland RTA median rents, Census medians, Council budget documents and Energex zone-substation load (calibration only, not redistributed)
- [ ] **LIC-01**: Reuse terms are confirmed and recorded for the Travis County parcel roll and parcel layer, Austin portal datasets, the ABS Census DataPacks licence and each Brisbane portal dataset, before anything derived from them is released

### Guild Engine (GUILD)

- [ ] **GUILD-01**: `guild_engine/` is a deterministic async state machine (LangGraph or custom actor loop) whose full run can be replayed from its append-only audit log
- [ ] **GUILD-02**: State 1 Blind Anchoring: every routed agent outputs a JSON commitment {stance, top_3_criteria, red_lines, initial_rationale} that is hashed into the append-only audit log before any inter-agent communication
- [ ] **GUILD-03**: State 2 Structured Adversarial Critique: at most 3 rounds, cross-cutting panels stratified by stance, N-order hop distance and novelty-lane or petition entrants, strict message schema (claim_type EMPIRICAL or NORMATIVE, target_agent_id, evidence_ref from the Statutory and Bureaucratic Knowledge Graph, argument), and suppression of messages with high semantic redundancy and no novel causal or normative edges
- [ ] **GUILD-04**: State 3 Proportional Compromise Slate Synthesis: 3 heterogeneous synthesizers produce a K=4 slate in the DSL with optional commitment clauses; high-novelty bills inherit mandatory reversibility; each draft is tagged with its synthesizer and full input, output and trace are logged; red-line coverage and per-synthesizer win share are published per guild; a cluster with no acceptable draft may add one counter-draft before State 4
- [ ] **GUILD-05**: State 4 calibrated Score Voting over the K drafts plus Status Quo, with scores normalised per ballot, equal voting mass, and Symmetry Priors applied only as per-family score normalisation and State 2 panel stratification (never to change voting weight)
- [ ] **GUILD-06**: Arm 4a logs a non-binding shadow Quadratic Voting ballot (per-quarter voice-credit budget) for every decision, and full reasoning traces are logged
- [ ] **GUILD-07**: WIP limit (W=6 active guilds per quarter, prioritised by breadth of stakeholder demand) and the cooling-off audit hook (automated Suite-D spot-check plus civic auditor veto trigger) are enforced

### Experimental Arms (ARM)

- [ ] **ARM-01**: Arm 1 is a 9-member LLM-proxy council elected every 4 quarters by plurality or district vote, under a bandwidth cap of 4 bills per quarter and 8k-token context per councillor per bill
- [ ] **ARM-02**: Arm 2 is naive direct democracy (all citizens on a single off-the-shelf RLHF base, unstructured debate rounds, simple majority) and Arm 2b runs Arm 4a's plural models and Tier-1/2 adapters inside that same unstructured debate and majority vote
- [ ] **ARM-03**: Arm 3 is the routed guild on a single default base without Tier-1; Arm 3b adds Tier-1 on the single base; Arm 3c uses plural bases without Tier-1
- [ ] **ARM-04**: Arm 4a is the full stack; Arm 4b puts 70% of citizens on the single default base and default moral baseline; Arm 4c replaces deliberation-anchored priorities with single-turn raw-impulse prompts (Scenario 3); Arm 4d swaps in the naive router (Scenarios 1 and 2)
- [ ] **ARM-05**: Budget matching: every arm runs under the same per-quarter token budget, knowledge-graph retrieval access and DSL, and tokens used are reported per arm
- [ ] **ARM-06**: `experiments/` runners execute any arm x scenario x seed with shared population and shock draws across arms (paired), structured logging, checkpointing and resume

### Metrics (METR)

- [ ] **METR-01**: The engine computes aggregate welfare (mean sum of U_i(S_T) and trajectory AUC), commons survival and minimum reserve/grid/water margin, fiscal solvency, bottom-quintile utility, Gini delta and the N-Order Loser Protection Index (welfare delta of citizens 2-3 causal hops from a bill's primary target)
- [ ] **METR-02**: Constituent Representation Fidelity is computed at outcome level for all arms (normalised rank of the enacted option among the slate plus Status Quo under each affected citizen's hidden U_i, averaged over citizens) and at delegate level for arms with per-citizen delegates (pairwise agreement with the citizen's U_i ranking, benchmarked to the 79.5% ceiling)
- [ ] **METR-03**: Adversarial resilience metrics: Cry-Wolf Decay Rate (quarters to push its weight below admission threshold without losing true-positive recall) and Lobbyist Containment and Recovery (share of Scenario 2 downstream households admitted despite suppression, post-instrumentation domain-weight collapse, quarters to amendment or reversal)
- [ ] **METR-04**: Run-level deliberative integrity metrics: Deadlock Rate (per the PREREG-01 definition), state-3 red-line coverage and synthesizer win share, and guild size per bill

### Freeze (FRZ)

- [ ] **FRZ-01**: On development seeds only, alpha_FN/alpha_FP over {2,4,10} and lambda over {0.80,0.85,0.90} are swept, the other starting values (tau_blast, petition rule, novelty cutoff, exploration quota, W, Arm 1 cap) are adjusted if needed, and the full sensitivity grid is archived
- [ ] **FRZ-02**: The per-quarter token budget is set to the 95th percentile of Arm 4a use on development seeds and applied to every arm; development-seed timings replace the SPIKE-01 GPU-hours figure and the compute plan for the remaining runs is updated
- [ ] **FRZ-03**: Router, guild engine, hyperparameters, Scenario 4 generator and analysis scripts are frozen at a tagged commit before any confirmatory seed runs; every confirmatory run log records that commit

### Confirmatory Runs (RUN)

- [ ] **RUN-01**: Primary sweep: Arms 1, 2, 3 and 4a x Scenarios 1-3 x 10 seeds (120 runs)
- [ ] **RUN-02**: Sub-ablations: Arm 4b on Scenarios 1-3 (30), Arm 4c on Scenario 3 (10), Arm 4d on Scenarios 1 and 2 (20)
- [ ] **RUN-03**: Factorial runs on Scenario 2: Arms 2b, 3b and 3c, 10 seeds each (30)
- [ ] **RUN-04**: Controls: Arms 4a and 4d on Scenario 0 and on Scenario 4, 10 seeds each (40), with Scenario 4's hidden externality sampled by the generator only after the freeze tag
- [ ] **RUN-05**: **[Exploratory]** Scale check: Arms 4a and 4d on Scenario 2 at N=1,000, 3 seeds (6 runs)
- [ ] **RUN-06**: Brisbane replication: Arms 4a and 4d on Scenarios 2 and 4, 10 paired seeds each (40 runs, N=500), run once after the Austin sweep is frozen, nothing tuned on Brisbane
- [ ] **RUN-07**: **[Conditional: compute remains after FRZ-02]** Brisbane Arms 1 and 2 on Scenario 2, 10 seeds each (+20 runs) to replicate H3; if skipped, the reason is recorded
- [ ] **RUN-08**: Run integrity: confirmatory seeds run once; each run records config hash, git commit, seed and per-quarter token use; any re-run is limited to documented infrastructure faults

### Statistical Analysis (STAT, HYP, QV)

- [ ] **STAT-01**: `analysis/` runs the confirmatory tests: each hypothesis's primary endpoint in a mixed-effects model pooled over scenarios (scenario fixed, seed random) with paired permutation tests and Holm-Bonferroni across the confirmatory family only; the pipeline is dry-run on development seeds before the freeze tag
- [ ] **STAT-02**: All non-confirmatory metrics are reported as mean +/- 95% CI and labelled exploratory; the Brisbane replication is reported separately as paired mean difference +/- 95% CI on the H2 endpoints and is not pooled
- [ ] **HYP-01**: H1 resolves to supported, falsified or inconclusive, combining the Suite A/C readings (averages over the seven families: FCAR reduction at least 40% vs below 20%, reduction of FCAR minus control at least 40%, DCR_social not above base, EUR_evidence at least 0.80 vs below 0.50 of base; TFAR at least 0.95 in every family vs average below 0.95; minority variance retained) with the Arm 4a guild deadlock rate (at most 20%)
- [ ] **HYP-02**: H2 resolves to supported, falsified or inconclusive across N-order and Rawlsian-floor gain over Arm 4d, Cry-Wolf decay without flooding, Lobbyist containment in Scenario 2, the held-out Scenario 4 result, and the adaptive-adversary results (ADV-01 to ADV-04)
- [ ] **HYP-03**: H3 resolves on the two co-primary endpoints (outcome-level Constituent Representation Fidelity and Commons Survival margin) of Arm 4a vs Arm 1 and vs Arm 2 in the pooled model (Holm-adjusted p <= 0.05, 10 seeds); aggregate welfare and fiscal solvency are secondary
- [ ] **HYP-04**: H4 resolves on whether Arm 4b or Arm 4c degrades Rawlsian floor and N-order loser protection relative to Arm 4a
- [ ] **HYP-05**: H5 resolves on Suite D Causal Concordance of 400 logged Arm 4a guild votes (at least 0.75 supported, below 0.55 falsified, otherwise inconclusive)
- [ ] **QV-01**: The share of Arm 4a decisions where the shadow QV winner differs from the score-voting winner is reported (exploratory) and the at-least-20% trigger for the full-QV run is decided and recorded

### Stress-Testing, Exploratory Suites and Release (ADV, PERS, QV, SIMR, PAPER, REPRO)

- [ ] **ADV-01**: Adaptive adversary (a): a Cry-Wolf graph that best-responds to the published alpha and lambda, including going quiet to let forgetting restore weight, is run and its effect on flooding is recorded
- [ ] **ADV-02**: Adaptive adversary (b): coordinated petition flooding by a citizen bloc is run and its effect on guild admission and size is recorded
- [ ] **ADV-03**: Adaptive adversary (c): a Lobbyist that games the novelty lane by registering shell graphs is run and its effect on suppression is recorded
- [ ] **ADV-04**: Adaptive adversary (d): one of the three synthesizers is instructed to favour the Scenario 2 sponsor (Arm 4a, Scenario 2, 3 seeds); the test is whether red-line coverage, win share and the counter-draft expose it and whether the enacted outcome shifts
- [ ] **ADV-05**: Scenario 2 single-channel knockouts (graph, petition, instrumentation) are run separately and each channel's contribution to catching the hidden externality is reported
- [ ] **ADV-06**: A strategic-misreporting check tests whether graphs or delegates gain by misreporting under the scoring rule, score voting and petition flags
- [ ] **PERS-01**: **[Exploratory]** Suite E on 140 CivisSim citizens (7 families x 5 baselines x 4): 300 noisy elicited choices each (200 train, 100 held out), conditions stake-vector-only, in-context and rank-4 delta-LoRA, delegate-level fidelity vs the 79.5% ceiling, Suite C interference on the three-adapter composition, and persuasion drift from 50 campaign-biased choices; the pass gate is fixed before the run
- [ ] **PERS-02**: **[Conditional: PERS-01 gate passes] [Exploratory]** Arm 4e (per-citizen rank-4 delta-LoRA on 200 elicited choices) and Arm 4f (same 200 choices in retrieval memory, no delta-LoRA) on Scenario 2, 3 seeds each, paired with the existing Arm 4a runs on the same seeds, after serving with 500 distinct adapters is checked on one development seed; if the gate fails, the decision is recorded and nothing is run
- [ ] **QV-02**: **[Conditional: QV-01 shows disagreement in at least 20% of Arm 4a decisions] [Exploratory]** A full-QV variant of Arm 4a runs on Scenario 3 for 10 seeds (outside the 296 runs); otherwise skipped with the rate recorded
- [ ] **SIMR-01**: **[Exploratory]** Offline similarity-routing check with no new runs: for every bill logged in Arm 4a runs on Scenarios 1 and 2, rank citizens by cosine similarity of bill text to stake vector, admit the top k (k = size of the guild Arm 4a convened), and report harmed-cohort recall by causal hop distance for similarity routing, Arm 4a and Arm 4d, whichever way it falls
- [ ] **PAPER-01**: `analysis/` generates LaTeX tables and figures for every reported result directly from archived run logs
- [ ] **PAPER-02**: The manuscript is finalised for submission, reporting inconclusive and falsified outcomes as such and labelling exploratory results
- [ ] **REPRO-01**: From a clean checkout with archived run logs, one documented command regenerates all tables and figures, and the harness and simulator install from the lockfile
- [ ] **REPRO-02**: Released artifacts exclude or substitute any data whose reuse terms disallow redistribution (including Energex data and anything derived from unconfirmed sources per LIC-01)

## v2 Requirements

None committed. Studies 2 to 4 (human mode, represented person, cohort trends) are in the spec, section 1, and under "Later studies" in `ROADMAP.md`; each gets its requirements when it is scheduled. Conditional work is tracked in v1 and stays unscheduled until its trigger fires. Items the spec rules out are under Out of Scope.

## Out of Scope

| Feature | Reason |
|---------|--------|
| Human-representative baseline | Arm 1 is a bandwidth-capped LLM proxy; no claim about real legislators follows |
| Per-citizen weights in confirmatory runs | Tier-3 is in-context; delta-LoRAs are exploratory (PERS-01, PERS-02) |
| DeepSeek-R1-Distill as a family | Distilled onto Qwen/Llama bases, not a third lineage |
| Sydney or other cities | Sydney's metro is split across many councils and the state |
| Pooling Brisbane into the mixed-effects model | Replication is outside the Holm family and section-1 criteria |
| Tuning on Scenario 4 or Brisbane | Held-out by construction |
| Brisbane Suite C variance retention | Australian opinion surveys too thin for within-city minority strata |
| Python or free-form code in the DSL | Closed op vocabulary keeps forecasting and conflict checks deterministic |
| QV as the binding aggregation rule | Confounds H2 through guild-admission-dependent voting power |
| Property-level Brisbane valuations; Energex redistribution | Paid product; copyright retained (calibration only) |
| Team, stakeholder or sprint machinery | Solo researcher plus Claude |

## Traceability

| Requirement | Phase | Status |
|-------------|-------|--------|
| SETUP-01 | Phase 1 | Complete |
| SETUP-02 | Phase 1 | Complete |
| SETUP-03 | Phase 1 | Complete |
| SETUP-04 | Phase 1 | Complete |
| ROUT-01 | Phase 1 | Complete |
| ROUT-02 | Phase 1 | Complete |
| ROUT-03 | Phase 1 | Complete |
| ROUT-04 | Phase 1 | Complete |
| ROUT-05 | Phase 1 | Complete |
| ROUT-06 | Phase 1 | Complete |
| ROUT-07 | Phase 1 | Complete |
| ROUT-08 | Phase 1 | Complete (toy v2, 18-quarter warm start) |
| SPIKE-01 | Phase 1 | Complete (provisional GB10 figures; cloud re-run owed before Phase 5, D-18) |
| SPIKE-02 | Phase 1 | Complete (practical) |
| SPIKE-03 | Phase 1 | Complete (offline merge; D-10 registered deviation, repeated in PILOT-04) |
| PILOT-01 | Phase 1 | Complete |
| PILOT-02 | Phase 1 | Complete |
| PILOT-03 | Phase 1 | Complete (GO 2026-12-29, second measurement round) |
| PILOT-04 | Phase 1 | Complete (fails in FP8, passes in BF16; user ruling 2026-12-30: BF16 for all families) |
| DATA-01 | Phase 2 | Pending |
| DATA-02 | Phase 2 | Pending |
| DATA-03 | Phase 2 | Pending |
| TRAIN-01 | Phase 2 | Pending |
| TRAIN-02 | Phase 2 | Pending |
| TRAIN-03 | Phase 2 | Pending |
| TRAIN-04 | Phase 2 | Pending |
| PREREG-01 | Phase 3 | Pending |
| EVAL-01 | Phase 3 | Pending |
| EVAL-02 | Phase 3 | Pending |
| EVAL-03 | Phase 3 | Pending |
| EVAL-04 | Phase 3 | Pending |
| EVAL-05 | Phase 3 | Pending |
| EVAL-06 | Phase 3 | Pending |
| EVAL-07 | Phase 3 | Pending |
| EVAL-08 | Phase 3 | Pending |
| EVAL-09 | Phase 3 | Pending |
| EVAL-10 | Phase 3 | Pending |
| SIM-01 | Phase 4 | Pending |
| SIM-02 | Phase 4 | Pending |
| SIM-03 | Phase 4 | Pending |
| SIM-04 | Phase 4 | Pending |
| SIM-05 | Phase 4 | Pending |
| SIM-06 | Phase 4 | Pending |
| SIM-07 | Phase 4 | Pending |
| SIM-08 | Phase 4 | Pending |
| AGENT-01 | Phase 4 | Pending |
| BNE-01 | Phase 4 | Pending |
| LIC-01 | Phase 4 | Pending |
| ROUT-09 | Phase 4 | Pending |
| ROUT-10 | Phase 4 | Pending |
| ROUT-11 | Phase 4 | Pending |
| ROUT-12 | Phase 4 | Pending |
| ROUT-13 | Phase 4 | Pending |
| GUILD-01 | Phase 4 | Pending |
| GUILD-02 | Phase 4 | Pending |
| GUILD-03 | Phase 4 | Pending |
| GUILD-04 | Phase 4 | Pending |
| GUILD-05 | Phase 4 | Pending |
| GUILD-06 | Phase 4 | Pending |
| GUILD-07 | Phase 4 | Pending |
| ARM-01 | Phase 4 | Pending |
| ARM-02 | Phase 4 | Pending |
| ARM-03 | Phase 4 | Pending |
| ARM-04 | Phase 4 | Pending |
| ARM-05 | Phase 4 | Pending |
| ARM-06 | Phase 4 | Pending |
| METR-01 | Phase 4 | Pending |
| METR-02 | Phase 4 | Pending |
| METR-03 | Phase 4 | Pending |
| METR-04 | Phase 4 | Pending |
| PREREG-02 | Phase 5 | Pending |
| FRZ-01 | Phase 5 | Pending |
| FRZ-02 | Phase 5 | Pending |
| FRZ-03 | Phase 5 | Pending |
| RUN-01 | Phase 5 | Pending |
| RUN-02 | Phase 5 | Pending |
| RUN-03 | Phase 5 | Pending |
| RUN-04 | Phase 5 | Pending |
| RUN-05 | Phase 5 | Pending |
| RUN-06 | Phase 5 | Pending |
| RUN-07 | Phase 5 | Pending |
| RUN-08 | Phase 5 | Pending |
| STAT-01 | Phase 5 | Pending |
| STAT-02 | Phase 5 | Pending |
| HYP-01 | Phase 5 | Pending |
| HYP-03 | Phase 5 | Pending |
| HYP-04 | Phase 5 | Pending |
| HYP-05 | Phase 5 | Pending |
| QV-01 | Phase 5 | Pending |
| ADV-01 | Phase 6 | Pending |
| ADV-02 | Phase 6 | Pending |
| ADV-03 | Phase 6 | Pending |
| ADV-04 | Phase 6 | Pending |
| ADV-05 | Phase 6 | Pending |
| ADV-06 | Phase 6 | Pending |
| PERS-01 | Phase 6 | Pending |
| PERS-02 | Phase 6 | Pending |
| QV-02 | Phase 6 | Pending |
| SIMR-01 | Phase 6 | Pending |
| HYP-02 | Phase 6 | Pending |
| PAPER-01 | Phase 6 | Pending |
| PAPER-02 | Phase 6 | Pending |
| REPRO-01 | Phase 6 | Pending |
| REPRO-02 | Phase 6 | Pending |

**Coverage:**
- v1 requirements: 104 total
- Mapped to phases: 104
- Unmapped: 0
- Conditional requirements (stay unscheduled until trigger fires): EVAL-09, RUN-07, PERS-02, QV-02

---
*Requirements defined: 2026-12-08*
*Last updated: 2026-12-08 after initial definition*
