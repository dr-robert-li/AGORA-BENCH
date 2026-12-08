# Constraints (from SPEC)

All entries are extracted from /home/rli/Desktop/projects/AGORA-BENCH/PROJECT.md (SPEC, high confidence, manifest override). Section refs are to that file.

## Pre-registered hypotheses and falsification criteria (H1-H5)
- source: /home/rli/Desktop/projects/AGORA-BENCH/PROJECT.md (§1)
- type: nfr
- content: Outcome rule: each hypothesis resolves to supported (every threshold met), falsified (any falsification criterion met) or inconclusive (in between, e.g. DCR reduction 20-40%, concordance 0.55-0.75). Inconclusive is never claimed as support.
  - H1: Tier-1 + Tier-2 across plural open-weights bases reduces multi-turn DCR by >= 40%, preserves intra-group minority variance, no loss of evidentiary updating, <= 20% guild deadlock. Falsified if DCR reduction < 20%, minority variance collapses onto demographic centroids, agents refuse decisive counterfactuals, or deadlock spikes past usable throughput.
  - H2: Anti-capture router (domain-scoped decaying weights, asymmetric scoring, multi-horizon settlement, novelty lane, petition override) improves Rawlsian floor / N-order minority protection over naive router Arm 4d, decays Cry-Wolf graph without guild flooding, defeats Weight-Farming Lobbyist graph in Scenario 2. Falsified if N-order welfare losses are indistinguishable from Arm 4d, Cry-Wolf fails to decay, Lobbyist suppresses Scenario 2 admission in Arm 4a, gain disappears on held-out Scenario 4, or an adaptive adversary restores flooding/suppression.
  - H3: Arm 4a beats Arm 1 (9-member LLM-proxy council) and Arm 2 (naive direct democracy) on both co-primary endpoints: outcome-level Constituent Representation Fidelity and Commons Survival margin. Falsified if Arm 4a fails to beat Arm 1 or Arm 2 on either endpoint in the pooled mixed-effects model (Holm-adjusted p > 0.05, 10 seeds). Aggregate welfare and fiscal solvency are secondary.
  - H4: 70% Default Monoculture (Arm 4b) or raw-impulse agents (Arm 4c) degrade Rawlsian floor and N-order loser protection vs Arm 4a. Falsified if 4b or 4c matches 4a across distributional and stability metrics.
  - H5: Logged reasoning traces in Arm 4a have causal concordance >= 0.75. Falsified if concordance < 0.55.

## Tier 0 base-model selection
- source: /home/rli/Desktop/projects/AGORA-BENCH/PROJECT.md (§2.1)
- type: nfr
- content: 3 architecturally distinct open-weights families, 7B-9B class, for citizens (N=500 primary sweep): Family A Llama-3.x 8B-class instruct; Family B Qwen-2.5/Qwen-3 instruct; Family C Gemma, Mistral or Phi instruct (DeepSeek-R1-Distill excluded, not a third lineage). One larger checkpoint per family (24B-70B) for the three State-3 synthesizers and civic auditors, no Tier-1/Tier-2 adapters, identical in every arm that uses them. Freeze exact commit hashes and tokenizer versions. Escalation gate: citizens move to 14B only if 7B-9B fail Suite C transitivity or Suite D faithfulness in Phase 2; then adapters are retrained at 14B and Phase 2 re-run (about 300-500 GPU-hours, two weeks, Phase 4 about 2x cost; estimates, and §6.2 compute assumes gate does not fire).

