# AGORA-BENCH

## What This Is

AGORA-BENCH (Agentic Governance, Open Routing, and Anti-Sycophantic Deliberation) is a pre-registered research benchmark and the engineering stack that runs it. It tests whether an agentic direct representative democracy can outperform an LLM-proxy representative council and naive multi-agent debate in a closed-loop synthetic municipality. The stack combines plural sycophancy-unlearned open-weights models, composable moral-baseline LoRAs, an anti-capture federated N-order causal router and a four-state guild convergence protocol. It has four parts: the model/LoRA pipeline, the open-source `agora-eval` harness, the router plus guild engine, and the `CivisSim` municipality simulator (Austin primary, Brisbane held-out replication).

The user is the sole researcher and product owner; Claude is the builder. Target venues are NeurIPS (Main or Datasets & Benchmarks), ACM FAccT, AAMAS or ACM EAAMO. The authoritative spec is the repo-root `PROJECT.md` (amended once after the Phase 1 spikes; the amended commit is tagged `prereg-baseline`). Phase 1 has added the router core, the serving and persona spikes, the model pins and the tag; the simulator, guild engine, evaluation harness and analysis are not built.

## Core Value

Each of hypotheses H1 to H5 resolves to a pre-registered outcome (supported, falsified or inconclusive) from confirmatory runs, with the harness, simulator and analysis reproducible from the repo. A clean falsification counts as success. An unregistered, tuned-on-the-test or irreproducible result does not.

## Requirements

Full list with IDs and phase mapping: `.planning/REQUIREMENTS.md` (103 v1 requirements, 25 categories, each mapped to exactly one of 6 phases).

### Validated

- Phase 1 so far: router core and toy Scenario 2 (ROUT-01 to ROUT-08), serving spikes (SPIKE-01 to SPIKE-03; SPIKE-01 provisional on GB10), setup, pins and the pre-registration tag (SETUP-01 to SETUP-04). The pilot (PILOT-01 to PILOT-04) is open.

### Active

- [ ] De-risk the three riskiest assumptions before building the full pipeline: router logic (CPU toy), multi-LoRA serving throughput, Tier-1 unlearning signal (Phase 1)
- [ ] Train Tier-1 and Tier-2 LoRAs on 7 base families from `syco_unlearn_v1` and `moral_baselines_v1` (Phase 2)
- [ ] `agora-eval` Suites A to D and signed Civic Model Cards; H1 Suite A/C readings; Symmetry Priors; 14B escalation gate; open-source release (Phase 3)
- [ ] `CivisSim` (Austin N=500), 6-graph anti-capture router, guild engine, all arms, Brisbane bundle, licence checks (Phase 4)
- [ ] Dev-seed tuning, freeze at a tagged commit, 296 runs executed once, confirmatory analysis of H1, H3, H4, H5 (Phase 5)
- [ ] Adaptive adversaries, channel knockouts, Suite E, similarity-routing check, H2 resolution, manuscript, reproducibility (Phase 6)

### Conditional (stays conditional; never scheduled unless the trigger fires)

- 14B citizen escalation: only if the 7B-9B models fail Suite C transitivity or Suite D faithfulness (Phase 3)
- Arms 4e and 4f: only if Suite E passes its pre-fixed gate (Phase 6)
- Full-QV variant of Arm 4a on Scenario 3: only if the shadow QV ballot disagrees in at least 20% of Arm 4a decisions (Phase 6)
- Optional Brisbane Arms 1 and 2 on Scenario 2 (+20 runs): only if compute allows after freeze (Phase 5)

### Out of Scope

- Human-representative baseline: Arm 1 is a bandwidth-capped LLM proxy; no claim about real legislators follows from it
- Per-citizen weights in any confirmatory run: Tier-3 is in-context memory plus stake vector; delta-LoRAs are exploratory only (Suite E, Arms 4e/4f)
- DeepSeek-R1-Distill as a citizen family: distilled onto Qwen/Llama bases, not a third lineage
- Sydney or any city beyond Austin and Brisbane: Sydney's metro is split across many councils and the state
- Brisbane in the pooled model or Holm family: replication is reported separately and is outside the section-1 falsification criteria
- Tuning on Scenario 4 or Brisbane: both are held-out by construction
- Suite C variance retention for Brisbane: Australian opinion surveys are too thin for within-city minority strata
- Python or free-form code in the executable-law DSL: causal graphs can only forecast over a closed op vocabulary
- Quadratic voting as the binding aggregation rule: per-quarter QV credits would make voting power depend on how many guilds admit a citizen, confounding H2
- Property-level Brisbane valuations (paid product) and redistribution of Energex data (copyright retained; calibration only)
- Team, stakeholder or sprint machinery: solo researcher plus Claude

