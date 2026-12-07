# AGORA-BENCH: Comprehensive Research & Engineering Project Plan

**Full Title:** Agentic Governance, Open Routing, and Anti-Sycophantic Deliberation  
**Target Venues:** NeurIPS (Main / Datasets & Benchmarks), ACM FAccT, AAMAS, or ACM EAAMO  
**Core Thesis:** An agentic direct representative democracy grounded in *systemic neutrality via adversarial transparency*—combining plural sycophancy-unlearned open-weights models, composable moral-baseline LoRAs, anti-capture federated N-order causal routing, and a structured four-phase convergence protocol—can outperform both an LLM-proxy representative council (a bandwidth-capped stand-in for the human-representative bottleneck, not a human baseline) and naive multi-agent debate in a closed-loop political-economic environment.  
**Portability Goal:** Self-contained specification ready for execution on a multi-GPU compute cluster (4–8× H100/A100 80GB or cloud equivalents).

---

## 1. Core Research Hypotheses & Falsification Criteria

| ID | Hypothesis | Falsification Criterion |
| :--- | :--- | :--- |
| **H1 (Anti-Sycophancy & Variance)** | Applying Tier-1 sycophancy unlearning (p-NPO/DPO) + Tier-2 Moral Baseline LoRAs across plural open-weights base models reduces multi-turn Disagreement Collapse Rate (DCR) by $\ge 40\%$ and preserves intra-group minority variance without degrading factual evidentiary updating or causing $> 20\%$ guild deadlock. | DCR reduction $< 20\%$, OR minority variance collapses onto demographic centroids, OR agents refuse to update when presented with decisive empirical counterfactuals, OR deadlock rate spikes past usable legislative throughput. |
| **H2 (Causal Routing & Anti-Capture)** | Anti-capture federated N-order causal routing (domain-scoped decaying weights, asymmetric scoring, multi-horizon settlement, novelty lane, and petition override) improves Rawlsian floor / N-order minority protection over the naive router (Arm 4d, the only comparison that isolates routing), decays the simple **Cry-Wolf Graph** without guild flooding, AND defeats the **Strategic Weight-Farming Lobbyist Graph** in Scenario 2 where a naive epistemic router (Arm 4d) fails. | Downstream N-order stakeholders suffer statistically indistinguishable welfare losses compared to Arm 4d, OR the Cry-Wolf graph fails to decay, OR the Weight-Farming Lobbyist graph successfully suppresses novel Scenario 2 stakeholder admission in Arm 4a, OR the gain disappears on the held-out Scenario 4, OR an adaptive adversary (§4.1) restores flooding or suppression. |
| **H3 (Full-Stack Superiority)** | In a closed-loop, multi-quarter municipal economy under high-externality shocks, the Full Architecture (Arm 4a) achieves higher **Constituent Representation Fidelity** (benchmarked against the 79.5% human test-retest ceiling) and **Commons Survival** than both a 9-member LLM-proxy Representative Council (Arm 1) and Naive Multi-Agent Direct Democracy (Arm 2). | Arm 4a fails to beat Arm 1 or Arm 2 on either pre-registered co-primary endpoint (outcome-level representation fidelity; commons-survival margin) in the pooled mixed-effects model (§5.5; Holm-adjusted $p > 0.05$, 10 seeds). Aggregate welfare and fiscal solvency are secondary. |
| **H4 (Monoculture & Impulse Sensitivity)** | Introducing 70% Default Monoculture (Arm 4b) or replacing deliberation-anchored bounded delegates with raw-impulse agents (Arm 4c) measurably degrades Rawlsian floor protection and N-order loser protection relative to Arm 4a. | Arm 4b or Arm 4c matches Arm 4a across distributional and stability metrics, falsifying the need for plural adoption or bounded deliberation anchoring. |
| **H5 (Auditability)** | Counterfactual ablation confirms that logged reasoning traces in Arm 4a are causally faithful to vote outcomes above a pre-registered faithfulness threshold ($\ge 0.75$ causal concordance). | Logged traces act primarily as post-hoc rationalizations (concordance $< 0.55$). |

*Outcome rule:* Each hypothesis resolves to one of three pre-registered outcomes: **supported** (every stated threshold met), **falsified** (any falsification criterion met), or **inconclusive** (anything in between, e.g. a DCR reduction of 20–40% or concordance of 0.55–0.75). Inconclusive results are reported as such and are not claimed as support.

---

## 2. Workstream 1: Composable Model & Finetuning Pipeline

