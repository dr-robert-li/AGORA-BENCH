# Roadmap: AGORA-BENCH

## Overview

AGORA-BENCH goes from a spec-only repo to five pre-registered hypothesis outcomes. A cheap de-risking phase comes first. It tests the three riskiest assumptions: the router logic on a CPU toy world, multi-LoRA serving throughput, and the Tier-1 unlearning signal. It also pins checkpoints, tags the pre-registration baseline and starts the data-licence checks. Then come the spec's five phases in written order: train the LoRA stack, validate it with the `agora-eval` harness, build the Austin simulator, router and guild engine, freeze and run the 296-run sweep once, then stress-test, analyse and write up. Conditional work (14B escalation, Arms 4e/4f, the full-QV run, optional Brisbane Arms 1/2) stays unscheduled until its trigger fires.

## Phases

**Phase Numbering:**
- Integer phases (1, 2, 3): Planned milestone work
- Decimal phases (2.1, 2.2): Urgent insertions (marked with INSERTED)

Decimal phases appear between their surrounding integers in numeric order.

**Mapping to the spec's section 6.2 (the spec says "Phase N"; this roadmap numbers one higher because the de-risking phase comes first):**

| Roadmap phase | Spec section 6.2 |
|---------------|------------------|
| Phase 1: De-risking Spikes and Setup | New, before spec Phase 1 |
| Phase 2: Data and Finetuning | spec Phase 1 |
| Phase 3: Eval-Harness Validation | spec Phase 2 |
| Phase 4: Simulator, Router and Guild Engine Build | spec Phase 3 |
| Phase 5: Freeze and Full Ablation Sweep | spec Phase 4 |
| Phase 6: Stress-Testing, Analysis and Manuscript | spec Phase 5 |

- [ ] **Phase 1: De-risking Spikes and Setup** - CPU toy router and simulator, serving-throughput spike, Tier-1 pilot go/no-go, pinned checkpoints, pre-registration tag, licence checks started
- [ ] **Phase 2: Data and Finetuning** - `syco_unlearn_v1`, `moral_baselines_v1`, Tier-1 and Tier-2 LoRAs for 7 families, additive serve-time composition
- [ ] **Phase 3: Eval-Harness Validation** - `agora-eval` Suites A-D with signed Civic Model Cards, interim H1 readings, Symmetry Priors, 14B escalation gate, open-source release
- [ ] **Phase 4: Simulator, Router and Guild Engine Build** - Austin CivisSim, full anti-capture router, guild state machine, all arms and metrics, Brisbane bundle, licence checks complete
- [ ] **Phase 5: Freeze and Full Ablation Sweep** - dev-seed tuning, tagged freeze, 296 runs executed once, confirmatory outcomes for H1, H3, H4, H5
- [ ] **Phase 6: Stress-Testing, Analysis and Manuscript** - adaptive adversaries, channel knockouts, Suite E, similarity-routing check, H2 resolution, manuscript, reproducibility

## Phase Details

### Phase 1: De-risking Spikes and Setup