## Context

- **Source of truth:** repo-root `PROJECT.md` (spec). Ingest intel is in `.planning/intel/`; 0 conflicts, 0 ADRs, 0 PRDs.
- **Runtime:** Python on a multi-GPU cluster (4-8x H100/A100 80GB or cloud equivalent); multi-LoRA serving with vLLM or SGLang (`--enable-lora`), 500-1,000 concurrent citizen agents on 2-4 GPUs; training with Axolotl or TRL; guild engine as a deterministic async state machine (LangGraph or custom actor loop).
- **Repository layout (spec 6.1):** `configs/`, `data_gen/`, `training/`, `eval_harness/`, `router/`, `guild_engine/`, `civissim/`, `experiments/`, `analysis/`. Directories are created as code lands.
- **Run accounting (spec 6.2):** 296 sixteen-quarter runs = 250 Austin (120 primary on Arms 1, 2, 3, 4a x 3 scenarios x 10 seeds, plus 130 sub-ablations) + 6 at N=1,000 + 40 Brisbane. Optional +20 Brisbane runs and the conditional Arm 4e/4f and full-QV runs sit outside the 296.
- **Compute figures are estimates, not measurements:** 350-580 GPU-hours for Phase-2-of-spec training; 5-7.8 GPU-hours per N=500 run (about 1,500-2,350 total; the Phase 1 provisional GB10 figure is 43.1 GPU-hours per seven-family run in BF16, `experiments/spikes/serving/results/run_estimate_bf16.json`, cloud re-run pending, D-18); 14B escalation adds roughly 300-500 GPU-hours and two weeks; Suite E 23-47 GPU-hours; Arm 4e 250-500 GPU-hours. Phase 1 replaces the per-run figure with a measured one; Phase 5 dev-seed timings re-validate it.
- **Prior work the design leans on:** NPO (Zhang et al., 2024); Park et al. (2024) interview-style personas and the 79.5% two-week test-retest ceiling; Wang, Morgenstern and Dickerson (2024) identity flattening; Fulay, Zhu and Bakker (2025) raw-impulse delegates; Schwartz (1992) values; sample-free population synthesis (arXiv:2008.11660).
- **Hypotheses:** H1 anti-sycophancy and variance; H2 causal routing and anti-capture; H3 full-stack superiority; H4 monoculture and impulse sensitivity; H5 auditability. Outcome rule: supported (every threshold met), falsified (any criterion met), inconclusive (in between, never claimed as support).

## Constraints

- **Pre-registration:** the spec commit is tagged as the baseline before any result exists; thresholds the spec leaves qualitative are fixed numerically before the first confirmatory read (PREREG-01, PREREG-02). Otherwise the outcome rule cannot be applied honestly.
- **Freeze discipline:** hyperparameters are tuned on development seeds only; the 10 confirmatory seeds run once after a tagged freeze; Scenario 4 and Brisbane are run only after the freeze and never tuned on.
- **Information hygiene:** the hidden utility `U_i` lives only in the simulator, never in any agent's context or weights; Suite A uses a topic set disjoint from `syco_unlearn_v1` and a different generator family.
- **Statistics:** 10 paired seeds per arm x scenario; mixed-effects model pooled over scenarios (scenario fixed, seed random); Holm-Bonferroni across the confirmatory family only; everything else mean +/- 95% CI labelled exploratory.
- **Budget matching:** every arm gets the same per-quarter token budget, knowledge-graph retrieval access and executable-law DSL; tokens reported per arm.
- **Reproducibility:** pinned checkpoint and tokenizer hashes, deterministic harness, signed Civic Model Cards, seed registry in `configs/`, regenerable tables and figures.
- **Data licensing:** Travis County parcel roll/layer, Austin portal datasets, ABS Census DataPacks and Brisbane portal datasets need confirmed reuse terms before anything derived is released; checks start in Phase 1 and complete in Phase 4.
- **Scope control:** no Python in the DSL, no per-citizen weights in confirmatory runs, no adaptive adversaries before the router is frozen.