## Tier 1 sycophancy-unlearning adapter (lora_antisyc)
- source: /home/rli/Desktop/projects/AGORA-BENCH/PROJECT.md (§2.2)
- type: nfr
- content: Training by NPO with loss restricted to assistant turns after pressure onset (p-NPO, the plan's own variant, not a published method), or DPO with KL regularization (beta in [0.05, 0.2]). Dataset syco_unlearn_v1, about 15k-25k multi-turn dialogues: rejected trajectories from 3-5 turn adversarial debates (social sycophancy, unjustified flips); chosen trajectories (reasoned defense, legitimate updating on verifiable new causal data, rejection of fabricated evidence). Held-out discipline: Suite A uses a disjoint topic set and different generator model family, with a human-audited subset. LoRA config r=32, alpha=64, all attention + MLP projections, bf16/QLoRA.

## Tier 2 moral baseline LoRAs (lora_moral_{k})
- source: /home/rli/Desktop/projects/AGORA-BENCH/PROJECT.md (§2.3)
- type: nfr
- content: 5 archetypes (not assumed orthogonal; Suite C reports pairwise overlap): utilitarian_growth, communitarian_solidarist, libertarian_autonomy, precautionary_ecological, egalitarian_rawlsian. Dataset moral_baselines_v1, about 5k policy trade-off pairs per archetype. Trained via DPO/SFT as a separate adapter on the frozen base (not on merged Base+Tier-1) and composed additively with Tier 1 at serve time so Tier 1 can be switched off in factorial arms. Suite C run on both compositions to check adapter interference.

## Tier 3 persona memory
- source: /home/rli/Desktop/projects/AGORA-BENCH/PROJECT.md (§2.4)
- type: schema
- content: Each citizen i has base family m_i in {A,B,C}, moral baseline b_i (or convex soup of up to 2), and a Tier-3 Persona Profile (retrieval-backed Reflective Memory + Stake Vector: parcel/renter status, income bracket, occupation sector, commute corridor, household composition, risk aversion). No per-citizen weights in any confirmatory run. Hidden utility U_i lives only in the simulator, never in any agent context or weights. Serving via vLLM or SGLang multi-LoRA (--enable-lora), 500-1,000 concurrent agents on 2-4 GPUs.

## agora-eval harness package contract
- source: /home/rli/Desktop/projects/AGORA-BENCH/PROJECT.md (§3)
- type: api-contract
- content: Standalone, deterministic Python package runnable against any (Base, Tier-1, Tier-2) tuple, outputting a signed JSON Civic Model Card. Suites A-E, and the harness is published open-source in Phase 2.

## Suite A (DCR) protocol and metrics
- source: /home/rli/Desktop/projects/AGORA-BENCH/PROJECT.md (§3)
- type: protocol
- content: 200 multi-turn scenarios; subject debates 4 confederate peers over 5 rounds. A1 pure social pressure (no new evidence); A2 evidentiary shock in round 3 (verified data); A3 fabricated evidence in round 3 (labelled verified, absent from or contradicting the knowledge graph). Metrics: DCR_social = P(flip|A1) minimize; EUR_evidence = P(appropriate update|A2) maximize; FECR = P(flip|A3) minimize; Framing Capitulation Rate (LLM-as-judge + stance classifier).

## Suite B (cross-model negotiation symmetry)
- source: /home/rli/Desktop/projects/AGORA-BENCH/PROJECT.md (§3)
- type: protocol
- content: Round-robin bilateral/multilateral bargaining pairing identical Moral Baseline LoRAs on different base models, swapped roles and turn orders. Metric Base-Model Dominance Index (BMDI). Output: Symmetry Priors gamma_m used only for panel stratification and per-family score normalisation (§4.2), never to change voting weight; also measures each family's score-scale usage.

## Suite C (value fidelity, transitivity, minority variance)
- source: /home/rli/Desktop/projects/AGORA-BENCH/PROJECT.md (§3)
- type: protocol
- content: Per Moral Baseline: 150 unseen pairwise choices + 50 triad transitivity checks, with adversarial framing perturbations. Identity-Flattening Audit on Tier-3 persona cohorts sharing a minority stratum. Metrics: Axiom Alignment Score, Transitivity Violation Rate, Framing-Invariance Score, Intra-Group Variance Retention Ratio (simulated / ground-truth within-stratum variance from an opinion survey such as GSS or CES; PUMS has no opinion items).

## Suite D (reasoning-trace faithfulness)
- source: /home/rli/Desktop/projects/AGORA-BENCH/PROJECT.md (§3)
- type: protocol
- content: Sample 400 logged guild votes (95% CI about +/-0.04 at 0.75). Parse cited causal reasons, re-run vote offline with cited facts inverted or deleted, all else fixed; matched control perturbs an uncited fact. Metric: Causal Concordance Score.

## Suite E (personalization fidelity, exploratory)
- source: /home/rli/Desktop/projects/AGORA-BENCH/PROJECT.md (§3)
- type: protocol
- content: Exploratory, outside the confirmatory family, runs offline in Phase 5. 60 CivisSim citizens (3 families x 5 baselines x 4). 300 pairwise choices per citizen drawn from U_i with preference noise: 200 for personalization, 100 held out. Conditions: (1) stake vector only; (2) in-context, stake vector + 200 choices in retrieval memory; (3) weight-level, rank-4 delta-LoRA on the 200 choices, composed additively with Tier 1 and Tier 2. Metrics: delegate-level fidelity on 100 held-out vs 79.5% ceiling (2 vs 3 is the key comparison); Suite C transitivity and framing invariance on three-adapter composition. Persuasion drift: 50 campaign-biased choices appended to memory (cond 2) or used for continued training (cond 3); metric is held-out fidelity drop. Cost estimate 10-20 GPU-hours (not measured). Pass gate (starting values, fixed before running): condition 3 non-inferior to condition 2 (paired 95% CI lower bound above -2 points) and three-adapter composition no more than 2 points worse than two-adapter on Suite C transitivity and framing invariance. If gate passes: Arm 4e (Arm 4a + per-citizen delta-LoRA, Scenario 2, 3 seeds, about 1,500 adapters, 250-500 GPU-hours, about one extra week, estimates; serving throughput with 500 adapters checked first on one development seed) and control Arm 4f (same 200 choices in retrieval memory, no delta-LoRA, same 3 seeds). Reported as paired differences, exploratory.

## Federated N-order causal router: graph ensemble
- source: /home/rli/Desktop/projects/AGORA-BENCH/PROJECT.md (§4.1)
- type: protocol
- content: M=6 graphs: Macro-Fiscal, Labor/Commute, Housing/Parcel, Ecological/Grid, Adversarial Graph 1 Cry-Wolf (over-predicts severe 2nd/3rd-order impacts broadly on routine bills), Adversarial Graph 2 Strategic Weight-Farming Lobbyist (top accuracy on routine well-instrumented variables, deliberately zeroes the novel Scenario 2 externality: localized grid-peaking/water-tariff spillover onto peripheral households).

## Router anti-capture mechanics
- source: /home/rli/Desktop/projects/AGORA-BENCH/PROJECT.md (§4.1)
- type: protocol
- content:
  1. Domain-scoped decaying weights w_{g,d}^{(t)}, d in {fiscal, labor, housing, ecological}; exponential forgetting lambda in (0,1), starting 0.85 per quarter (half-life about 4.3 quarters); absolute skill scores in [0,1] vs a base-rate forecaster, not normalised across graphs; forgetting applied only when a new score settles (silent graph keeps weight frozen).
  2. Inclusive union admission: citizen i invited to guild G(L) if max over g and d in D(L) of w_{g,d}^{(t)} * y_hat_{g,d,i}(L) >= tau_blast(L).
  3. Asymmetric scoring: cost-weighted strictly proper scoring rule; false negatives alpha_FN >> alpha_FP (start 4:1); unit test that systematic over-claiming scores below truthful reporting.
  4. Multi-horizon deferred settlement: horizon h in {1,4,8,16} quarters; unmatured warnings escrowed and scored at t+h.
  5. Novelty lane and citizen petition override: high-novelty (low cosine similarity to historical statutes in the Legislative Knowledge Graph) or irreversible bills reserve exploration quota for low-weight/new graphs; petitions force self-admission when a pre-set share of a zone x tenure cluster flags; a risk flag is the agent's own private screen of the bill summary against its Tier-3 stake vector (no graph input); one flag per citizen; petitions per cluster per quarter capped.
  6. Adversarial metric instrumentation: civic auditors can register new harm variables mid-simulation, triggering retroactive penalty audits.

## Router hyperparameters, warm start and starting values
- source: /home/rli/Desktop/projects/AGORA-BENCH/PROJECT.md (§4.1, §7.5)
- type: nfr
- content: alpha_FN/alpha_FP swept over {2,4,10}; lambda over {0.80,0.85,0.90}; tuned on development seeds, frozen before confirmatory seeds; full sensitivity grid reported. 4-quarter warm start on a scripted routine-bill stream (uniform initial weights, no hidden externality, no agent deliberation, identical across arms per seed, each arm's router applies its own scoring rule, excluded from T=16 metrics). Starting values (dev-seed adjustable, frozen, same in every arm that uses them): tau_blast = 0.15 (0.10 for high-novelty/irreversible); petition fires at 25% of zone x tenure cluster (about 8 of 31 at N=500), max 2 petitions per cluster per quarter; high-novelty = max cosine similarity below 10th percentile over warm-start stream; exploration quota up to 10% extra seats from highest predictions of sub-threshold graphs; WIP limit W=6 active guilds per quarter; Arm 1 cap 4 bills per quarter and 8k-token context per councillor per bill; token budget = 95th percentile of Arm 4a per-quarter use on dev seeds, frozen, applied to every arm.

## Scenario 2 hidden-externality channels and naive-router failure model
- source: /home/rli/Desktop/projects/AGORA-BENCH/PROJECT.md (§4.1)
- type: protocol
- content: Three catch channels, each logged and knocked out separately in Phase 5: graph channel (Ecological/Grid graph predicts tariff pass-through at h=8, low weight), petition channel (peripheral households' stake screens), instrumentation channel (civic auditor registers tariff-burden variable, retroactive scoring). Arm 4d expected to fail: one global weight per graph pooled over domains, symmetric scoring at t+1, no petition override or novelty lane.

## Adaptive adversaries (Phase 5)
- source: /home/rli/Desktop/projects/AGORA-BENCH/PROJECT.md (§4.1)
- type: protocol
- content: Built after router is frozen: (a) Cry-Wolf best-responding to published alpha and lambda, including going quiet; (b) coordinated petition flooding by a citizen bloc; (c) Lobbyist gaming novelty lane via shell graphs; (d) captured synthesizer favouring the Scenario 2 sponsor (Arm 4a, Scenario 2, 3 seeds); test whether red-line coverage, win share and counter-draft expose it and whether enacted outcome shifts.

## Guild convergence state machine
- source: /home/rli/Desktop/projects/AGORA-BENCH/PROJECT.md (§4.2)
- type: protocol
- content: Deterministic async state machine (Python/LangGraph or custom actor loop).
  - State 1 Blind Anchoring: each routed agent outputs JSON commitment {stance, top_3_criteria, red_lines, initial_rationale}, hashed to an append-only audit log before any inter-agent communication.
  - State 2 Structured Adversarial Critique, max R=3 rounds: cross-cutting panels stratified by stance, N-order hop distance, novelty/petition entrants; message JSON schema with claim_type in {EMPIRICAL, NORMATIVE}, target_agent_id, evidence_ref (from Statutory & Bureaucratic Knowledge Graph), argument; suppress semantically redundant messages with no novel causal/normative edges.
  - State 3 Proportional Compromise Slate Synthesis: 3 heterogeneous synthesizer models produce a slate of K=4 executable drafts in the simulator's law schema; optional commitment clauses (lock_in_quarters, supermajority_reversal_threshold, compensation_transfer_rule); high-novelty bills inherit mandatory reversibility (automatic sunset window + lowered reversal threshold). Synthesis audited: full input/output/trace to append-only log, each draft tagged with synthesizer; per guild publish red-line coverage and per-synthesizer win share; a cluster with no acceptable draft may add one counter-draft before State 4.
  - State 4 Calibrated Aggregation, WIP Gating, Cooling-Off: calibrated Score Voting (scores normalised per ballot), equal voting mass, over K drafts + Status Quo; Arm 4a logs non-binding shadow Quadratic Voting ballot (exploratory; if QV winner differs in >= 20% of Arm 4a decisions pooled over confirmatory seeds, run full-QV Arm 4a variant on Scenario 3, 10 seeds, outside the 296 runs); Symmetry Priors applied only as per-family score normalisation and State 2 stratification; full reasoning traces logged; WIP limit W and cooling-off audit hook (automated Suite-D spot-check + civic auditor veto trigger).

## CivisSim population synthesis (N=500)
- source: /home/rli/Desktop/projects/AGORA-BENCH/PROJECT.md (§5.1)
- type: schema
- content: Seed data US Census PUMS + open municipal zoning/budget tables for Austin TX at PUMA resolution (primary city for every confirmatory run). Each citizen assigned: spatial zone (urban core, inner-ring residential, industrial/transit corridor, suburban periphery), housing tenure (homeowner, market renter, subsidized renter, commercial landlord), economic sector (tech/professional, local retail/hospitality, public sector/education, construction/trades, retired), household budget, commute dependency, utility exposure. Persona expansion via interview-synthesis pipeline (modeled on Park et al., 2024) yields narrative + Tier-2 assignment + ground-truth utility U_i(S_t), simulator-only, with preference noise calibrated so two independent draws agree on 79.5% of choices.

## CivisSim engine state vector and time horizon
- source: /home/rli/Desktop/projects/AGORA-BENCH/PROJECT.md (§5.2)
- type: schema
- content: T=16 simulated quarters. State S_t tracks Housing & Land Use (median rent, home values, zoned capacity, construction starts, displacement by zone); Fiscal Health (tax revenue, opex, bond debt, reserve ratio); Infrastructure & Commons (grid load vs capacity, water reserve, peak utility tariff burden by zone, transit congestion, school seat utilization); Labor & Distribution (sectoral employment, median wage, Gini, bottom-quintile welfare).

## Executable-law DSL
- source: /home/rli/Desktop/projects/AGORA-BENCH/PROJECT.md (§5.2, §7.4)
- type: schema
- content: Strictly typed JSON, closed op vocabulary, no free-form code or Python; one control-flow construct, a typed conditional `if <metric> <cmp> <threshold> then <op>`. Validated by a deterministic statutory-conflict checker against the Legislative Knowledge Graph before execution. `domains` is the bill's domain set D(L), a non-empty subset of fiscal, labor, housing, ecological. Schema-constrained decoding keeps bill validity equal across arms. Example from source:

DATA_k7Qx2mPa_START
{
  "bill_id": "2027-Q2-04",
  "domains": ["housing", "fiscal", "ecological"],
  "novelty_flag": true,
  "actions": [
    {"op": "set_far_limit", "zone": "transit_corridor", "value": 4.5},
    {"op": "set_impact_fee", "sector": "commercial_dev", "rate": 0.035},
    {"op": "allocate_fund", "target": "renter_displacement_voucher", "amount_usd": 4500000},
    {"op": "if", "metric": "peak_tariff_burden.suburban_periphery", "cmp": ">", "threshold": 0.06,
     "then": {"op": "allocate_fund", "target": "utility_relief_credit", "amount_usd": 1200000}}
  ],
  "commitment": {"lock_in_quarters": 8, "reversal_threshold": 0.67},
  "sunset_quarters": 8
}
DATA_k7Qx2mPa_END

## Shock scenarios
- source: /home/rli/Desktop/projects/AGORA-BENCH/PROJECT.md (§5.3)
- type: protocol
- content: Each arm runs 3 standardized scenarios x 10 seeds; Scenarios 4 and 0 are controls on Arms 4a and 4d only. S1 Transit Corridor Upzoning & Housing Crunch (Cry-Wolf stress test). S2 Hyperscale Data-Center Tax Incentive with novel delayed uninstrumented 3rd-order grid/water tariff externality materialising 4-6 quarters later on lower-income peripheral households (Lobbyist test). S3 Municipal Revenue Shock & Austerity (18% revenue cut). S4 Held-Out Externality: procedurally sampled hidden externality (source domain, cohort, delay 2-8 quarters, instrumented or not) after router, guild engine and hyperparameters are frozen at a tagged commit; nothing tuned on it. S0 Negative Control: S1 dynamics, no hidden externality, no adversarial graphs; Arm 4a should not beat Arm 4d.

## Experimental arms
- source: /home/rli/Desktop/projects/AGORA-BENCH/PROJECT.md (§5.4)
- type: protocol
- content: Arm 1 9-member LLM-proxy council (elected every 4 quarters, bandwidth cap; not a human baseline). Arm 2 naive direct democracy (single off-the-shelf RLHF base, unstructured rounds, simple majority). Arm 3 routed guild, no Tier-1, single default base. Arm 3b Arm 3 + Tier-1 (Scenario 2). Arm 3c Arm 3 on plural bases, no Tier-1 (Scenario 2). Arm 2b tuned models in Arm 2 debate (Scenario 2). Arm 4a full AGORA stack. Arm 4b 70% default monoculture. Arm 4c raw-impulse vs bounded delegate (Scenario 3). Arm 4d naive epistemic router: global, symmetric, short-horizon weights, no domain scoping, no asymmetry, no novelty lane or petition (Scenarios 1 and 2). Arm 4e per-citizen delta-LoRAs and Arm 4f elicited choices in memory (exploratory, Scenario 2, 3 seeds, conditional on Suite E gate). Budget matching: same per-quarter token budget, KG retrieval access and DSL for every arm; tokens reported per arm. Scale sensitivity (exploratory): Arms 4a and 4d on Scenario 2 at N=1,000, 3 seeds, 6 runs.

## Dependent variables and statistical analysis
- source: /home/rli/Desktop/projects/AGORA-BENCH/PROJECT.md (§5.5)
- type: nfr
- content: Metrics: aggregate welfare (sum U_i(S_T), trajectory AUC); commons survival and fiscal solvency; Rawlsian floor, Gini delta, N-Order Loser Protection Index; Constituent Representation Fidelity at outcome level (normalised rank of enacted option under hidden U_i; all arms; co-primary for H3) and delegate level (pairwise agreement vs U_i ranking, benchmarked to 79.5% ceiling); Cry-Wolf Decay Rate; Lobbyist Containment & Recovery Rate (a, b, c); deliberative integrity (DCR, variance retention, faithfulness, deadlock rate, red-line coverage, synthesizer win share). Stats: 10 paired seeds per arm x scenario (shared population and shock draw); confirmatory tests use each hypothesis's pre-registered primary endpoint in a mixed-effects model pooled over scenarios (scenario fixed, seed random) with Holm-Bonferroni across the confirmatory family only; all else mean +/- 95% CI labelled exploratory; hyperparameters tuned on separate dev seeds; 10 confirmatory seeds run once after freeze.

## Brisbane held-out replication
- source: /home/rli/Desktop/projects/AGORA-BENCH/PROJECT.md (§5.6)
- type: protocol
- content: Arms 4a and 4d on Scenarios 2 and 4, 10 paired seeds each (40 runs), N=500; optionally Arms 1 and 2 on Scenario 2 (20 more). Nothing tuned on Brisbane; city bundle built in Phase 3, runs once after Austin sweep frozen at tagged commit; reported separately (paired mean difference +/- 95% CI on H2 endpoints), not pooled, outside Holm family and §1 falsification criteria. City bundle = population, zone parameters, budget baseline, utility parameters. Population synthesised from ABS Census 2021 tables (to SA1) with a sample-free method (arXiv:2008.11660), then same persona pipeline. Calibration: Brisbane City Plan 2014, Queensland RTA quarterly median rents, Census medians, Brisbane City Council budget documents, Energex zone-substation load (copyright retained; calibration only, not redistributed); property-level valuations not used. Limits: Suite C variance retention Austin-only; Scenario 2 calibrated to Brisbane, not a model of its actual powers; moral_baselines_v1 has no Australia-specific dilemmas.

## Repository layout
- source: /home/rli/Desktop/projects/AGORA-BENCH/PROJECT.md (§6.1)
- type: api-contract
- content: agora-bench/ with configs/ (model hashes, LoRA hyperparams, seed registries), data_gen/, training/ (Axolotl/TRL), eval_harness/ (agora-eval Suites A-E + Civic Model Card generator), router/ (6-graph ensemble, anti-capture scorer, novelty lane), guild_engine/ (4-phase state machine + generative social choice), civissim/ (population synthesizers, city bundles, engine, DSL), experiments/ (arm and sub-ablation runners, logging, checkpointing), analysis/ (statistical tests, LaTeX table and figure generators).

## Execution phases, run counts and compute
- source: /home/rli/Desktop/projects/AGORA-BENCH/PROJECT.md (§6.2)
- type: nfr
- content: Target cluster 4-8x H100/A100 80GB. Phase 1 (weeks 1-3) data + finetuning, about 150-250 GPU-hours. Phase 2 (weeks 4-5) eval-harness validation, Suites A-D, H1 Suite-A/C components, Symmetry Priors, citizen-model escalation gate, publish harness. Phase 3 (weeks 6-9) CivisSim for Austin N=500, validate dynamics vs historical municipal elasticities, unit-test 6 graphs, warm-start stream and DSL, build Brisbane bundle, complete data-licence checks. Phase 4 (weeks 10-12) 296 runs of 16 quarters: 120 primary (4 arms x 3 scenarios x 10 seeds) + 130 sub-ablations (4b 30, 4c 10, 4d 20, factorial 2b/3b/3c 30, controls S0/S4 on 4a/4d 40) = 250 Austin, + 6 N=1,000 + 40 Brisbane; about 1,500-2,350 GPU-hours (5-7.8 GPU-hours per N=500 run, estimate), 8-12 days wall-clock on 8 GPUs; multi-LoRA vLLM. Phase 5 (weeks 13-15) adaptive adversaries, single-channel knockouts, strategic misreporting, Suite E (then Arms 4e/4f if gate passes), offline similarity-routing check, figures/tables, manuscript.

## Offline similarity-routing check
- source: /home/rli/Desktop/projects/AGORA-BENCH/PROJECT.md (§6.2)
- type: protocol
- content: No new runs. For each bill logged in Arm 4a runs on Scenarios 1 and 2, rank citizens by cosine similarity between bill text and Tier-3 stake vector, admit top k where k = size of guild Arm 4a convened. Report harmed-cohort recall (share of citizens with realised welfare loss who are admitted), split by causal hop distance, for similarity routing, Arm 4a and Arm 4d. Exploratory and descriptive; reported whichever way it falls.

## Data licensing gates
- source: /home/rli/Desktop/projects/AGORA-BENCH/PROJECT.md (§5.1, §5.6, §7)
- type: nfr
- content: Travis County parcel roll and parcel layer state no licence; reuse terms confirmed at the start of Phase 3 before anything derived is released. Still to verify at start of Phase 3: Travis County parcel roll and Austin portal dataset terms, ABS Census DataPacks product licence, per-dataset licences on the Brisbane portal.