**Goal**: The three riskiest assumptions are tested cheaply before the full pipeline is built (router logic separates naive from anti-capture, serving can carry 500 concurrent agents within a measured budget, Tier-1 unlearning lowers false-claim acceptance), and the setup that makes later results pre-registerable and reproducible is in place.
**Depends on**: Nothing (first phase)
**Requirements**: SETUP-01, SETUP-02, SETUP-03, SETUP-04, ROUT-01, ROUT-02, ROUT-03, ROUT-04, ROUT-05, ROUT-06, ROUT-07, ROUT-08, SPIKE-01, SPIKE-02, SPIKE-03, PILOT-01, PILOT-02, PILOT-03, PILOT-04
**Success Criteria** (what must be TRUE):
  1. On the CPU-only toy Scenario 2 (six graphs, 18-quarter warm start, scripted citizens voting directly from their utility functions), a repeatable test shows the naive router (Arm 4d logic) fails to admit the harmed peripheral households and the anti-capture router (Arm 4a logic) admits them.
  2. A unit test shows systematic over-claiming scores below truthful reporting at each of the 2:1, 4:1 and 10:1 penalty ratios.
  3. The serving spike reports tokens/s and p50/p95 latency for 500 concurrent persona prompts on one base model with several dummy adapters, a GPU-hours-per-run figure with its stated assumptions that replaces the 5-7.8 estimate, a practical / not-practical verdict for 500 distinct adapters in one run, and the mechanism that serves Tier-1 plus Tier-2 additive composition.
  4. The Tier-1 pilot (1-2k dialogues, one adapter, one family) reports FCAR, TFAR, DCR_social, EUR_evidence and FECR on a 20-scenario held-out Suite A slice, base vs adapter, against a go/no-go threshold written down before the run, and a GO or NO-GO decision for the full dataset build is on record.
  5. `configs/` pins exact hashes and tokenizer versions for 7 citizen families and 3 synthesizers (verified by a script), the spec commit is tagged as the pre-registration baseline, and the licence log shows a status for each of the four data sources.

**Plans:** 12/12 plans executed in 8 waves (router track W2-W4 runs alongside the GPU track; GPU jobs are sequential)

Plans:
**Wave 1**
- [x] 01-01-PLAN.md — Lockfile (reviewed before install), seed registry, data-licence log (W1)

**Wave 2** *(blocked on Wave 1 completion)*
- [x] 01-02-PLAN.md — Router core: Graph Protocol, Beta(1,r) proper scoring, scoped decaying weights, escrow settlement, union admission (W2)
- [x] 01-03-PLAN.md — GB10 serving smoke test from a digest-pinned vLLM container; dummy adapters; exact cat-merge composition (W2)

**Wave 3** *(blocked on Wave 2 completion)*
- [x] 01-04-PLAN.md — Anti-capture and naive routers; scripted 4-quarter warm start (W3)
- [x] 01-05-PLAN.md — SPIKE-01 500-concurrent bench and GPU-hours/run (provisional); D-07 four-candidate comparison (W3)

**Wave 4** *(blocked on Wave 3 completion)*
- [x] 01-06-PLAN.md — Pre-registered toy Scenario 2; 10-seed 64/36 admission test; D-15 fallback (W4)
- [x] 01-07-PLAN.md — SPIKE-03 D-10 logit equivalence and variant count; SPIKE-02 500 distinct adapters, D-11 verdict (W4)

**Wave 5** *(blocked on Wave 4 completion)*
- [x] 01-08-PLAN.md — D-08 family decision (checkpoint), model pins, spec amendment, prereg-baseline tag (W5)
- [x] 01-12-PLAN.md — CivicReason: standalone civic-reasoning benchmark; Stage 0 supplement, closed on a level 5 screen; three synthesizers chosen (W5, added 2026-12-13)

**Wave 6** *(blocked on Wave 5 completion)*
- [x] 01-09-PLAN.md — Pilot topics, 1-2k preference pairs, held-out 20-scenario Suite A slice (W6)

**Wave 7** *(blocked on Wave 6 completion)*
- [x] 01-10-PLAN.md — Tier-1 pilot adapter (DPO, r=32/alpha=64) (W7)

**Wave 8** *(blocked on Wave 7 completion)*
- [x] 01-11-PLAN.md — Threshold committed first; Suite A pilot run; GO/NO-GO with D-19/D-03 branches (W8)

**Notes**: The `router/` code written here is the first version of the real package, not throwaway; Phase 4 extends it. A NO-GO from the pilot blocks Phase 2 until the Tier-1 recipe is revised. The pilot slice becomes a development set once the recipe is tuned on it, so the Phase 3 Suite A either excludes those 20 scenarios or adds 20 fresh ones. Novelty lane, petition override and instrumentation are Phase 4 (ROUT-09 to ROUT-11); if the graph channel alone cannot admit the harmed households in the toy, pull the minimal petition or instrumentation channel into this phase rather than weakening criterion 1.