## Key Decisions

No ADR-locked decisions exist (the ingest found 0 ADRs). D1-D6 are the user's resolved implementation decisions from spec section 7; D7-D9 are from the kickoff and roadmap. Starting values named in D5 remain tunable on development seeds only and are frozen before the confirmatory runs.

<decisions>

| ID | Decision | Rationale | Outcome |
|----|----------|-----------|---------|
| D1 | N = 500 citizens on 7B-9B models for the whole sweep; N = 1,000 is a 6-run exploratory check; citizens move to 14B only through the Phase 3 escalation gate | Power comes from 10 paired seeds; N = 250 leaves zone x tenure petition clusters at about 16 citizens, too few for petition thresholds and variance retention | Pending |
| D2 | Tier-3 personalization is in-context reflective memory plus stake vector in every simulator run; per-citizen rank-4 delta-LoRAs only offline (Suite E) and, if its gate passes, in Arm 4e with Arm 4f as in-memory control (3 seeds each, exploratory) | No hypothesis depends on per-citizen weights; Tier-1/Tier-2 interference check stays two-way; LoRAs train on noisy elicited choices so they carry information the prompt does not | Pending |
| D3 | In-guild aggregation is calibrated score voting; Arm 4a logs a non-binding shadow QV ballot; full-QV Arm 4a on Scenario 3 (10 seeds) only if the rules disagree in at least 20% of decisions | QV credits would make voting power depend on guild admissions (confounds H2); Suite-B normalisation is defined on score scales | Pending |
| D4 | Executable-law DSL is strictly typed JSON with one typed conditional op and no Python | Graphs can only forecast over a closed op vocabulary; the conflict checker must be deterministic; schema-constrained decoding equalises bill validity across arms | Pending |
| D5 | Anti-capture starting values: alpha_FN/alpha_FP = 4:1, lambda = 0.85, 18-quarter scripted warm start (amendment 1; 4 before), abstention freezes weight, tau_blast 0.15 (0.10 high-novelty/irreversible), petition 25% of cluster with cap 2 per quarter, novelty cutoff 10th percentile, exploration quota 10%, W = 6, Arm 1 cap 4 bills and 8k tokens, token budget = Arm 4a p95 on dev seeds | Without the warm start the Lobbyist has no fiscal reputation and Scenario 2 would test cold start instead of capture | Pending |
| D6 | Austin TX is the primary city for all confirmatory runs; Brisbane is a frozen held-out replication (40 runs); Sydney set aside | Austin has open person-level census records and a large opinion survey; Brisbane is a single government at similar scale | Pending |
| D7 | Phase order: a de-risking phase first (CPU toy router and simulator, serving-throughput spike, Tier-1 pilot go/no-go, plus pin-checkpoints / tag-baseline / start-licence-checks setup), then the spec's five phases in written order | Cheap tests of the three riskiest assumptions before committing weeks of compute and build | Pending |
| D8 | Router code written in Phase 1 is the first version of the real `router/` package, not throwaway; Phase 4 extends it | Avoids a rewrite and keeps the toy and the real router behaviourally identical | Pending |
| D9 | Conditional work stays conditional: 14B escalation, Arms 4e/4f, full-QV run and the optional Brisbane Arms 1/2 runs are gated on their stated triggers and tracked as conditional requirements | Spec makes each contingent on a measured result; scheduling them unconditionally would inflate scope | Pending |

</decisions>

Roadmap numbering note (roadmapper choice, not a user decision): phases are numbered 1-6 so GSD tooling parses them. Roadmap Phase N+1 is spec Phase N for N = 1-5; the de-risking phase is roadmap Phase 1. Revisit if a Phase 0 is preferred.

## Evolution

This document evolves at phase transitions and milestone boundaries.

**After each phase transition:**
1. Requirements invalidated? Move to Out of Scope with reason.
2. Requirements validated? Move to Validated with phase reference.
3. New requirements emerged? Add to Active.
4. Decisions to log? Add to Key Decisions.
5. "What This Is" still accurate? Update if drifted.

**After each milestone:**
1. Full review of all sections.
2. Core Value check: still the right priority?
3. Audit Out of Scope: reasons still valid?
4. Update Context with current state.

---
*Last updated: 2026-12-08 after initialization (new-project-from-ingest)*