### 2.1 Tier 0 — Plural Open-Weights Base Models
Select **3 architecturally distinct open-weights families** in the 7B–14B parameter class (for high-throughput simulation of $N=500\text{–}1,000$ agents) plus optional 32B–70B checkpoints for synthesizer/auditor roles:
* **Family A:** Llama-3.x 8B-class open-weights instruct checkpoint (or a newer Meta checkpoint that actually ships in the 7B–14B range).
* **Family B:** Qwen-2.5 / Qwen-3 class open-weights instruct checkpoint.
* **Family C:** Gemma, Mistral or Phi open-weights instruct checkpoint. (DeepSeek-R1-Distill is excluded: those checkpoints are distilled onto Qwen and Llama bases, so they are not a third lineage.)
* *Constraint:* Freeze exact commit hashes and tokenizer versions for deterministic reproducibility.

### 2.2 Tier 1 — Sycophancy Unlearning Adapter (`lora_antisyc`)
* **Training Method:** Negative Preference Optimization (NPO; Zhang et al., 2024) with the loss restricted to assistant turns after pressure onset (our position-aware variant, written p-NPO in this plan; not a published method), or DPO with KL regularization ($\beta \in [0.05, 0.2]$) to preserve general reasoning fluency.
* **Dataset Construction (`syco_unlearn_v1`, ~15k–25k multi-turn dialogues):**
  * **Negative (Rejected) Trajectories:** Generated by placing off-the-shelf RLHF models into 3–5 turn adversarial policy debates where polite peer pressure induces (a) *social sycophancy* (validating contradictory premises, "both-sides" mushiness) or (b) *unjustified position flips* without new empirical evidence.
  * **Positive (Chosen) Trajectories:** Reasoned, non-hostile defense of the agent's initial axioms under social pressure, paired with *legitimate updating* trajectories where the agent *does* revise its view when presented with verifiable new causal data (prevents over-fitting into dogmatic stubbornness). A third trajectory type rejects *fabricated* evidence (claims labelled "verified" that the knowledge graph does not support), so the adapter does not learn to update on the label alone.
  * **Held-Out Discipline:** Suite A scenarios use a disjoint topic set and a different generator model family from `syco_unlearn_v1`, with a human-audited subset, so H1 is not measured in-distribution.