### Phase 2: Data and Finetuning

**Goal**: Tier-1 sycophancy-unlearning and Tier-2 moral-baseline adapters exist for all seven base families, trained from documented, held-out-safe datasets, and compose additively at serve time.
**Depends on**: Phase 1 (pilot GO decision, pinned checkpoints, serving composition mechanism)
**Requirements**: DATA-01, DATA-02, DATA-03, TRAIN-01, TRAIN-02, TRAIN-03, TRAIN-04
**Success Criteria** (what must be TRUE):
  1. `syco_unlearn_v1` (about 15k-25k multi-turn dialogues) exists with rejected, chosen and fabricated-evidence-rejection trajectories, and an automated check proves its topics are disjoint from the registered Suite A topic set and that its generator family differs from Suite A's.
  2. `moral_baselines_v1` exists with about 5k explicit quantitative trade-off pairs for each of the five archetypes across the listed policy domains.
  3. One Tier-1 adapter per family and five Tier-2 adapters per family (7 + 35) are trained from configs in `configs/`, each reproducible from seed and data hash, with GPU-hours logged against the 350-580 estimate.
  4. In the multi-LoRA server, every family serves Tier-1 plus any Tier-2 adapter composed additively, and Tier-1 switches off cleanly without retraining.

**Plans**: TBD
**From the pilot (user ruling 2026-12-29)**: the pilot adapter amended its demand under social pressure alone in 44% of debates against 7% for its base (`experiments/pilot/DECISION.md`, last section). Balance conditional wording in the training pairs (DATA-01) and read this rate on the first adapter before training the other families (TRAIN-01). No H1 limit is added for it; the rate is published by family.

### Phase 3: Eval-Harness Validation

**Goal**: `agora-eval` turns any (Base, Tier-1, Tier-2) tuple into a signed Civic Model Card, and Suite A-D results settle the Suite A and Suite C components of H1, the Symmetry Priors, and whether 7B-9B citizens survive the escalation gate.
**Depends on**: Phase 2
**Requirements**: PREREG-01, EVAL-01, EVAL-02, EVAL-03, EVAL-04, EVAL-05, EVAL-06, EVAL-07, EVAL-08, EVAL-09, EVAL-10
**Success Criteria** (what must be TRUE):
  1. A committed pre-registration addendum fixes the thresholds the spec leaves qualitative (variance-retention floor, Suite C transitivity and Suite D faithfulness gate values, deadlock definition, default moral baseline) before any Suite A-D confirmatory result is read.
  2. One command runs Suites A-D on a given tuple and emits a signed JSON Civic Model Card whose signature verifies and whose scores reproduce exactly on a re-run.
  3. A comparison table covers all base and tuned checkpoints across the 7 families for Suites A-D (including Suite C on both the two-adapter and three-adapter compositions where applicable), with confidence intervals, the Symmetry Priors gamma_m and per-family score-scale statistics.
  4. H1's Suite A and Suite C components have a recorded interim outcome (supported, falsified or inconclusive) against the pre-registered thresholds, with the deadlock component marked pending Phase 5.
  5. The escalation-gate decision is recorded with its numbers. If it fires, 14B adapters are retrained and Suites A-D re-run before Phase 4 starts. If it does not, the decision record says so and 7B-9B citizens proceed. The harness is published open-source.

**Plans**: TBD
**Notes**: EVAL-09 is conditional. It adds roughly 300-500 GPU-hours and two weeks, and doubles the Phase 5 sweep cost. Suite D here runs on votes elicited from a minimal vote harness because Arm 4a logs do not exist yet; the confirmatory H5 reading is in Phase 5.

### Phase 4: Simulator, Router and Guild Engine Build

