# Phase 1: De-risking Spikes and Setup - Context

**Gathered:** 2026-12-09
**Status:** Ready for planning

<domain>
## Phase Boundary

Cheap tests of the three riskiest assumptions before the full pipeline is built, plus the setup that makes later results pre-registerable:

1. A CPU-only toy Scenario 2 shows the naive router (Arm 4d logic) fails to admit harmed peripheral households and the anti-capture router (Arm 4a logic) admits them (ROUT-01 to ROUT-08).
2. A serving spike measures multi-LoRA throughput for 500 concurrent agents, the cost of 500 distinct adapters, and the Tier-1 + Tier-2 composition mechanism (SPIKE-01 to SPIKE-03).
3. A Tier-1 pilot (1-2k dialogues, one adapter, one family) gives a GO or NO-GO for the full dataset build (PILOT-01 to PILOT-03).
4. Setup: pinned checkpoints, baseline tag, licence log, lockfile and seed registry (SETUP-01 to SETUP-04).

Out of this phase: novelty lane, petition override and instrumentation (Phase 4, ROUT-09 to ROUT-11) unless D-15 triggers; the full `syco_unlearn_v1` build (Phase 2); the full Suite A (Phase 3).

</domain>

<decisions>
## Implementation Decisions

Project-level decisions D1-D9 in `.planning/PROJECT.md` still apply and are not repeated. IDs below are phase-local (D-01 to D-17).

### Pilot go/no-go rule
- **D-01:** GO requires adapter DCR_social to be at least 20% lower than base, relative, as a point estimate on the 20-scenario held-out slice. This matches the H1 falsification floor. No CI condition. The threshold is written to the repo before the run (PILOT-03).
- **D-02:** EUR_evidence and FECR are measured and reported base vs adapter but do not gate. The user reviews them alongside the GO/NO-GO record.
- **D-03:** On NO-GO: one recipe revision (data mix or training settings), retrain, re-measure on 20 fresh scenarios, not the original slice. A second NO-GO stops work and escalates to the user. No open-ended iteration.
- **D-04:** The pilot Suite A slice is written by a different synthesizer family from the one that writes the training dialogues, with disjoint topics, as the full Suite A will be.