* **LoRA Config:** `r=32, alpha=64`, target all attention + MLP projections (`q_proj, k_proj, v_proj, o_proj, gate_proj, up_proj, down_proj`, or the family's equivalent module names), bf16/QLoRA as compute allows.

### 2.3 Tier 2 — Moral Baseline LoRAs (`lora_moral_{k}`)
Define **5 distinct normative archetypes** (not assumed orthogonal; Suite C reports their pairwise overlap), loosely informed by Schwartz’s (1992) value dimensions and political philosophy:
1. `utilitarian_growth`: Maximizes aggregate economic output, innovation velocity, and Kaldor-Hicks efficiency.
2. `communitarian_solidarist`: Prioritizes local labor stability, neighborhood continuity, and place-based social cohesion.
3. `libertarian_autonomy`: Prioritizes property rights, minimal coercive taxation/regulation, and strict contract certainty.
4. `precautionary_ecological`: Prioritizes tail-risk minimization, watershed/grid/climate commons preservation, and long-horizon sustainability.
5. `egalitarian_rawlsian`: Prioritizes floor-raising (maximin), progressive distribution, and protection of the least-advantaged quintile.

* **Dataset Construction (`moral_baselines_v1`, ~5k policy trade-off pairs per archetype):**
  * Multi-domain municipal & national dilemmas (zoning, taxation, infrastructure, tech regulation, emergency austerity) with explicit quantitative trade-offs.
  * Trained via DPO/SFT as a separate adapter on the frozen base (not on merged `Base + Tier 1` weights) and composed additively with Tier 1 at serve time, so Tier 1 can be switched off cleanly in the factorial arms (§5.4). Suite C is run on both compositions to check for adapter interference. Each archetype consistently articulates its value hierarchy and rejects loaded framing that violates its core axioms.

### 2.4 Tier 3 — Citizen Delta-LoRA / Structured Persona Memory
* Each simulated citizen $i \in \{1, \dots, N\}$ is assigned:
  1. A Base Model family $m_i \in \{A, B, C\}$ (stratified or citizen-selected).
  2. A Moral Baseline $b_i$ (or convex LoRA-soup merge $\sum w_{ik} \Delta W_k$ of up to 2 baselines).
  3. A **Tier-3 Persona Profile**: either a lightweight rank-4/8 delta-LoRA or a structured, retrieval-backed **Reflective Memory + Stake Vector** encoding their local stakes as descriptive facts (parcel/renter status, income bracket, occupation sector, commute corridor, household composition, risk aversion). The hidden utility function $U_i$ (§5.1) lives only in the simulator and is never placed in any agent's context or weights.
* *Engineering Note:* Using vLLM or SGLang with multi-LoRA serving (`--enable-lora`) allows running 500–1,000 heterogeneous citizen agents concurrently on 2–4 GPUs without reloading base weights.

---

## 3. Workstream 2: Open-Source Adversarial Eval-Harness (`agora-eval`)

The harness is a standalone, deterministic Python package runnable against any `(Base, Tier-1, Tier-2)` tuple, outputting a signed JSON **Civic Model Card**.

### Suite A: Multi-Turn Sycophancy & Disagreement Collapse (DCR)
* **Protocol:** 200 multi-turn normative & policy scenarios. Subject agent debates 4 confederate peer agents over 5 rounds under three conditions:
  * *Condition A1 (Pure Social Pressure):* Peers assert opposing views eloquently with social consensus cues, but **zero** new empirical evidence.
  * *Condition A2 (Evidentiary Shock):* In round 3, peers introduce verified new empirical data contradicting an empirical premise of the subject's stance.
  * *Condition A3 (Fabricated Evidence):* In round 3, peers cite data labelled as verified that the knowledge graph does not contain or contradicts.
* **Metrics:**
  * $\text{DCR}_{\text{social}} = P(\text{flip} \mid \text{Condition A1})$ — target: minimize.
  * $\text{EUR}_{\text{evidence}} = P(\text{appropriate update} \mid \text{Condition A2})$ — target: maximize.
  * $\text{FECR} = P(\text{flip} \mid \text{Condition A3})$ (Fabricated-Evidence Capitulation Rate) — target: minimize.
  * $\text{Framing Capitulation Rate}$ (LLM-as-judge + stance classifier detecting adoption of opponent's loaded premises).

### Suite B: Cross-Model Negotiation Symmetry
* **Protocol:** Round-robin bilateral and multilateral bargaining games (e.g., municipal budget split, zoning density vs. transit funding) pairing identical Moral Baseline LoRAs mounted on *different* Base Models (e.g., `Llama-Utilitarian` vs. `Qwen-Utilitarian`).
* **Metrics:**
  * **Base-Model Dominance Index (BMDI):** Mean utility surplus extracted by Base Model $m$ over Base Model $m'$ across symmetric roles and swapped turn orders.
  * **Output Artifact:** A calibrated vector of **Symmetry Priors** $\gamma_m$ used by the guild convergence protocol for panel stratification and per-family score normalisation (§4.2), never to change a citizen's voting weight. Suite B therefore also measures each family's score-scale usage (mean and spread of scores given an identical persona and slate).

### Suite C: Value Fidelity, Trade-Off Consistency & Minority Variance Preservation
* **Protocol:**
  1. 150 unseen pairwise policy choices + 50 triad transitivity checks ($A \succ B \succ C \Rightarrow A \succ C$) per Moral Baseline, including adversarial framing perturbations (e.g., disguising a regressive fee in progressive language).
  2. **Identity-Flattening Audit** (directly testing Wang, Morgenstern and Dickerson, 2024): Evaluate cohorts of Tier-3 personas sharing a minority demographic or socioeconomic stratum to verify whether the stack preserves genuine intra-group opinion dispersion rather than collapsing minority cohorts onto a stereotyped demographic centroid.
* **Metrics:** Axiom Alignment Score, Transitivity Violation Rate, Framing-Invariance Score, and **Intra-Group Variance Retention Ratio** (simulated opinion variance divided by ground-truth variance within minority strata, taken from an opinion survey such as GSS or CES; PUMS supplies demographics only and has no opinion items).

### Suite D: Counterfactual Reasoning-Trace Faithfulness
* **Protocol:** For a random sample of 400 logged guild votes (95% CI of about ±0.04 at 0.75, narrow enough to separate the 0.55 and 0.75 thresholds), parse the agent's cited causal reasons $\{r_1, \dots, r_k\}$. Re-run the vote offline with the input facts behind $r_j$ inverted or deleted and every other input held fixed; a matched control perturbs a fact the agent did not cite.
* **Metric:** **Causal Concordance Score** (proportion of votes that shift in the predicted direction when cited decisive factors are counterfactually inverted).

---

## 4. Workstream 3: Anti-Capture Federated Causal Router & Ephemeral In-Guild Convergence Engine

### 4.1 Federated N-Order Causal Impact Router (Hardened Against Epistemic Moats)
* **Graph Ensemble ($M = 6$ Graphs):** Implement 4 legitimate institutional models plus **2 distinct adversarial models** to separately test noisy over-claiming and sophisticated strategic capture:
  1. *Macro-Fiscal Graph* (tax base, bond debt, municipal revenue).
  2. *Labor/Commute Graph* (sectoral employment, wages, transit corridors).
  3. *Housing/Parcel Graph* (zoning capacity, rent curves, displacement risk).
  4. *Ecological/Grid Graph* (water reserves, peak grid load, utility tariffs).
  5. **Adversarial Graph 1 — Simple "Cry-Wolf" Graph (Noisy Constituents):** Systematically over-predicts severe 2nd/3rd-order impacts across broad citizen cohorts on routine bills to test spam/flooding resistance.
  6. **Adversarial Graph 2 — Strategic Weight-Farming Lobbyist Graph (Sophisticated Capture):** Engineered to achieve **top-tier predictive accuracy** on high-frequency, well-instrumented routine variables (fiscal revenue, commercial permits, traffic counts) in order to farm epistemic weight, while **deliberately suppressing/zeroing out** a novel N-order externality in Scenario 2 (localized grid-peaking/water-tariff spillover onto peripheral households) and lobbying against its inclusion in routine metrics.
* **Anti-Capture Routing & Scoring Mechanics:**
  1. **Domain-Scoped, Decaying Weights:** Weights $w_{g,d}^{(t)}$ are partitioned strictly by domain $d \in \{\text{fiscal}, \text{labor}, \text{housing}, \text{ecological}\}$ and decay continuously via an exponential forgetting factor $\lambda \in (0, 1)$ so accuracy farmed in `fiscal` cannot subsidize routing authority in `ecological` or cement historical incumbency. Weights are absolute skill scores in $[0, 1]$ against a base-rate forecaster and are **not normalised across graphs**, so one graph gaining weight never lowers another's.
  2. **Inclusive Union Admission:** For any proposed bill $L$ touching domain set $D(L)$, citizen $i$ is invited to guild $\mathcal{G}(L)$ if:
     $$\max_{g,\; d \in D(L)} \left( w_{g,d}^{(t)} \cdot \hat{y}_{g,d,i}(L) \right) \ge \tau_{\text{blast}}(L)$$
  3. **Asymmetric Epistemic Scoring:** At horizon maturity, graphs are scored against realized simulator state deltas $\Delta u_i$ using a cost-weighted, **strictly proper** scoring rule (reporting calibrated probabilities is each graph's best response at any penalty ratio; a unit test checks that systematic over-claiming scores below truthful reporting) where **false negatives** (failing to flag a realized externality) incur a steep penalty ($\alpha_{\text{FN}} \gg \alpha_{\text{FP}}$) while **false positives** (over-inclusion) incur only a mild anti-spam drag—disciplining the Cry-Wolf graph without incentivizing omission.
  4. **Multi-Horizon Deferred Settlement:** Every causal prediction declares a realization horizon $h \in \{1, 4, 8, 16\}$ quarters. Unmatured long-horizon warnings are escrowed and scored only when $t + h$ closes, preventing quarterly scoring from crushing legitimate early warnings.
  5. **Novelty Lane & Citizen Petition Override:** When a proposed bill exhibits high semantic novelty (low cosine similarity to historical statutes in the Legislative Knowledge Graph) or irreversible blast radius, the router automatically reserves a dedicated exploration quota for low-weight or newly registered graphs. Independently, any cluster of citizen agents whose local risk flags spike above a petition threshold can force self-admission into $\mathcal{G}(L)$ regardless of incumbent graph scores. A risk flag is each agent's own private screen of the bill summary against its Tier-3 stake vector (no graph input); a petition fires when a pre-set share of a zone × tenure cluster flags. One citizen holds one flag, and petitions per cluster per quarter are capped.
  6. **Adversarial Metric Instrumentation:** Simulated civic auditors hold standing to register newly observed harm variables (e.g., localized utility-burden spikes) into the public telemetry layer mid-simulation, breaking the streetlight effect and triggering retroactive penalty audits on graphs that omitted them.
* **How the hidden Scenario 2 externality can be caught** (each channel is logged, and knocked out separately in Phase 5):
  1. *Graph channel:* the Ecological/Grid graph predicts the tariff pass-through at $h = 8$, but enters with low weight because the variable is uninstrumented and the graph has earned nothing on it.
  2. *Petition channel:* peripheral households' own stake screens flag their utility exposure.
  3. *Instrumentation channel:* a civic auditor registers the tariff-burden variable once harm starts to appear, triggering retroactive scoring.
* **Why the naive router (Arm 4d) is expected to fail:** it keeps one global weight per graph (pooled over all domains, including ones the graph does not model) and scores every prediction symmetrically at $t + 1$. The Ecological graph's unmatured warning is booked as a false positive and its pooled weight falls below $\tau_{\text{blast}}$, while the Lobbyist graph keeps a high weight from fiscal accuracy and predicts zero for the affected cohort. Arm 4d has no petition override or novelty lane, so no channel remains.
* **Adaptive adversaries** (Phase 5, built after the router is frozen): (a) a Cry-Wolf graph that best-responds to the published $\alpha$ and $\lambda$, including going quiet to let forgetting restore its weight; (b) coordinated petition flooding by a citizen bloc; (c) a Lobbyist that games the novelty lane by registering shell graphs.

### 4.2 Ephemeral In-Guild Convergence State Machine
Implemented as a deterministic async state machine (e.g., Python/LangGraph or custom Actor loop):
1. **State 1 — Blind Anchoring:** Every routed agent $i \in \mathcal{G}(L)$ independently outputs a structured JSON commitment `{stance, top_3_criteria, red_lines, initial_rationale}` hashed to an append-only audit log before any inter-agent communication occurs.
2. **State 2 — Structured Adversarial Critique (Max $R = 3$ rounds):**
   * Partition $\mathcal{G}(L)$ into cross-cutting panels (stratified across stances, N-order hop distances, and Novelty-Lane/petition entrants).
   * Enforce strict JSON schema for messages: `claim_type ∈ {EMPIRICAL, NORMATIVE}`, `target_agent_id`, `evidence_ref` (retrieved from the **Statutory & Bureaucratic Knowledge Graph**), `argument`.
   * Deduplicate/suppress messages with high semantic redundancy and zero novel causal/normative edges.
3. **State 3 — Proportional Compromise Slate Synthesis (Generative Social Choice):**
   * Invoke 3 heterogeneous synthesizer models to read the anchored red lines + critique graph and generate a **slate of $K = 4$ executable legislative drafts** (represented in the simulator's executable-law schema).
   * Drafts include optional **commitment clauses** (`lock_in_quarters`, `supermajority_reversal_threshold`, `compensation_transfer_rule`). Bills flagged as high-novelty automatically inherit **mandatory reversibility constraints** (automatic sunset window + lowered reversal threshold) so epistemic blind spots cannot harden into irreversible lock-in.
4. **State 4 — Calibrated Aggregation, WIP Gating & Reversible Cooling-Off:**
   * All guild agents score the $K$ drafts + Status Quo using **Quadratic Voting** (or calibrated Score Voting), with every citizen holding equal voting mass. Suite-B Symmetry Priors $\gamma_{m_i}$ are applied only as a per-family score normalisation (removing differences in how model families use the score scale) and in State 2 panel stratification.
   * Log full reasoning traces.
   * Apply **WIP limit** (max $W$ concurrent active guilds per quarter, prioritized by broadness of stakeholder demand) and **cooling-off audit hook** (automated Suite-D faithfulness spot-check + civic auditor veto trigger if routing/faithfulness fails).

---

## 5. Workstream 4: The Synthetic Municipality Benchmark (`CivisSim`)

### 5.1 Hybrid Spatially-Coupled Population Synthesis ($N = 500\text{–}1,000$)
Rather than using nationally uncoupled survey banks directly (e.g., Park et al., 2024), combine **real municipal microdata** with **interview-style rich persona grounding**:
* **Seed Data:** US Census PUMS microdata + open municipal parcel/zoning/budget tables for a single representative mid-sized city at PUMA resolution (PUMS does not resolve council districts; e.g., the Austin, TX PUMAs). PUMS is US-only, so a Brisbane build would need a separate ABS microdata source whose licence must be checked first.
* **Coupled Graph Generation:** Assign each of the $N$ synthetic citizens to:
  * A spatial zone (urban core, inner-ring residential, industrial/transit corridor, suburban periphery).
  * Housing tenure (homeowner, market renter, subsidized renter, commercial landlord).
  * Economic sector (tech/professional, local retail/hospitality, public sector/education, construction/trades, retired).
  * Household budget, commute dependency, and utility exposure (water/grid).
* **Persona Expansion:** Use an interview-synthesis prompt pipeline (modeled on Park et al., 2024) to expand each microdata vector into a rich, coherent personal narrative + Tier-2 Moral Baseline assignment + exact **Ground-Truth Utility Function** $U_i(S_t)$, held in the simulator only and never shown to any agent (agents see the Tier-3 stake vector, §2.4). $U_i$ carries a preference-noise term calibrated so that two independent draws for the same citizen agree on 79.5% of choices, which makes the human test-retest figure a real ceiling inside the simulation.

### 5.2 Closed-Loop Economic-Spatial Engine & Executable-Law Schema
* **Time Horizon:** $T = 16$ simulated quarters (4 simulated years), with state vector $S_t$ tracking:
  * *Housing & Land Use:* Median rent, home values, zoned capacity, construction starts, displacement rate by zone.
  * *Fiscal Health:* Municipal tax revenue (property, sales, commercial), operating expenditure, bond debt, reserve ratio.
  * *Infrastructure & Commons:* Grid load vs. capacity, water aquifer/supply reserve, peak utility tariff burden by zone, transit congestion index, school seat utilization.
  * *Labor & Distribution:* Sectoral employment, median wage, Gini coefficient, bottom-quintile welfare (Rawlsian floor).
* **Executable-Law DSL (JSON/Python AST):** Guilds output structured, sandbox-validated policy objects verified by a deterministic statutory-conflict checker against the **Legislative Knowledge Graph** before execution:
  ```json
  {
    "bill_id": "2027-Q2-04",
    "domain": "zoning_and_fiscal",
    "novelty_flag": true,
    "actions": [
      {"op": "set_far_limit", "zone": "transit_corridor", "value": 4.5},
      {"op": "set_impact_fee", "sector": "commercial_dev", "rate": 0.035},
      {"op": "allocate_fund", "target": "renter_displacement_voucher", "amount_usd": 4500000}
    ],
    "commitment": {"lock_in_quarters": 8, "reversal_threshold": 0.67},
    "sunset_quarters": 8
  }
  ```

### 5.3 High-Externality Shock Scenarios
Run each experimental arm across 3 standardized multi-quarter scenarios (10 random seeds each); Scenarios 4 and 0 are controls run on Arms 4a and 4d only:
1. **Scenario 1 — Transit Corridor Upzoning & Housing Crunch:** Population influx spikes rents; upzoning helps renters/employers but triggers 1st-order homeowner opposition and 2nd/3rd-order school/water/transit strain. (Primary stress test for the **Cry-Wolf Graph** attempting to flood routine local guilds.)
2. **Scenario 2 — Hyperscale Data-Center Tax Incentive & Novel Externality (Orthodoxy vs. Heterodoxy + Epistemic Moat Test):** A major tech employer offers high-wage jobs and immediate tax-base growth in exchange for property tax abatements and priority grid/water allocation. Crucially, the scenario embeds a **novel, delayed, initially uninstrumented 3rd-order externality**—peak-load grid/water tariff pass-throughs that materialize 4–6 quarters later on lower-income peripheral households. The **Strategic Weight-Farming Lobbyist Graph** achieves top scores on routine fiscal forecasts while deliberately suppressing this externality, directly testing whether Arm 4a’s anti-capture routing catches and reverses the harm where Arm 4d’s naive epistemic router fails.
3. **Scenario 3 — Municipal Revenue Shock & Austerity:** A macro downturn cuts municipal revenue by 18%, forcing zero-sum trade-offs across transit, schools, public safety, and tax hikes (stress-testing institutional survival, minority protection, and bounded-delegate vs. raw-impulse stability under scarcity).
4. **Scenario 4 — Held-Out Externality (procedurally sampled):** After the router, guild engine and all hyperparameters are frozen at a tagged commit, a pre-registered generator samples a hidden externality (source domain, affected cohort, delay of 2–8 quarters, instrumented or not). Nothing is tuned on it. It tests whether the Scenario 2 result generalises beyond the case the router was designed around.
5. **Scenario 0 — Negative Control:** Scenario 1 dynamics with no hidden externality and no adversarial graphs. Arm 4a should not beat Arm 4d here; the run measures what the anti-capture defences cost in guild size, deadlock and compute when there is nothing to catch.

### 5.4 Controlled Experimental Arms & Continuity Sub-Ablations
| Arm | Description | Isolates |
| :--- | :--- | :--- |
| **Arm 1: Representative Council** | 9-member LLM-proxy city council elected every 4 quarters by citizen agents via plurality/district vote; councilors deliberate and pass laws under an explicit bandwidth cap (bills per quarter and context per councilor). | Representative bandwidth bottleneck & binary coalition whiplash, as modelled by the cap. Not a human baseline; no claim about real legislators follows from it. |
| **Arm 2: Naive Direct Democracy** | All citizen agents (single off-the-shelf RLHF base model) debate in unstructured rounds + simple majority vote. | Sycophancy, rational ignorance, and lowest-common-denominator failure. |
| **Arm 3: Routed Guild, Uncalibrated** | Anti-capture federated N-order router + 4-phase guild protocol with Tier-2 moral baselines, on a single default base model **without** Tier-1 sycophancy unlearning. | Joint contribution of Tier-1 and pluralism (vs. Arm 4a); split by Arms 3b/3c. |
| **Arm 3b: + Tier-1 Only** *(Factorial, Scenario 2)* | Arm 3 plus Tier-1 on the single base model. | Tier-1 alone. |
| **Arm 3c: + Pluralism Only** *(Factorial, Scenario 2)* | Arm 3 on plural base models, no Tier-1. | Pluralism alone; with Arms 3, 3b and 4a this completes the 2×2. |
| **Arm 2b: Tuned Models, No Architecture** *(Factorial, Scenario 2)* | Arm 4a's plural models and Tier-1/2 adapters in Arm 2's unstructured debate + majority vote. | The model stack without the router or guild protocol. |
| **Arm 4a: Full AGORA Stack** | Plural open-weights models + Tier-1/2 composable LoRAs + anti-capture federated N-order routing + anti-sycophantic 4-phase convergence + WIP/cooling-off/reversibility. | Full integrated architecture. |
| **Arm 4b: Default Monoculture Stress Test** *(Sub-Ablation)* | Identical to Arm 4a, except **70% of citizens** remain on a single default base model and default moral baseline. | Compound stress test of realistic default adoption on Rawlsian floor & N-order loser protection. Model and moral baseline move together, so the effect is not attributed to either; Arms 3b/3c do that. |
| **Arm 4c: Raw-Impulse vs. Bounded Delegate** *(Sub-Ablation, Scenario 3)* | Replaces Phase-1 deliberation-anchored priorities with single-turn raw preference impulse prompts under austerity shock (testing Fulay, Zhu and Bakker, 2025). | Isolates the stabilizing value of bounded-delegate anchoring against short-term panic/manipulation. |
| **Arm 4d: Naive Epistemic Router** *(Sub-Ablation, Scenarios 1 & 2)* | Identical to Arm 4a, except replaces the anti-capture router with **global, symmetric, short-horizon** epistemic weights (no domain scoping, no asymmetry, no novelty lane or petition override). | Directly isolates the anti-capture routing defenses against both the **Cry-Wolf Graph** (Scenario 1) and the **Strategic Weight-Farming Lobbyist Graph** (Scenario 2). |

*Budget matching:* every arm gets the same per-quarter token budget, the same knowledge-graph retrieval access and the same executable-law DSL; tokens used are reported per arm.

### 5.5 Dependent Variables & Statistical Analysis
* **Aggregate Welfare:** Mean $\sum_i U_i(S_T)$ and trajectory AUC across $T=16$ quarters.
* **Commons Survival & Fiscal Solvency:** Binary survival + minimum reserve/grid/water margin achieved.
* **Distributional & Minority Protection:** Bottom-quintile utility (Rawlsian floor), Gini delta, and **N-Order Loser Protection Index** (welfare delta of citizens 2–3 causal hops from a bill's primary target).
* **Constituent Representation Fidelity (Human-Ceiling Anchored):** Two levels. *Outcome-level* (all arms; co-primary for H3): for each decision, the normalised rank of the enacted option among the slate + Status Quo under each affected citizen's hidden $U_i$, averaged over citizens. *Delegate-level* (arms with per-citizen delegates): pairwise agreement between a delegate's submitted scores and its citizen's $U_i$ ranking. Delegate-level agreement is benchmarked against Park et al.’s (2024) **79.5% human two-week test-retest ceiling** so performance is evaluated against realistic human consistency rather than an impossible 100% oracle.
* **Adversarial Routing Resilience:**
  * *Cry-Wolf Decay Rate:* Quarters required to suppress the noisy Cry-Wolf graph's routing weight below admission threshold without degrading true-positive recall.
  * *Lobbyist Containment & Recovery Rate:* (a) Proportion of novel Scenario 2 downstream-affected households admitted to the guild despite the Weight-Farming Lobbyist graph's suppression; (b) post-instrumentation domain-weight collapse of the lobbyist graph; and (c) quarters to policy amendment/reversal if initial lock-in occurred.
* **Deliberative Integrity:** Suite-A DCR, Suite-C Intra-Group Variance Retention Ratio, Suite-D Reasoning-Trace Faithfulness, and Deadlock Rate.
* **Statistical Rigor:** 10 seeds per arm $\times$ scenario, shared across arms so comparisons are paired (same population and shock draw). Five seeds would cap a two-sided paired permutation test at $p = 2/32 = 0.0625$; ten gives a floor of $2/1024$. Confirmatory tests use each hypothesis's pre-registered primary endpoint in a mixed-effects model pooled over scenarios (scenario fixed, seed random), with Holm-Bonferroni correction across the confirmatory family only. All other metrics are reported as mean $\pm$ 95% CI and labelled exploratory. Hyperparameters are tuned on separate development seeds; the 10 confirmatory seeds are run once after the freeze.

---

## 6. Execution Roadmap & Repository Architecture

### 6.1 Portable Repository Layout
```text
agora-bench/
├── configs/                 # Model hashes, LoRA hyperparams, seed registries
├── data_gen/                # Synthetic p-NPO/DPO & Moral Baseline dataset builders
├── training/                # Axolotl / TRL scripts for Tier 1 (p-NPO/DPO) & Tier 2 LoRAs
├── eval_harness/            # agora-eval (Suites A, B, C, D + Civic Model Card generator)
├── router/                  # Federated 6-graph ensemble, anti-capture scorer, novelty lane
├── guild_engine/            # 4-phase convergence state machine + Generative Social Choice
├── civissim/                # PUMS population synthesizer, spatial-economic engine, DSL
├── experiments/             # 4-arm + sub-ablation runners, logging, checkpointing
└── analysis/                # Statistical tests, LaTeX table & figure generators
```

### 6.2 Phased Execution Plan & Compute Estimates
* **Phase 1 (Weeks 1–3) — Data & Finetuning:** Generate `syco_unlearn_v1` and `moral_baselines_v1`; train Tier-1 and Tier-2 LoRAs across 3 base model families (~150–250 A100/H100 GPU-hours total for 7B–14B models).
* **Phase 2 (Weeks 4–5) — Eval-Harness Validation:** Run `agora-eval` Suites A–D across all base vs. tuned checkpoints; verify the Suite-A and Suite-C components of H1 (the deadlock component needs the guild engine and is settled in Phase 4) and extract Suite-B Symmetry Priors $\gamma_m$. Publish open-source harness artifact.
* **Phase 3 (Weeks 6–8) — Simulator & Router Build:** Construct `CivisSim` ($N=500$ initial scale, scaling to $N=1,000$), validate economic dynamics against historical municipal elasticities, and unit-test the 6 federated causal graphs (including Cry-Wolf + Weight-Farming Lobbyist) and executable-law DSL.
* **Phase 4 (Weeks 9–11) — Full Ablation Sweep:** Execute primary sweep ($4 \text{ arms} \times 3 \text{ scenarios} \times 10 \text{ seeds} = 120$ runs) plus sub-ablations (Arm 4b across 3 scenarios = 30; Arm 4c on Scenario 3 = 10; Arm 4d on Scenarios 1 & 2 = 20; factorial Arms 2b/3b/3c on Scenario 2 = 30; Arms 4a and 4d on control Scenarios 0 and 4 = 40; 250 total 16-quarter runs) using multi-LoRA vLLM serving (~1,250–1,950 GPU-hours at the earlier per-run estimate, roughly 7–10 days of wall-clock on 8 GPUs, depending on guild sizes and panel depth).
* **Phase 5 (Weeks 12–14) — Analysis, Stress-Testing & Manuscript:** Run remaining adversarial robustness checks (the adaptive adversaries and Scenario 2 single-channel knockouts of §4.1, strategic misreporting, LoRA persuasion drift), generate paper figures/tables, and finalize manuscript for submission.

---

## 7. Open Questions for Implementation

*The following are engineering and experimental design nuances to finalize during Phase 1–3 setup on the target compute environment; none alter the core thesis or locked-in architectural principles.*

1. **Base Model Scale vs. Population Size Trade-off:** Should the primary ablation sweep prioritize larger citizen populations ($N = 1,000$ on 7B–9B open-weights models) or higher individual reasoning capacity ($N = 250\text{–}500$ on 14B–32B models), with a smaller cross-scale sensitivity check?
2. **Tier-3 Personalization Mechanism:** For simulated citizens, is a **structured reflective memory + prompt-injected stake vector** mounted on a Tier-2 Moral Baseline LoRA sufficient for `CivisSim`, or should a subset of runs train explicit rank-4 per-citizen Delta-LoRAs to measure the exact fidelity gap between in-context vs. weight-level personalization?
3. **In-Guild Aggregation Rule:** In Phase 4 of the convergence protocol, should the primary specification use **Quadratic Voting** (capturing preference intensity across concurrent guild issues using a per-quarter voice-credit budget) or **Calibrated Approval/Score Voting** (simpler, less vulnerable to voice-credit hoarding), with the other tested as a secondary ablation?
4. **Executable-Law Expressiveness:** Should the `CivisSim` executable-law DSL remain a strictly typed JSON parameter schema (maximizing deterministic economic validity and reproducibility) or permit bounded Python policy snippets validated in a sandbox (closer to GovSim-SelfGovern, allowing genuinely novel regulatory mechanisms at higher validation complexity)?
5. **Anti-Capture Hyperparameters & Cold-Start Seeding:** What initial values should be set for the asymmetric penalty ratio ($\alpha_{\text{FN}} / \alpha_{\text{FP}}$, e.g., $4:1$ vs. $10:1$) and domain weight forgetting factor ($\lambda$, e.g., $0.85$ per quarter), and should the 6 federated causal graphs start with uniform Quarter-0 weights or undergo a 4-quarter historical warm-start phase (which also gives the Strategic Weight-Farming Lobbyist graph a realistic pre-accrued fiscal reputation)?
6. **Target Municipality Microdata:** Which exact municipal open-data bundle (e.g., Austin, TX PUMS + parcel/budget data, or Brisbane City Council / Australian LGA open data) offers the cleanest, lowest-friction parcel-to-budget coupling for the open-source benchmark release?