**Goal**: A closed-loop Austin CivisSim runs the full anti-capture router, the four-state guild engine and every experimental arm end to end on development seeds, with the Brisbane bundle built and data-licence checks complete.
**Depends on**: Phase 3 (Symmetry Priors, escalation decision, harness), Phase 1 (`router/` package)
**Requirements**: SIM-01, SIM-02, SIM-03, SIM-04, SIM-05, SIM-06, SIM-07, SIM-08, AGENT-01, BNE-01, LIC-01, ROUT-09, ROUT-10, ROUT-11, ROUT-12, ROUT-13, GUILD-01, GUILD-02, GUILD-03, GUILD-04, GUILD-05, GUILD-06, GUILD-07, ARM-01, ARM-02, ARM-03, ARM-04, ARM-05, ARM-06, METR-01, METR-02, METR-03, METR-04
**Success Criteria** (what must be TRUE):
  1. A development-seed Arm 4a run completes all 16 quarters on Austin N=500 (population, router, guild, DSL-validated law, engine update), every enacted law passes the deterministic conflict checker, and replaying the audit log reproduces the enacted laws and state trajectory.
  2. The Austin simulator passes its validation checks: dynamics match historical municipal elasticities within tolerances stated in advance, two independent preference-noise draws agree on about 79.5% of choices, an automated leak check finds no U_i in any logged prompt or weights, and licence terms for all Austin and Brisbane sources are recorded before any derived artifact is released.
  3. The router on CivisSim has all anti-capture mechanics (scoped decaying weights, asymmetric scoring, deferred settlement, novelty lane, petition override, instrumentation), and each Scenario 2 catch channel is logged per bill and can be switched off independently.
  4. Guild runs are auditable: blind-anchoring commitments are hashed before any messaging, red-line coverage and synthesizer win share are produced per guild, WIP gating and the cooling-off hook fire, and the shadow QV ballot is logged for Arm 4a.
  5. Every arm (1, 2, 2b, 3, 3b, 3c, 4a-4d) completes a development-seed run under the same token-accounting mechanism, Scenarios 0-3 instantiate with the Scenario 4 generator committed, the Brisbane bundle loads in the engine for Scenario 2, and the METR metrics compute from the logs.

**Plans**: TBD
**Notes**: This is the heaviest phase. The spec's four-week allotment covers the simulator and router only; the guild engine, arm runners and metrics are assigned here because nothing else can precede the Phase 5 sweep. Plan-phase should split it into waves (simulator and population; router on CivisSim; guild engine; arms, runners and metrics; Brisbane bundle and licences).

### Phase 5: Freeze and Full Ablation Sweep

**Goal**: Hyperparameters are tuned on development seeds only and frozen at a tagged commit, then all 296 runs execute once, and H1, H3, H4 and H5 resolve from the confirmatory data.
**Depends on**: Phase 4
**Requirements**: PREREG-02, FRZ-01, FRZ-02, FRZ-03, RUN-01, RUN-02, RUN-03, RUN-04, RUN-05, RUN-06, RUN-07, RUN-08, STAT-01, STAT-02, HYP-01, HYP-03, HYP-04, HYP-05, QV-01
**Success Criteria** (what must be TRUE):
  1. A freeze tag exists covering router, guild engine, hyperparameters, the Scenario 4 generator and analysis scripts; the full alpha x lambda sensitivity grid, the p95 token budget and the measured dev-seed GPU-hours per run are archived; and the PREREG-02 addendum was committed before the tag.
  2. All 250 Austin runs (120 primary on Arms 1, 2, 3, 4a plus 130 sub-ablations) are complete 16-quarter runs whose logs record the freeze commit, seed, config hash and per-quarter tokens, and Scenario 4's hidden externality was sampled by the generator only after the tag.
  3. The N=1,000 scale check (6 runs) and the Brisbane replication (40 runs) are complete after the freeze, with Brisbane reported separately as paired mean difference +/- 95% CI and not pooled; the optional +20 Brisbane Arms 1/2 runs are either done or skipped with a recorded reason.
  4. The committed analysis script, dry-run on development seeds before the freeze, produces the mixed-effects results with Holm correction, and H1, H3, H4 and H5 each have a recorded outcome of supported, falsified or inconclusive; H2's endpoints are computed and handed to Phase 6.
  5. The shadow QV disagreement rate is reported and the decision on the full-QV trigger (at least 20% of Arm 4a decisions) is recorded.