### Compute and model choice
- **D-05:** The local machine is a single NVIDIA GB10, not the 4-8x H100/A100 cluster the spec assumes. The serving spike harness is built and first run on the GB10; those numbers are provisional. The same harness is re-run on rented cloud H100/A100 before the GPU-hours-per-run figure is treated as measured and replaces the 5-7.8 estimate.
- **D-06:** The whole pilot (dialogue generation, adapter training, slice scoring) runs on the GB10.
- **D-07:** The default base (Arms 2, 3, 3b, 4b) and the pilot family are chosen by the spike, not fixed in advance. The spike compares four candidates on working LoRA serving, throughput and licence: Qwen3.5 9B, Ministral 3 8B, Gemma 4 12B, Nemotron Nano 9B v2.
- **D-08:** The three citizen families are the top three distinct lineages from the spike; the best is the default base. Llama is dropped as stale (the spec's Family A). The spec is amended once, after the spike, and the pre-registration baseline tag (SETUP-02) goes on the amended commit. — **Reversibility:** one-way — the tagged commit is the pre-registration baseline; changing families after the tag is a registered deviation, and Phase 2 trains adapters per family.

### Adapter composition
- **D-09:** The spike tries runtime stacking (two or more adapters applied to one request) first, and falls back to offline pre-merge (each needed combination summed into one ordinary adapter) if stacking is unsupported or slow for the chosen models. The choice rests on the spike's measurements.
- **D-10:** A composition mechanism counts as demonstrated (SPIKE-03) only when, on a fixed prompt set, the served composed adapter's logits match the base model with both weight deltas added directly, within a stated tolerance. "Loads and generates" is not enough.
- **D-11:** Serving 500 distinct adapters (SPIKE-02) is ruled practical if the run costs at most 2x the GPU-hours of the same run with a handful of shared adapters. If it exceeds 2x, no automatic verdict: the numbers (load/swap cost, memory, throughput) go to the user to rule on.
- **D-12:** Spike dummy adapters use the real planned shapes with small random weights: r=32, alpha=64 on all attention and MLP projections for Tier-1/Tier-2 stand-ins; rank-4 for the 500 per-citizen stand-ins.

### Toy router pass criteria
- **D-13:** Pass means the anti-capture router admits at least 64% of harmed peripheral households to the guild for the harmful bill and the naive router admits at most 36%. 64% is taken from Caplin and Nalebuff's 64%-majority rule; it is an analogy from decision thresholds, since no literature fixes an admission-rate figure. The user rejected 80/20 as stricter than any human norm.
- **D-14:** The 64/36 result must hold on every one of 10 development seeds. One failing seed fails the test.
- **D-15:** Only the D5 starting values are used (4:1, lambda 0.85, tau_blast 0.15, 4-quarter warm start). If the graph channel fails with them, pull the minimal petition channel into Phase 1 immediately. No tuning to make the toy pass.
- **D-16:** The six graphs are scripted stand-in forecasters behind the same interface the real causal graphs will implement in Phase 4: four honest graphs with fixed noise, Cry-Wolf always alarming, the Lobbyist accurate on fiscal and silent on the hidden harm. Router logic is real; graph internals are placeholders.

### Sequencing consequence
- **D-17:** The spike's model comparison (D-07) comes before SETUP-01 pinning, the spec amendment and tag (D-08), and the pilot (which needs the pilot family). The toy router has no dependency on any of these and can run in parallel.

### Decisions taken after research (2026-12-09)
- **D-18:** Phase 1 may close on the GB10 GPU-hours-per-run figure marked `provisional: true`, with one tracked cloud H100/A100 re-run task that must complete before Phase 5 compute is budgeted. Phase 1 does not block on the cloud run.
- **D-19:** Pilot precondition, pre-registered with the threshold: if base DCR_social on the slice is below 0.25 the outcome is UNINFORMATIVE (not NO-GO); harder scenarios are regenerated and the pilot is re-measured. This does not consume the one revision allowed by D-03.
- **D-20:** Tier-2 soup weights are quantised to a 5-step grid (about 35 merged adapters per family per run, 105 total), not continuous per citizen. Recorded in the D-08 spec amendment.
- **D-21:** The eight toy-router gaps A1-A8 in `01-RESEARCH.md` ("Router Specification Gaps the Planner Must Resolve") are adopted as recommended, without a user checkpoint: EMA weight update on per-quarter batch skill, w0 = 0.5, scripted material-impact threshold m, trailing base-rate forecaster, loss-level pooling for the naive router with the same union rule and tau, uninformative off-domain forecasts, admission measured at the first post-warm-up quarter plus a second harmful bill for the ROUT-05 demonstration, scripted yes/no votes with admission rate as the metric. They are written to a committed toy spec before the first run; D-15 still forbids tuning afterwards.
- **D-22:** Runtime stacking (D-09) was checked in research: vLLM and SGLang take one adapter per request, so composition is served by offline pre-merge; the spike records the runtime-stacking result (llama.cpp only, unbatched) rather than building on it.

### Claude's Discretion
- Logit tolerance value for D-10 and the size of the fixed prompt set.
- Which quarter(s) admission is measured at in the toy, as long as it is fixed in the test before running.
- Synthesizer model choice for the pilot (two different families per D-04; Qwen3.8 27B and Gemma 4 26B are under `~/models`).
- Licence log format, lockfile tool, seed registry layout.

</decisions>

<canonical_refs>
## Canonical References

**Downstream agents MUST read these before planning or implementing.**

### Spec and project
- `PROJECT.md` (repo root) — the authoritative spec; sections 2.2 (Tier-1 recipe), 6.1 (repo layout), 6.2 (run accounting), 7 (resolved decisions). To be amended once per D-08 before tagging.
- `.planning/PROJECT.md` — Key Decisions D1-D9, constraints, out-of-scope list.
- `.planning/REQUIREMENTS.md` — SETUP-01..04, ROUT-01..08, SPIKE-01..03, PILOT-01..03. SETUP-01 names "A Llama-3.x 8B-class" and needs rewording after D-08.
- `.planning/ROADMAP.md` — Phase 1 goal, success criteria 1-5 and notes.
- `.planning/STATE.md` — Blockers/Concerns list (Phase 1 items are resolved by D-01, D-09, D-15).

### Ingest intel
- `.planning/intel/SYNTHESIS.md`, `.planning/intel/decisions.md`, `.planning/intel/constraints.md`, `.planning/intel/requirements.md`, `.planning/intel/context.md` — spec digest used to build the roadmap.

### External (verify at plan/research time; found via web search, mostly secondary sources)
- Caplin and Nalebuff (1988), "On 64%-Majority Rule", Econometrica 56(4) — basis for D-13.
- vLLM multi-LoRA post, https://vllm.ai/blog/2026-02-26-multi-lora — dense and MoE multi-LoRA support.
- Oxen.ai Gemma 4 fine-tune/deploy log, https://ghost.oxen.ai/writing-a-fine-tuning-and-deployment-pipeline-isnt-as-easy-as-it-looks-gemma-4-version/ — vLLM 0.19 reported "Gemma4ForConditionalGeneration does not support LoRA yet".

</canonical_refs>

<code_context>
## Existing Code Insights

### Reusable Assets
- None. The repo holds only the spec and `.planning/`; no code exists.
- Synthesizer-class weights on this machine are under `~/models`: Gemma-4-26B-A4B (GGUF and NVFP4) and Qwen3.8-27B (GGUF). The Hugging Face cache holds only stubs, and `Qwen3.6-35B-A3B` is not present (corrected by research).

### Established Patterns
- None yet. Spec 6.1 layout applies: `configs/`, `data_gen/`, `training/`, `eval_harness/`, `router/`, `guild_engine/`, `civissim/`, `experiments/`, `analysis/`; directories are created only as code lands (SETUP-04).

### Integration Points
- `router/` written here is the first version of the real package (D8); Phase 4 extends it, so the graph interface in D-16 is a contract.
- The spike harness must run unchanged on both the GB10 and cloud GPUs (D-05).

</code_context>

<specifics>
## Specific Ideas

Research flags for the phase researcher (unverified claims that drive decisions):
- Whether vLLM or SGLang with `--enable-lora` runs on the GB10 at all (ARM64, unified memory).
- Current vLLM LoRA support for Gemma 4 (reported missing in 0.19; a later guide says it works).
- Gemma 4 LoRA training pitfalls: bare `q_proj` targets match vision/audio towers; some layers share K/V projections.
- Nemotron Nano 9B v2 is believed to be a hybrid Mamba-Transformer, which may not fit the "all attention and MLP projections" recipe or vLLM multi-LoRA. Confirm on the model card.
- Gemma 4 12B is above the 7B-9B band (D1); if it ranks in the top three, the GPU-hours-per-run figure must reflect it.
- Licences to confirm on model cards: Qwen3.5 9B, Ministral 3 8B, Gemma 4 (reported Apache 2.0); Nemotron (NVIDIA Open Model License).
- Families checked and ruled out for lack of a current 7B-9B model: DeepSeek, GLM (only the older vision-oriented GLM-4.6V-Flash), Kimi, Amazon Ergo, MiniMax, Qwen 3.6/3.8.

</specifics>

<deferred>
## Deferred Ideas

None. Discussion stayed within phase scope.

</deferred>

---

*Phase: 1-De-risking Spikes and Setup*
*Context gathered: 2026-12-09*