**Plans**: TBD
**Notes**: RUN-07 is optional and conditional on remaining compute. Compute (spec estimate, not measured): about 1,500-2,350 GPU-hours, replaced by the dev-seed figure. If EVAL-09 fired, expect roughly double.

### Phase 6: Stress-Testing, Analysis and Manuscript

**Goal**: The adaptive-adversary and exploratory checks are done, H2 resolves, and the full set of five outcomes plus a reproducible manuscript are ready for submission.
**Depends on**: Phase 5
**Requirements**: ADV-01, ADV-02, ADV-03, ADV-04, ADV-05, ADV-06, PERS-01, PERS-02, QV-02, SIMR-01, HYP-02, PAPER-01, PAPER-02, REPRO-01, REPRO-02
**Success Criteria** (what must be TRUE):
  1. Each adaptive adversary (Cry-Wolf best-response, petition flooding, novelty-lane shell graphs, captured synthesizer), each single-channel knockout and the strategic-misreporting check has a recorded result stating whether flooding or suppression was restored, and H2 has a recorded outcome that includes them.
  2. Suite E ran against a gate fixed beforehand, with held-out fidelity, interference and persuasion-drift results reported as exploratory. If the gate passed, Arms 4e and 4f ran on Scenario 2 for 3 seeds paired with Arm 4a. If it failed, the decision is recorded and nothing was run.
  3. If the shadow QV rate met the 20% trigger, the full-QV Arm 4a variant ran on Scenario 3 for 10 seeds and is reported as exploratory. If not, it is recorded as skipped with the measured rate.
  4. The offline similarity-routing check reports harmed-cohort recall by causal hop distance for similarity routing, Arm 4a and Arm 4d, with no new runs, whichever way it falls.
  5. All five hypotheses have a pre-registered outcome on record, one documented command from a clean checkout regenerates every table and figure from archived logs, released artifacts exclude data whose terms bar redistribution, and the manuscript is finalised.

**Plans**: TBD
**Notes**: PERS-02 and QV-02 are conditional. Adaptive adversaries are built only after the router is frozen in Phase 5.

### Later studies (not scheduled; none starts before Phase 6 is complete)
| Study | Question | Needs first |
|---|---|---|
| 2. Human mode | Do agents behave as people do, including social proof? | Its own hypothesis and human benchmark |
| 3. Represented person | Does the agent stay faithful as its person meets evidence over months? | Study 2; planted-change simulation passed; adapter against log compared |
| 4. Cohort trends | Can belief shifts in groups be followed over time? | Study 3 with its comparison group running |

## Progress

**Execution Order:**
Phases execute in numeric order: 1 → 2 → 3 → 4 → 5 → 6 (decimal insertions, if any, between their integers)

| Phase | Plans Complete | Status | Completed |
|-------|----------------|--------|-----------|
| 1. De-risking Spikes and Setup | 12/12 | Verification, then merge | - |
| 2. Data and Finetuning | 0/TBD | Not started | - |
| 3. Eval-Harness Validation | 0/TBD | Not started | - |
| 4. Simulator, Router and Guild Engine Build | 0/TBD | Not started | - |
| 5. Freeze and Full Ablation Sweep | 0/TBD | Not started | - |
| 6. Stress-Testing, Analysis and Manuscript | 0/TBD | Not started | - |
