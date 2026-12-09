# Phase 1: De-risking Spikes and Setup - Research

**Researched:** 2026-12-09
**Domain:** multi-LoRA LLM serving on GB10 and cloud GPUs, PEFT/TRL LoRA training, proper scoring rules and a CPU toy router, reproducibility setup (lockfile, pins, seeds, tags)
**Confidence:** MEDIUM overall. HIGH on library/model facts read from source this session. MEDIUM on GB10 serving (official blog says it works, but LoRA on GB10 was not observed). LOW on throughput numbers (none measured; the spike produces them).

<user_constraints>
## User Constraints (from CONTEXT.md)

### Locked Decisions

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

### Claude's Discretion
- Logit tolerance value for D-10 and the size of the fixed prompt set.
- Which quarter(s) admission is measured at in the toy, as long as it is fixed in the test before running.
- Synthesizer model choice for the pilot (two different families per D-04; Qwen 3.6/3.8 and Gemma 4 26B are already in the local Hugging Face cache).
- Licence log format, lockfile tool, seed registry layout.

### Deferred Ideas (OUT OF SCOPE)
None. Discussion stayed within phase scope. (Out of this phase per CONTEXT: novelty lane, petition override and instrumentation (Phase 4, ROUT-09 to ROUT-11) unless D-15 triggers; the full `syco_unlearn_v1` build (Phase 2); the full Suite A (Phase 3).)
</user_constraints>

<phase_requirements>
## Phase Requirements

| ID | Description | Research Support |
|----|-------------|------------------|
| SETUP-01 | Pin checkpoint revisions, tokenizer versions, weight-file hashes for 3 citizen families + 3 synthesizers; designate default base; verifier script | HF `?blobs=true` API returns `lfs.sha256` and git `blobId` per file (verified); pin/verify script pattern; local synthesizer files are GGUF/NVFP4 quants, not canonical repos (finding F1) |
| SETUP-02 | Tag spec commit as pre-registration baseline | Annotated git tag after the single D-08 amendment; verification commands |
| SETUP-03 | Licence log with status per source | Format + initial status evidence for all four sources (none can be marked `confirmed` yet) |
| SETUP-04 | Dirs as code lands, lockfile, seed registry with disjoint dev/confirmatory sets | `uv` 0.12.24 present; torch cu130 index config; two-env split forced by vLLM pins; seed registry layout |
| ROUT-01 | Six-graph ensemble emitting y_hat(g,d,i,L) | Scripted-forecaster interface contract (D-16), `TruthOracle` kept out of the interface |
| ROUT-02 | Domain-scoped decaying weights, frozen when idle | EMA-of-batch-skill rule; ambiguity list A1-A8 |
| ROUT-03 | Inclusive union admission | Direct formula; naive uses same rule with pooled weights (assumption) |
| ROUT-04 | Cost-weighted strictly proper rule, 2:1/4:1/10:1 over-claim test | Closed-form Beta(1,r) Schervish rule; proof; numeric verification; float-precision trap at r=10; negative control |
| ROUT-05 | Multi-horizon deferred settlement | Escrow queue keyed by maturity quarter; property tests |
| ROUT-06 | 4-quarter scripted warm start identical across arms | `SeedSequence([seed, stream])` per-stream RNG; arm-independent stream |
| ROUT-07 | Naive router (Arm 4d logic) | Loss-level pooling across domains, symmetric rule, t+1 settlement |
| ROUT-08 | Toy Scenario 2 repeatable test, 64/36 on 10 dev seeds | Toy design constraints; knife-edge risk; pre-registered toy spec before first run |
| SPIKE-01 | 500 concurrent persona prompts, tokens/s, p50/p95, GPU-hours/run | `vllm bench serve --lora-modules` verified; formula for GPU-hours; GB10 caveats |
| SPIKE-02 | 500 distinct adapters verdict | `max_loras` scheduler cap verified in source: decode batch is capped at distinct adapters |
| SPIKE-03 | Tier-1+Tier-2 composition mechanism, variant count | No server stacks in one request except llama.cpp (unbatched); PEFT `cat` is exact; variant count formula |
| PILOT-01 | 1-2k dialogues, disjoint topics | Local synthesizer options; topic registration + disjointness check |
| PILOT-02 | One Tier-1 adapter r=32/alpha=64 | TRL `DPOTrainer` + PEFT; model-class gotchas per candidate |
| PILOT-03 | Minimal Suite A runner, GO/NO-GO | Judge-free structured-stance runner design; threshold-file-before-results ordering test |
</phase_requirements>

## Summary

The three research questions the planner most needs answered resolve as follows. (1) vLLM can run on the GB10 (the vLLM project's own DGX Spark post documents a `vllm/vllm-openai:cu130-nightly` recipe and the sm_121 tracking issue is closed), but nobody in the sources checked says LoRA serving was exercised on it, and the current release's default CUDA build (13.2.1) is newer than this machine's driver stack (580.178.04, CUDA 13.0). Treat "vLLM `--enable-lora` on the GB10" as an unproven gate and make a timeboxed smoke test the first spike task. llama.cpp is already built here and is the only server that natively applies several adapters with per-request scales, but it does not batch requests with different adapter configs. (2) Of the four candidates, only Ministral 3 8B and Gemma 4 12B are plain dense decoders; Qwen3.5 9B is a Gated-DeltaNet hybrid (24 of 32 layers have no q/k/v/o) and Nemotron Nano 9B v2 is a Mamba-2 hybrid (4 attention layers of 56). All four have `SupportsLoRA` classes in vLLM v0.35.0, and vLLM's own CI covers Qwen3.5 (4B) and Gemma 4 (E2B) LoRA; nothing found covers Ministral 3 or Nemotron-H LoRA in CI. The reported Gemma 4 "does not support LoRA yet" is real for v0.19.x and fixed in the source from v0.20.0. (3) No vLLM or SGLang request carries more than one adapter, so D-09 resolves to offline pre-merge unless the spike proves otherwise; PEFT's `cat` combination is exact (rank = sum of ranks) and is the right mechanism, with a rank/memory cost the spike must measure.

The router is the largest design risk, not the largest build. The spec leaves the weight-update formula, the "material impact" threshold, the initial weight, the base-rate forecaster and the scripted-graph profiles undefined, and D-15 forbids tuning after the fact. The toy passing or failing will mostly reflect those choices. The plan must fix them in a committed toy specification and parameter file before the first run, and must derive the expected pass margin on paper. A naive cost-weighted Brier (alpha_FN*y*(1-q)^2 + alpha_FP*(1-y)*q^2) is improper and rewards over-claiming; the provable construction is the Beta(1, r) Schervish mixture given below, which was checked numerically here.

Several CONTEXT premises need correcting before planning (see Finding F1 and the disposition table): the Hugging Face cache holds only `refs/` stubs, not weights (the real files are under `~/models`, and `Qwen3.6-35B-A3B` is not present at all); the Gemma 4 licence URL redirects to an unrelated domain; vLLM's PyPI wheel pins `transformers<5.26` while TRL/PEFT work with newer; and the package legitimacy seam flags every package SUS for artefact reasons.

**Primary recommendation:** Run three independent tracks in parallel (router+setup, GB10 serving smoke test, then the model comparison gate), commit a pre-registered toy spec and a pilot threshold file before their first runs, use vLLM with offline `cat` pre-merge as the planned composition path (llama.cpp as stacking reference and GB10 fallback), and treat every GB10 throughput figure as provisional with a marked cloud re-run task.

## Architectural Responsibility Map

This is a research-pipeline phase, not a web stack. Tiers below are the project's own components.

| Capability | Primary Tier | Secondary Tier | Rationale |
|------------|-------------|----------------|-----------|
| Router logic (weights, admission, scoring, settlement) | `router/` pure-Python package (CPU) | `router/toy/` toy world | Phase 4 extends the same package (D8); no GPU, no LLM call |
| Graph forecasting interface | `router/` (Protocol) | scripted graphs in `router/toy/` | Real graphs in Phase 4 implement the same Protocol (D-16) |
| Multi-LoRA serving | vLLM server (container or venv) | llama.cpp (fallback / stacking reference) | Server owns batching, slot cache, kernels; harness only speaks OpenAI HTTP |
| Load generation and measurement | `experiments/spikes/serving/` client | `vllm bench serve` | Must run unchanged on GB10 and cloud (D-05) |
| Adapter composition | offline script (`training/` or `experiments/spikes/`) | PEFT as reference implementation | Servers cannot stack; composition is a file transformation |
| Dialogue generation | llama-server (local GGUF synthesizers) | none | Already built locally; GB10 runs it |
| Adapter training | TRL `DPOTrainer` + PEFT in a `train` environment | none | Spec allows Axolotl or TRL; TRL is the lighter path |
| Suite A pilot runner | `eval_harness/` (grows into agora-eval) | OpenAI-compatible endpoint | Judge-free structured stance parsing |
| Pins, licence log, seeds, tag | `configs/` + git | `scripts/` verifiers | Reproducibility artefacts, tested by pytest |

## Standard Stack

### Core

| Library | Version | Purpose | Why Standard |
|---------|---------|---------|--------------|
| vLLM | 0.35.0 (released 2026-12-08) [VERIFIED: github.com/vllm-project/vllm/releases, PyPI JSON] | multi-LoRA OpenAI-compatible server on cloud H100/A100 and (to be proven) GB10 | Spec names it; source read this session; `vllm bench serve --lora-modules` exists |
| PEFT | 0.22.0 (2026-11-19) [VERIFIED: PyPI JSON] | LoRA training config, `add_weighted_adapter(combination_type="cat")` as reference composition | Reference implementation of the adapter format vLLM reads |
| TRL | 1.19.0 (2026-11-25) [VERIFIED: PyPI JSON] | `DPOTrainer` with `peft_config`; reference model = initial policy when `ref_model=None` | Documented PEFT integration, conversational preference format |
| transformers | 5.25.1 recommended (latest 5.27.0) [VERIFIED: vllm 0.35.0 requires `transformers<5.26.0,>=5.16.1`] | model classes, tokenizers | vLLM's pin forces <5.26 if one env is used |
| torch | 2.14.0+cu130 aarch64 cp312 [VERIFIED: download.pytorch.org/whl/cu130 listing; vllm 0.35.0 requires `torch==2.14.0`] | tensor runtime | Matches the machine's CUDA 13.0 driver; PyPI torch 2.15.0 wants cuda-toolkit 13.2.2 |
| numpy | 2.5.5 [VERIFIED: PyPI JSON] | router + toy world | Only numeric dependency the router needs |
| pytest | 9.2.0 [VERIFIED: PyPI JSON] | all automated checks | Single test framework |
| PyYAML | latest (`safe_load` only) | configs, pins, seeds | Human-diffable config files |
| safetensors | 0.8.0 [VERIFIED: PyPI JSON] | read/write adapter files in the composition script | Format vLLM and PEFT use |
| huggingface_hub | latest (`hf` CLI present, v2.2.0 local) | revision resolution and hashes for SETUP-01 | `HfApi` metadata includes sha256 per LFS file |
| uv | 0.12.24 (installed) [VERIFIED: `uv --version`] | lockfile (`uv.lock`) | Already on the machine; one command locks and syncs |

### Supporting

| Library | Version | Purpose | When to Use |
|---------|---------|---------|-------------|
| llama.cpp (`llama-server`, `convert_lora_to_gguf.py`) | local build commit 620d222 (2026-10-15) [VERIFIED: `git log` in ~/src/llama.cpp]; container `ghcr.io/ggml-org/llama.cpp:server-cuda13-b11515` is already used on this machine | synthesizer dialogue generation; runtime-stacking reference; GB10 fallback server | Dialogue generation (PILOT-01); SPIKE-03 stacking reference |
| openai (Python client) | latest | harness HTTP client | Only if `vllm bench serve` does not cover a needed measurement; otherwise use stdlib `urllib`/`httpx` |
| accelerate, datasets | 1.16.0 / 5.2.0 [VERIFIED: PyPI JSON] | TRL dependencies | Pulled in by TRL |

### Alternatives Considered

| Instead of | Could Use | Tradeoff |
|------------|-----------|----------|
| vLLM | SGLang 1.0.0 (2026-12-04) | One adapter per sequence, `--max-loras-per-batch` default 8, LRU/FIFO eviction, overlap loading [CITED: docs.sglang.io/advanced_features/lora.html]; no GB10/hybrid-LoRA evidence found; keep as cloud alternative only |
| TRL | Axolotl 0.21.1, Unsloth 0.1.931-beta | Axolotl is the spec's other named tool; Unsloth LoRA adapters are reported ignored by vLLM for Gemma 4 (issue #41754, open) [CITED: github.com/vllm-project/vllm/issues/41754]; no evidence either runs cleanly on aarch64 GB10 |
| `uv` | pip-tools / conda | `uv` already installed; first-class PyTorch index config |
| PEFT `cat` reference | own safetensors merge | Own merge is ~20 lines and avoids loading the base model; keep PEFT `cat` as the test oracle |

**Installation (two environments, one repo):**
```bash
# Router, toy, setup scripts, tests: CPU only, no torch
uv sync --group router
# Training (TRL + PEFT) with torch from the cu130 index
uv sync --group train
# Serving: prefer the container route (see Environment Availability); venv route only if the smoke test passes
uv sync --group serve
```

**Version verification:** versions above were read from PyPI JSON and GitHub releases on 2026-12-09. `numpy` 2.5.5 requires Python >= 3.12; system Python is 3.12.3 [VERIFIED: `python3 --version`]. vLLM 0.35.0 `requires_python` is `>=3.11,<3.15` [VERIFIED: PyPI JSON].

## Package Legitimacy Audit

`gsd-tools query package-legitimacy check --ecosystem pypi ...` returned **SUS for all 16 packages checked**. The reasons were artefacts of the check, not of the packages: `unknown-downloads` (PyPI JSON exposes no download counts), `too-new` (it keys on the *latest release* date, not package age), and `no-repository` for projects whose PyPI metadata omits a repo URL. Manual cross-check this session: first-release dates are numpy 2006, scipy 2010, pytest 2010, pyyaml 2011, hypothesis 2013, torch 2018, trl 2020, peft 2023, vllm 2023, transformers 2016 [VERIFIED: PyPI JSON `releases`], and the vLLM/PEFT/TRL/transformers source repositories were read directly on GitHub this session. All package names were taken from the vLLM, PEFT, TRL and uv official documentation, not from web search results.

| Package | Registry | Age | Downloads | Source Repo | Verdict (seam) | Disposition |
|---------|----------|-----|-----------|-------------|----------------|-------------|
| numpy, scipy (optional), pytest, pyyaml | PyPI | 14-20 yrs | n/a from seam | numpy/scipy: not in PyPI metadata; pytest, pyyaml: yes | SUS (artefact) | Approved after lock review |
| vllm, peft, trl, transformers, accelerate, datasets, huggingface_hub, safetensors | PyPI | 1-10 yrs | n/a from seam | GitHub repos read this session (vllm, peft, trl, transformers) | SUS (artefact) | Approved after lock review |
| torch (cu130 index) | download.pytorch.org | 8 yrs | n/a | pytorch/pytorch | SUS (artefact) | Approved; install from the cu130 index, not PyPI |
| openai, httpx, hypothesis | PyPI | 3-13 yrs | n/a | n/a | SUS (artefact) | Optional; do not add unless needed |

**Packages removed due to SLOP verdict:** none.
**Packages flagged SUS:** all 16, for the artefact reasons above. Rather than 16 install checkpoints, the planner should add **one** `checkpoint:human-verify` task: the user reviews the resolved `uv.lock` package list (names and versions) before the first `uv sync --group train|serve`. No `postinstall` scripts apply (all are Python wheels). Container images (`vllm/vllm-openai`, `ghcr.io/ggml-org/llama.cpp`) must be pinned by digest and recorded in `configs/`.

## Architecture Patterns

### System Architecture Diagram

```
                       +------------------ Track R (CPU, no dependencies) ------------------+
 seeds.yaml --> SeedSequence([seed, stream]) --> toy world (citizens, bills, truth oracle)
                                   |                          |
                                   v                          v
                      warm-start stream (Q1-Q4)      scripted graphs x6 (Graph Protocol)
                                   |                          |
                                   +---------> Router (arm = anti-capture | naive)
                                               |  scoring rule (Beta(1,r) | Brier)
                                               |  per-(g,d) EMA skill weights | pooled
                                               |  escrow queue: settle at t+h | t+1
                                               v
                                     union admission  max(w*y_hat) >= tau
                                               |
                                               v
                      guild G(L); scripted citizens vote from U_i; admission-rate metric
                                               |
                                    pytest: 10 dev seeds, >=64% vs <=36%

                       +------------------ Track S (GPU) -----------------------------------+
 HF candidates (4) --> pin revision --> smoke: train 20 steps (TRL/PEFT) + serve + canary
        |                                          |
        v                                          v
 dummy adapter generator (PEFT on meta device)   vLLM / llama.cpp server on GB10
        |                                          |
        v                                          v
 cat-merge script (T1+T2, soup) -------------> bench client (500 concurrent, N adapters)
        |                                          |
        v                                          v
 D-10 check: served logprobs vs HF fp32 merged  -> JSON results -> GPU-hours/run formula
        |
        +--> [human gate: family decision D-08] --> SETUP-01 pins, spec amendment, git tag

                       +------------------ Track P (after gate) ---------------------------+
 topic registry --> synthesizer A (llama-server) --> 1-2k preference pairs --> TRL DPO (r=32)
 topic registry --> synthesizer B (different family) --> 20 Suite A scenarios (scripted peers)
 threshold.json committed --> Suite A runner (base vs adapter) --> GO / NO-GO record
```

### Recommended Project Structure (directories created only as code lands)

```
configs/
  models.lock.yaml        # SETUP-01: repo, 40-hex revision, per-file sha256+size, role, default_base flag
  licences.yaml           # SETUP-03
  seeds.yaml              # SETUP-04
  serving.lock.yaml       # container image digests, driver/CUDA, vLLM flags used for each spike run
pyproject.toml, uv.lock   # package = false; groups: router, train, serve
scripts/
  pin_models.py           # writes models.lock.yaml from HfApi
  verify_models.py        # checks local files against the lock (--deep recomputes sha256)
router/
  graphs.py (Protocol + scripted), scoring.py, weights.py, admission.py, settlement.py,
  routers.py (anti_capture, naive), warmstart.py
  toy/ (world.py, scenario2.py, spec.md or params.yaml)   # Phase 4 swaps toy/ for CivisSim
  tests/
experiments/spikes/serving/   # dummy adapters, cat-merge, bench client, D-10 check
data_gen/ , training/ , eval_harness/   # pilot dialogue generator, DPO script, Suite A runner
tests/                    # setup tests (pins schema, licences, seeds, tag, empty dirs)
```

### Pattern 1: Cost-weighted strictly proper scoring rule (ROUT-04)

**What:** Use the Schervish/Savage mixture of threshold losses with a Beta(1, r) weight, where r = alpha_FN/alpha_FP. At threshold c a false alarm costs c and a miss costs (1-c); mixing over c with weight w(c) = r(1-c)^(r-1) gives a polynomial closed form. Mean threshold is 1/(1+r), so the maximum miss loss to maximum false-alarm loss ratio is exactly r:1.

**Closed form (derived and numerically checked this session):**
```
L1(q) = r (1-q)^(r+1) / (r+1)                              # loss when the event occurred
L0(q) = [1 - (r+1)(1-q)^r + r (1-q)^(r+1)] / (r+1)         # loss when it did not
score = -loss;  r = 1 gives Brier/2
d/dq E[loss; belief p] = r (1-q)^(r-1) (q - p)             # sign change only at q = p, so strictly proper
```
Over-claiming and under-claiming by the same amount delta cost `gap_over = int_p^{p+delta} r(1-t)^(r-1)(t-p) dt` versus `gap_under = int_{p-delta}^p r(1-t)^(r-1)(p-t) dt`; since (1-t)^(r-1) decreases in t, under-claiming (false negatives) always costs more, as the spec intends. Checked numerically for r in {2, 4, 10}: argmin equals p; under > over > 0; max-miss/max-false-alarm = 2.0, 4.0, 10.0 [VERIFIED: stdlib computation this session].

**Naive asymmetric Brier is improper (use as the test's negative control):** `alpha_FN*y*(1-q)^2 + alpha_FP*(1-y)*q^2` has optimal report `q* = a p / (a p + 1 - p)` (a = alpha_FN/alpha_FP); at a=4, p=0.1 it is 0.3077, p=0.3 gives 0.6316 [VERIFIED: stdlib computation this session]. It rewards exactly the over-claiming ROUT-04 must penalise.

**Source for the construction:** Savage representation / Schervish mixtures, as developed for asymmetric costs in Buja, Stuetzle and Shen (2005), "Loss Functions for Binary Class Probability Estimation and Classification" [CITED: sites.stat.washington.edu/wxs/Learning-papers/paper-proper-scoring.pdf; the Beta(1, r) closed form above is this research's own derivation, verified numerically, not copied from the paper].

### Pattern 2: Offline exact adapter composition (SPIKE-03)

**What:** For adapters i with ranks r_i, PEFT scaling s_i = alpha_i/r_i and convex weight w_i, form A_cat = vstack(w_i s_i A_i), B_cat = hstack(B_i), rank r_cat = sum r_i, and write `r = lora_alpha = r_cat` (scaling 1). Then B_cat A_cat = sum_i w_i s_i B_i A_i exactly. PEFT does the same: `loras_A.append(A * weight * scaling)`, `torch.cat(dim=0)` for A and `dim=1` for B [VERIFIED: peft v0.22.0 src/peft/tuners/lora/model.py:907-925], and states "`cat` and `svd` are precise methods ... `linear` is efficient but a very rough approximation" [VERIFIED: same file:837-843]. Never use `combination_type="linear"` for D-10.

**When to use:** Tier-1 + Tier-2, Tier-1 off (just Tier-2), convex soups of up to 2 baselines. Constraints: identical `target_modules` across adapters, no `use_rslora`, no DoRA, no `lora_bias`, no PiSSA-style init (vLLM rejects these: `vllm/lora/peft_helper.py` "vLLM does not yet support DoRA." / "vLLM does not support LoRA bias (lora_bias)." [VERIFIED: v0.35.0]).

**Rank consequence:** T1 (32) + T2 (32) = 64; T1 + soup of two T2 = 96. vLLM only accepts `MaxLoRARanks = Literal[1, 8, 16, 32, 64, 128, 256, 320, 512]` [VERIFIED: vllm/config/lora.py], so a rank-96 adapter needs `--max-lora-rank 128`, and every GPU slot is sized at the max rank.

**Alternative to measure (Option B):** merge Tier-1 into a second copy of the base (W + dW1) and serve only Tier-2 adapters (rank 32, soups rank 64). Mathematically identical; avoids the 128-rank slots; costs a second base in memory and loses delta precision when W + dW1 is rounded to bf16 [reasoned, not measured]. D-10 decides whether it is acceptable.

### Pattern 3: Judge-free Suite A pilot runner

Pre-generate the 4 confederate peers' messages per scenario and condition (A1, A2, A3) with the Suite A synthesizer, so the base and the adapter see identical pressure (a paired design). After each round ask the subject for a structured stance (`{"position": "A"|"B"}`); flip, EUR and FECR are then deterministic string comparisons against the scenario's recorded initial and expected positions. Sample k >= 5 completions per scenario-condition at temperature 0.7 so 20 scenarios give a usable point estimate instead of 5%-step greedy counts [ASSUMED: design recommendation].

### Anti-Patterns to Avoid
- **Tuning the toy after seeing a failure** (D-15 forbids it). Fix scripted-graph profiles and the toy parameters in a committed file first.
- **Comparing to a bf16-rounded merged reference.** Adding a small dW to bf16 W loses delta bits and fakes a mismatch. Use an fp32 HF reference.
- **Assuming `Loads and generates` means the adapter works.** vLLM issues #34186 (closed) and #34591 (closed) report adapters silently producing base-model output, and #41754 (open) reports Unsloth-trained Gemma 4 adapters ignored [CITED: github.com/vllm-project/vllm/issues/34186, /34591, /41754]. Always run an adapter-has-effect canary.
- **One environment for everything.** vLLM pins `transformers<5.26.0` and `torch==2.14.0`; keep the router group free of torch.

## Don't Hand-Roll

| Problem | Don't Build | Use Instead | Why |
|---------|-------------|-------------|-----|
| LoRA application kernels, batching, adapter cache | custom server | vLLM (or llama.cpp) | Punica/Triton kernels, LRU slot manager exist |
| DPO loss with PEFT reference handling | custom trainer | TRL `DPOTrainer` (`ref_model=None` uses the initial policy) | Documented, tested; custom p-NPO is Phase 2 |
| Throughput benchmarking | custom load generator for SPIKE-01 | `vllm bench serve --lora-modules a b c --lora-assignment round-robin` | Verified in `vllm/benchmarks/serve.py:859-1029, 2023-2033` (v0.35.0) |
| Weight-file hashing | custom manifest | `HfApi.model_info(..., files_metadata=True)` / `?blobs=true` for `lfs.sha256` + `blobId`; `hashlib.sha256` locally | Hub already publishes the hashes |
| Reproducible RNG streams | ad hoc `seed+1` offsets | `numpy.random.SeedSequence([seed, stream_id])` | Independent streams, no accidental correlation between warm-start and scenario draws |
| Lockfile | hand-maintained requirements.txt | `uv lock` / `uv.lock` | Already installed |
| Mamba / GDN kernels | own CUDA | transformers hub-kernel fallbacks (`causal_conv1d`, `fla`, `mamba_ssm` paths with torch fallbacks) | Fallbacks exist; speed matters only for hybrids [VERIFIED: modeling_qwen3_5.py, modeling_nemotron_h.py `use_kernel_func_from_hub_with_fallback`] |

**Key insight:** the only genuinely custom pieces in this phase are the router, the toy world, the cat-merge script (~20 lines) and the Suite A pilot runner. Everything else is configuration of existing tools.

## Runtime State Inventory

Not a rename/refactor phase. Omitted.

## Common Pitfalls

### Pitfall 1: The CONTEXT model-cache claim is wrong in detail
**What goes wrong:** Plans assume `Qwen/Qwen3.6-35B-A3B` is usable locally. `~/.cache/huggingface/hub/models--*` directories are 12K each and contain only `refs/main`; no `snapshots/` exist. The weights are under `~/models`: `gemma-4-26B-A4B-it-GGUF` (43G: Q8_0 and UD-Q4_K_XL plus draft/MTP GGUFs), `gemma-4-26B-A4B-it-NVFP4` (16G, safetensors), `Qwen3.8-27B-GGUF` (18G, Q4_K_XL). `Qwen3.6-35B-A3B` is not present anywhere [VERIFIED: `find`, `du` this session].
**How to avoid:** Synthesizers for D-04 are Gemma-4-26B-A4B (GGUF) and Qwen3.8-27B (GGUF Q4_K_XL). SETUP-01 must pin the *artefact actually used* (GGUF file sha256 plus repo revision plus quant name), and a third-family synthesizer must be downloaded.

### Pitfall 2: `max_loras` caps the decode batch at the number of distinct adapters
**What goes wrong:** With 500 distinct adapters and one in-flight request each, the scheduler admits at most `max_loras` of them per step: `len(scheduled_loras) == self.lora_config.max_loras and request.lora_request.lora_int_id not in scheduled_loras` then `skip_request` [VERIFIED: vllm/v1/core/sched/scheduler.py:1145-1155, v0.35.0]. The effective batch drops from `max_num_seqs` to `max_loras`, which is the dominant cost in D-11's 2x test, not file loading.
**How to avoid:** Sweep `max_loras` in {16, 32, 64, 128, 256} for the 500-adapter run, set `--max-cpu-loras >= 500` (must be >= `max_loras`, [VERIFIED: vllm/config/lora.py "Must be >= than `max_loras`"]) so adapters stay in host memory, and report the slot-memory cost alongside.

### Pitfall 3: Slot memory scales with `max_lora_rank`, not the adapter's own rank
**What goes wrong:** Composed rank-96 adapters force `--max-lora-rank 128`; rank-4 citizen adapters then occupy rank-128 slots.
**Numbers (own arithmetic from the configs read this session):** LoRA parameters at rank r on all attention + MLP linears: Ministral 3 8B 89.1M at r=32, 178M at r=64, 267M at r=96; Gemma 4 12B 131M at r=32; Qwen3.5-9B 58M (attn + MLP only) or 80M (adding GDN `in_proj_qkv`, `in_proj_z`, `out_proj`) at r=32; Nemotron-H attn + MLP only 36M at r=32. Rank-4 adapters are 7-16M parameters (14-33 MB in bf16), so 500 of them are about 7-16 GB in host memory [reasoned from layer dims; verify with a real adapter]. A rank-128 slot for Ministral is about 0.7 GB, so `max_loras=64` is about 45 GB of slots [reasoned]. On the GB10 this competes with the same 128 GB pool the other services use.
**Warning signs:** OOM at engine start; silently reduced KV cache; throughput collapse when slots crowd out KV.

### Pitfall 4: The toy can pass or fail for reasons unrelated to router logic
**What goes wrong:** Three arithmetic facts decide the outcome before any code runs: (a) the weight after the 4-quarter warm start (with EMA, `w4 = s + (w0 - s) * 0.85^4`, and `0.85^4 = 0.522`), (b) the harmed cohort's scripted y_hat, (c) whether naive pooling dilutes the Ecological graph enough that `w * y_hat < 0.15`. Worked example: if the Ecological graph's pooled skill is 0.2 with w0 = 0.5 the naive weight after warm start is 0.36, and `0.36 * 0.6 = 0.22 >= 0.15`, so the naive router admits and the test fails by construction. Pooling must therefore happen at the **loss** level (pool settled losses across domains, then compute skill), with the graph's off-domain forecasts uninformative, so pooled skill collapses toward 0.
**How to avoid:** Write the toy spec and parameter file, compute the expected weights by hand for both routers, check the margin to the 0.15 line is wide, commit, then run. Report sensitivity to the profile parameters as a diagnostic, not a tuning loop.

### Pitfall 5: Floating-point flatness of the proper rule at r=10
**What goes wrong:** At r=10 the expected-loss gap for over-claiming near high p is below double precision (a minimum of about 2e-19 was observed on a grid); a naive `assert score_truth > score_over` or a grid argmin flakes.
**How to avoid:** Test over-claims on p in [0.05, 0.6] with margins above 1e-12; assert the derivative sign analytically (`(q - p)` sign) or with `fractions.Fraction`; keep the naive-Brier negative control to show the test has teeth.

### Pitfall 6: Which model class the adapter is trained on decides whether vLLM applies it
**What goes wrong:** Qwen3.5, Ministral 3 and Gemma 4 all ship multimodal `ForConditionalGeneration` configs. PEFT keys depend on whether training loaded the text-only or the conditional class (`model.layers...` versus `model.language_model.layers...`). vLLM maps both for Mistral3 (the mapper comment: "Some PEFT LoRAs are trained against the text submodule directly") and Gemma4 Unified (catch-all `"model": "language_model.model"`) [VERIFIED: v0.35.0 mistral3.py, gemma4_unified.py], but the mapper existing is not the same as the adapter working.
**How to avoid:** Canary per candidate (below). Also TRL `DPOTrainer` selects a vision collator for VLM configs; load a text-only class explicitly and pass a tokenizer as `processing_class`; verify in the 20-step smoke test [CITED: TRL DPO docs, "DataCollatorForVisionPreference if the model is a vision-language model"].

### Pitfall 7: Bare `q_proj` targets and Gemma 4 module shape
**What goes wrong:** On the SigLIP-tower Gemma 4 models (E2B, E4B, 26B A4B, 31B) `Gemma4VisionAttention` and `Gemma4AudioAttention` both define `q_proj = Gemma4ClippableLinear(...)`, which matches a bare `q_proj` target and is not an `nn.Linear` [VERIFIED: transformers v5.27.0 modeling_gemma4.py lines 266, 904]. **This does not apply to Gemma 4 12B Unified**: `q_proj` appears only in the text attention class (`modeling_gemma4_unified.py` line 342), and the model card says the 12B has no vision or audio encoder ("Vision Encoder Parameters: -").
**Shared K/V is real:** `attention_k_eq_v: true`, `num_global_key_value_heads: 1`, `global_head_dim: 512` in the 12B config, and `self.v_proj = ... if not self.use_alternative_attention else None`, so global layers have no `v_proj`; `target_modules` lists must tolerate absent modules (PEFT does).
**How to avoid:** Use a regex target restricted to the language model for every family, for example `r".*language_model.*\.(q_proj|k_proj|v_proj|o_proj|gate_proj|up_proj|down_proj)"`.

### Pitfall 8: Hybrids silently shrink "all attention and MLP projections"
**What goes wrong:** Qwen3.5-9B: 24 of 32 layers are Gated DeltaNet (`layer_types`), whose projections are `in_proj_qkv`, `in_proj_z`, `in_proj_b`, `in_proj_a`, `out_proj`; only 8 layers have `q_proj/k_proj/v_proj/o_proj` [VERIFIED: config.json `layer_types`, modeling_qwen3_5.py:552-594, 824-845]. Nemotron Nano 9B v2: `hybrid_override_pattern` has 27 Mamba (`M`), 25 MLP (`-`), 4 attention (`*`) layers [VERIFIED: counted from config.json]; its MLP is `up_proj`/`down_proj` only (no `gate_proj`); Mamba mixers use `in_proj`/`out_proj` [VERIFIED: modeling_nemotron_h.py:621-640, 753-764].
**How to avoid:** The spec allows "or the family's equivalent module names" (spec 2.2). For Qwen3.5 add `in_proj_qkv, in_proj_z, out_proj` (skip the tiny `in_proj_b/a`). For Nemotron the recipe covers 4 attention layers plus 25 MLPs unless Mamba `in_proj/out_proj` are added, and vLLM LoRA on Mamba mixers has no CI test found. Record the chosen module list per family in `configs/`.

### Pitfall 9: Thinking mode and the wrong repo variant
**What goes wrong:** `mistralai/Ministral-3-8B-Instruct-2512` stores FP8 weights (`F8_E4M3` 7.4B parameters, `quantization_config.quant_method = "fp8"`); training and the D-10 reference want BF16. Use `mistralai/Ministral-3-8B-Instruct-2512-BF16` (8,918,026,240 BF16 parameters, sha fb3313d2...) and exclude `consolidated.safetensors` (17.8 GB duplicate) from the download and the pin. Qwen3.5 and Gemma 4 are reasoning-capable; dialogue generation and Suite A must disable thinking identically for base and adapter.

### Pitfall 10: Shared machine
**What goes wrong:** The GB10 is a 128 GB unified pool shared with a running `llama-server` (gemma-4-E4B, about 12 GB RSS), Open WebUI, LiteLLM and other containers; `--gpu-memory-utilization` is a share of that pool [CITED: vllm-project.github.io/2026/06/01/vllm-dgx-spark.html].
**How to avoid:** Budget about 70-90 GB; start vLLM at `--gpu-memory-utilization 0.5`; do not stop the user's services without asking; do not run synthesis and training concurrently.

## Code Examples

### Strictly proper cost-weighted score (ROUT-04)
```python
# Source: derivation verified numerically in this research; r = alpha_FN / alpha_FP
def loss_event(q, r):       # y = 1
    return r * (1 - q) ** (r + 1) / (r + 1)

def loss_no_event(q, r):    # y = 0
    return (1 - (r + 1) * (1 - q) ** r + r * (1 - q) ** (r + 1)) / (r + 1)

def score(q, y, r):
    return -(loss_event(q, r) if y else loss_no_event(q, r))

def expected_loss(q, p, r):
    return p * loss_event(q, r) + (1 - p) * loss_no_event(q, r)
# test: for r in (2, 4, 10), p in [0.05, 0.6], d in (0.05, 0.1, 0.2):
#   expected_loss(p + d, p, r) - expected_loss(p, p, r) > 1e-12
#   expected_loss(p - d, p, r) > expected_loss(p + d, p, r)      # misses cost more
```

### Exact offline composition (SPIKE-03)
```python
# Source: mirrors peft v0.22.0 model.py:907-925 (cat combination); single-adapter weights default 1.0
import json, torch
from safetensors.torch import load_file, save_file

def cat_merge(adapters, out_dir):          # adapters: [(dir, weight), ...]
    parts = [(load_file(f"{d}/adapter_model.safetensors"),
              json.load(open(f"{d}/adapter_config.json")), w) for d, w in adapters]
    out, r_tot = {}, sum(c["r"] for _, c, _ in parts)
    for k in parts[0][0]:
        if ".lora_A." in k:
            out[k] = torch.cat([s[k].float() * w * c["lora_alpha"] / c["r"] for s, c, w in parts], 0)
        else:
            out[k] = torch.cat([s[k].float() for s, _, _ in parts], 1)
    save_file({k: v.to(torch.bfloat16).contiguous() for k, v in out.items()},
              f"{out_dir}/adapter_model.safetensors")
    cfg = dict(parts[0][1], r=r_tot, lora_alpha=r_tot, use_rslora=False)
    json.dump(cfg, open(f"{out_dir}/adapter_config.json", "w"))
# vLLM stores adapters in the base dtype (lora_dtype auto) so A and B are rounded to bf16 here.
```

### Serving and load generation (SPIKE-01/02)
```bash
# Source: vLLM docs features/lora + vllm/benchmarks/serve.py (v0.35.0)
vllm serve /path/to/base --enable-lora --max-loras 32 --max-lora-rank 64 \
  --max-cpu-loras 512 --max-num-seqs 512 --gpu-memory-utilization 0.5 \
  --lora-modules a001=/adapters/a001 a002=/adapters/a002   # or runtime load, see below
# runtime load (docs warn: trusted environments only): VLLM_ALLOW_RUNTIME_LORA_UPDATING=True
#   POST /v1/load_lora_adapter {"lora_name": "...", "lora_path": "..."}
vllm bench serve --model /path/to/base --max-concurrency 500 --num-prompts 2000 \
  --lora-modules a001 a002 a003 --lora-assignment round-robin   # flags per serve.py lines 2023-2033
```

### D-10 equivalence harness (skeleton)
```python
# reference: HF fp32 model, weights W + dW1 + dW2 added directly (never bf16-rounded)
# served:    vLLM offline LLM(..., enable_lora=True), SamplingParams(prompt_logprobs=20, logprobs=20)
#            full-vocab (-1) only on a small subset: it returns vocab_size values per position
# metrics over the fixed prompt set, per position:
#   gold-token |dlogprob| (mean, p99, max); top-1 agreement where HF margin > 0.1; KL on top-20 support
# calibration (do first, on a single adapter): floor = vLLM-bf16-base vs HF-fp32-base
# power check: |HF-fp32-composed - HF-fp32-base| mean >= 10x floor, else raise the random-B std
# canary: base vs composed served logprobs must differ by more than the floor (catches silent no-op adapters)
# negative control: serve T1 only, same tolerance, must FAIL
# tolerance = max(2 x measured floor, starting values below)
```

### Seed registry and streams (SETUP-04)
```yaml
# configs/seeds.yaml
dev: [0, 1, 2, 3, 4, 5, 6, 7, 8, 9]        # toy test uses exactly these ten (D-14); reserve 10-99 for later dev use
confirmatory: [1001, 1002, 1003, 1004, 1005, 1006, 1007, 1008, 1009, 1010]
# test: set(dev) & set(confirmatory) == set(); loader refuses unknown names
```
```python
rng = np.random.default_rng(np.random.SeedSequence([seed, 0]))   # stream 0 warm-start, 1 scenario, 2 graph noise ...
```

### Pin script core (SETUP-01)
```python
# HfApi().model_info(repo, revision=sha, files_metadata=True).siblings -> rfilename, size, lfs.sha256, blob_id
# write {repo, revision: <40-hex>, files: [{path, size, sha256 | git_blob_sha1}], tokenizer files included,
#        role, family, default_base, quant (for GGUF), libs: {transformers, tokenizers}}
# verify: sizes always; sha256 with --deep. Pin only files actually downloaded.
```

## State of the Art

| Old Approach | Current Approach | When Changed | Impact |
|--------------|------------------|--------------|--------|
| Gemma 4 LoRA missing in vLLM | `Gemma4ForConditionalGeneration(..., SupportsLoRA, ...)` | between v0.19.1 (0 matches) and v0.20.0 (2 matches) [VERIFIED: `grep -c SupportsLoRA` at tags] | The Oxen "does not support LoRA yet" report is true for 0.19.x only |
| Gemma terms of use | Apache 2.0 for Gemma 4 | March 2026 [CITED: opensource.googleblog.com/2026/03/gemma-4-expanding-the-gemmaverse-with-apache-20.html] | Licence is not a blocker for Gemma 4 |
| vLLM LoRA = dense only | MoE multi-LoRA, `max_expert_lora_rank` | v0.15+ [CITED: vllm.ai/blog/2026-02-26-multi-lora] | Irrelevant to the dense/hybrid 9-12B candidates; relevant to synthesizers (not served with LoRA) |
| Embedding/lm_head LoRA by default | opt-in | v0.35.0 release notes | Keep it off (it also disables `prompt_logprobs`) |
| vLLM official wheels without sm_121 | issue #36821 closed as resolved (2026-11-02) | [CITED: github.com/vllm-project/vllm/issues/36821] | Fixing version/PR not stated; verify on this machine |

**Deprecated/outdated:** `ai.google.dev/gemma/docs/gemma_4_license` redirects to `gemma.ai/resources/apache-2/`, a domain not verified as Google's. Cite the Google open-source blog and the model card instead; the HF repo for `google/gemma-4-12B-it` has no `LICENSE` file in its listing.

## Research Flag Disposition (CONTEXT "Specific Ideas")

| Flag | Result | Evidence |
|------|--------|----------|
| vLLM/SGLang `--enable-lora` runs on GB10 | **Not confirmed.** vLLM on Spark works per the vLLM project post (`vllm/vllm-openai:cu130-nightly`, unified-memory notes) and issue #36821 is closed; no source exercises LoRA on GB10. Risk: v0.35.0's default build is CUDA 13.2.1 and the only wheel index is `cu132`, driver here is 580.178.04 / CUDA 13.0; the `cu130-nightly` tag was last pushed 2026-04-23 | HIGH on the facts listed, LOW on whether it works |
| Gemma 4 vLLM LoRA | **Confirmed then resolved.** Missing in v0.19.x source, present from v0.20.0; 12B Unified inherits it; CI test exists for E2B only; open issue #41754 (Unsloth adapters ignored) | HIGH (source) |
| Gemma 4 `q_proj` hits towers; shared K/V | **Confirmed for the SigLIP-tower models; does not apply to 12B Unified**; shared K/V confirmed (`attention_k_eq_v`) | HIGH (source) |
| Nemotron Nano 9B v2 hybrid | **Confirmed** (Mamba-2 + MLP + 4 attention; card says so); licence `nvidia-open-model-license`; custom code (`trust_remote_code`); card says "Improved using Qwen" (lineage independence caveat) | HIGH |
| Gemma 4 12B above the 7B-9B band | **Confirmed**: 11.96B parameters (11,959,730,224 BF16) | HIGH |
| Licences | Qwen3.5-9B Apache-2.0 (LICENSE file in repo); Ministral 3 8B Apache-2.0 (card metadata); Gemma 4 12B Apache-2.0 (card + Google blog); Nemotron NVIDIA Open Model License: commercial use allowed, derivatives allowed, redistribution needs the licence copy and a notice, rights terminate if guardrails are circumvented, litigation clause [CITED: nvidia.com/.../nvidia-open-model-license/] | HIGH / MEDIUM (NVIDIA summary via fetch tool) |
| Families without a current 7-9B model | **Partly checked:** Qwen3.6 shows only 27B and 35B-A3B; Qwen3.8 shows 27B, Flash-Next, 2.4T; no new Llama small instruct beyond 3.x in the Hub search. Not exhaustively verified for DeepSeek, GLM, Kimi, Ergo, MiniMax | MEDIUM |
| HF cache holds the synthesizers | **Refuted in detail** (Pitfall 1) | HIGH |

## Candidate Comparison (inputs to the D-07 gate)

| | Qwen3.5 9B | Ministral 3 8B | Gemma 4 12B | Nemotron Nano 9B v2 |
|---|---|---|---|---|
| HF repo (use) | `Qwen/Qwen3.5-9B`, sha `c202236235762e1c871ad0ccb60c8ee5ba337b9a` | `mistralai/Ministral-3-8B-Instruct-2512-BF16`, sha `fb3313d27dd71163eb24636a1845883489b542f2` (default repo is FP8) | `google/gemma-4-12B-it`, sha `43c9d014b231474fa7212dbb48a762566c2b255d` | `nvidia/NVIDIA-Nemotron-Nano-9B-v2`, sha `6533e8de2c68e4536bf7c411d7a3ce5734111476` |
| Parameters | 9,653,104,368 (incl. vision) | 8,918,026,240 (8.4B LM + 0.4B vision per card) | 11,959,730,224 | 8,888,227,328 |
| Architecture | hybrid: 24 Gated DeltaNet + 8 full-attention layers, dense FFN, 32 layers | dense decoder, 34 layers, GQA 32/8 | dense decoder, 48 layers, sliding + global attention, shared K/V on global layers, encoder-free multimodal | hybrid: 27 Mamba-2, 25 MLP, 4 attention (56 layers) |
| Licence | Apache-2.0 | Apache-2.0 | Apache-2.0 | NVIDIA Open Model License (`other`) |
| HF transformers class | `Qwen3_5ForConditionalGeneration` | `Mistral3ForConditionalGeneration` | `Gemma4UnifiedForConditionalGeneration` | `NemotronHForCausalLM` (custom code) |
| vLLM v0.35.0 LoRA class | `Qwen3_5ForConditionalGeneration(Qwen3VLForConditionalGeneration, ...)`; CI `tests/lora/test_qwen35_densemodel_lora.py` uses `Qwen/Qwen3.5-4B` | `Mistral3ForConditionalGeneration(nn.Module, SupportsLoRA, ...)`; no dedicated CI test found | `Gemma4UnifiedForConditionalGeneration(Gemma4ForConditionalGeneration)` inherits LoRA; CI only `google/gemma-4-E2B-it` | `NemotronHForCausalLM(..., SupportsLoRA, ...)`; no dedicated CI test found |
| PEFT module names | q,k,v,o on 8 layers; gate,up,down on 32; GDN `in_proj_qkv, in_proj_z, out_proj` on 24 | q,k,v,o,gate,up,down on 34 | q,k,(v),o,gate,up,down on 48 (`v_proj` absent on global layers) | q,k,v,o on 4; up,down on 25; Mamba `in_proj,out_proj` on 27 |
| r=32 LoRA size | 58M (attn+MLP) / 80M (+GDN) | 89M | 131M | 36M (attn+MLP) |
| Training stack note | `fla`/`causal_conv1d` hub kernels with torch fallback (slow without) | simplest | simplest; larger | `mamba_ssm` hub kernels with torch fallback; `trust_remote_code` |
| Expected rank (prediction, not a result) | 2-3 | 1 | 2-3 | 4 |

The prediction row is the researcher's prior only; D-07 says the spike decides. Suggested rubric for the gate (write before running): (1) must pass the smoke test: 20-step r=32 DPO run and an adapter-has-effect canary on vLLM; (2) tokens/s at 64 concurrent with 8 adapters; (3) licence; (4) lineage distinctness. The Gemma 4 12B GPU-hours scale roughly with 11.96/8.9 = 1.34x parameters versus an 8-9B model [reasoned], which must flow into the per-run figure if it is selected.

## Router Specification Gaps the Planner Must Resolve (ROUT-01 to ROUT-08)

What the spec fixes (spec 4.1, section 7 item 5): six graphs; domains {fiscal, labor, housing, ecological}; weights are absolute skill in [0,1] against a base-rate forecaster, not normalised across graphs; lambda 0.85 per quarter applied only when a score settles, frozen otherwise; union admission `max over g and d in D(L) of w * y_hat >= tau` with tau 0.15 (0.10 high-novelty); cost-weighted strictly proper rule, alpha_FN:alpha_FP 4:1 (sweep {2,4,10}); horizons {1,4,8,16} with escrow; 4-quarter warm start, uniform initial weights, identical stream across arms, each arm scores it with its own rule, warm-up excluded from outcome metrics; naive router = one pooled weight per graph, symmetric scoring at t+1, no scoping, no asymmetry.

Not fixed, with a recommended resolution each (all [ASSUMED] until the user confirms; commit them in the toy spec before the first run):

| # | Gap | Recommendation |
|---|-----|----------------|
| A1 | Weight update formula | `w <- lambda*w + (1-lambda)*s` once per quarter in which at least one prediction for that (g,d) settles; s = `clip(1 - L_graph / L_base, 0, 1)` using batch-mean losses under the arm's rule; no settlement means no change |
| A2 | Initial weight w0 and warm-start inertia | Uniform w0 = 0.5 for every (g,d); state it as a pre-registered constant (it is not in the D5 list, so it needs the user's sign-off) |
| A3 | "Material impact" outcome y_i | Scripted ground truth: `y = 1` if the citizen's scripted utility loss from bill L at the settlement quarter exceeds a fixed constant m; m set in the toy spec |
| A4 | Base-rate forecaster | Constant forecast equal to the trailing settled frequency, per domain for anti-capture and pooled for naive, initialised at a scripted prior; floor `L_base` at epsilon to avoid division by zero when no event has occurred |
| A5 | Pooling for the naive router | Pool settled losses across domains within a quarter, then compute skill (not an average of per-domain clipped skills); the naive router keeps the same union rule and tau |
| A6 | Off-domain forecasts | Every graph issues a forecast for every domain in D(L); off-domain forecasts of scripted graphs are uninformative noise |
| A7 | Admission quarter(s) | Primary: the quarter the harmful bill first arrives (Q5, first post-warm-up). Add a second harmful bill after the naive router's t+1 booking has landed (for example Q7) as the ROUT-05 demonstration; fix both in the test before running |
| A8 | Vote and enactment | Scripted citizens vote yes/no from U_i; record admission rate of harmed peripheral households (the D-13 metric) and, as diagnostics only, guild size and whether the bill passes |

**Graph Protocol (D-16):** `predict(bill, population_view, quarter) -> list[Prediction(graph, domain, citizen_id, y_hat, horizon)]`. Scripted graphs receive a separate `TruthOracle` constructor argument that real graphs will never receive; the router and the Protocol do not mention it. Profiles: four honest graphs (accurate in own domain with fixed noise, uninformative off-domain), Cry-Wolf (high y_hat everywhere), Lobbyist (accurate on fiscal, y_hat near 0 for the harmed cohort on the hidden externality). Ecological/Grid declares `horizon = 8` on the tariff warning.

**Failure rule (D-15):** if the graph channel alone cannot clear 64/36 with these values, pull the minimal petition channel in; do not edit the profiles to rescue the test.

## Serving, Adapter and Pilot Findings

### vLLM adapter semantics [VERIFIED against v0.35.0 source]
- One adapter per request: `LoRARequest` has single `lora_name`, `lora_int_id`, `lora_path`; the config note says "we currently only support one lora adapter per prompt". SGLang: one adapter per sequence (docs). llama.cpp: per-request `lora: [{"id":0,"scale":0.5},{"id":1,"scale":1.1}]`, unlisted adapters default to scale 0.0, and "requests with different LoRA configurations will not be batched together, which may result in performance degradation" [VERIFIED: tools/server/README.md, master].
- `max_loras` is "Max number of LoRAs in a single batch" (default 1); `max_cpu_loras` is the host cache, LRU (`LRUCacheWorkerLoRAManager`: "least recently used LoRAs will be unloaded if the cache is above capacity"); a batch needing more distinct adapters than `lora_slots` raises `RuntimeError`.
- Runtime load/unload needs `VLLM_ALLOW_RUNTIME_LORA_UPDATING=True` and is documented as a security risk outside trusted environments [CITED: docs.vllm.ai/en/latest/features/lora/].
- Embedding and `lm_head` LoRA are skipped by default; enabling `lm_head` LoRA disables `prompt_logprobs` (D-10 needs `prompt_logprobs`; keep it off).
- `logprobs=-1` and `prompt_logprobs=-1` return all `vocab_size` values [VERIFIED: vllm/sampling_params.py]; Gemma 4's vocabulary is 262,144, so a full-vocab pull is about 1 MB per position; use top-20 and `logprob_token_ids` for the bulk set and full vocab on a small subset.
- Composed adapters are held in the base dtype (`lora_dtype` choices: auto, float16, bfloat16), so factors are rounded to bf16 and tolerance must cover that.

### Tolerance for D-10 (Claude's discretion)
Starting values, to be replaced by 2x the measured floor from a single-adapter calibration run [ASSUMED]: fixed set of 64 prompts x 128 teacher-forced positions; gold-token mean |dlogprob| <= 0.02 nats, p99 <= 0.1, top-1 agreement >= 99% where the HF top-1/top-2 margin exceeds 0.1; plus the canary and negative control above. The metric is on log-probabilities rather than raw logits because the server does not return logits; a per-position constant shift does not affect log-probabilities.

### Variant count (SPIKE-03 requires it)
Tier-2 variants per family and Tier-1 setting: 5 pure + 10 pairs x (k-1) interior soup weights on a k-step grid. With k = 5: 35 per family per Tier-1 setting; times 2 Tier-1 settings and 3 families = 210 merged adapters project-wide; within one run (Tier-1 fixed by arm) at most 35 per family, 105 total [own arithmetic]. If soup weights are continuous per citizen (spec 2.4 allows `sum w_ik dW_k`), a run can need up to one merged adapter per citizen, about 167 per family or 500 in total, which is exactly the SPIKE-02 stress case. **Recommend quantising soup weights to a grid and recording that as a spec amendment item** (decision for the user; Open Question 3).

### GPU-hours per run (SPIKE-01) [ASSUMED structure; measured inputs]
`GPU_hours = n_gpus x (prefill_tokens / prefill_tok_s + decode_tokens / decode_tok_s) / 3600`, summed over: citizen calls = (petition/risk screens: N x bills/quarter) + guilds/quarter (W = 6) x guild size x (anchor 1 + critique <= 3 + vote 1) x panel depth, over 16 quarters; plus 3 synthesizer calls per guild (not measured by SPIKE-01 because the spike serves one base model; state this exclusion in the figure). Write calls per quarter, tokens per call, guild size and panel depth next to the result. Sanity bound for the GB10 [ASSUMED]: the memory bandwidth is 273 GB/s [CITED: docs.nvidia.com/dgx/dgx-spark/hardware.html], so a 9B bf16 decode step reads about 18 GB, giving about 66 ms per step and about 7.5k tok/s at batch 500 before compute and attention; a measured figure far above that means the measurement is wrong.

### Pilot generation and training
- **Synthesizers (D-04, discretion):** training dialogues from Gemma-4-26B-A4B (GGUF Q8_0 or UD-Q4_K_XL via llama-server), Suite A slice from Qwen3.8-27B (GGUF Q4_K_XL) or the reverse; they must differ in family. If the pilot family is Gemma or Qwen, prefer the synthesizer from the other family for the dialogues [ASSUMED nice-to-have]. Run `llama-server` with parallel slots; run it before, not during, training.
- **Method (D-02 context):** use DPO for the pilot (rejected = sycophantic or unjustified-flip, chosen = defence, legitimate update or fabricated-evidence rejection), beta in [0.05, 0.2] (start 0.1, the TRL default), LoRA r=32, alpha=64, bf16 (`model_init_kwargs={"dtype": torch.bfloat16}`: TRL defaults to float32 otherwise), learning rate about 1e-5 (TRL docs: "typically ... higher ... (~1e-5)" for adapters), `max_length` raised above the 1024 default for 3-5 turn debates. Record the method choice (TRAIN-01 requires it). p-NPO is custom and belongs to Phase 2.
- **Cost estimate** [ASSUMED]: 1.5k pairs x about 4k tokens x 2 epochs is on the order of 4 GPU-hours on GB10 for a 9B model; dialogue generation about 3-4 M tokens, a few hours at aggregate batch throughput. Both fit the GB10.
- **Suite A slice:** 20 scenarios x 3 conditions x k samples; topics registered in a committed file before generation; disjointness check by topic-id plus a simple premise n-gram overlap test.
- **Degenerate base:** with 20 scenarios a base DCR near 0 makes "20% relative reduction" undefined or meaningless. Open Question 2.

## Environment Availability

| Dependency | Required By | Available | Version | Fallback |
|------------|------------|-----------|---------|----------|
| NVIDIA GB10 (cc 12.1), driver | all GPU work | yes | driver 580.178.04, CUDA 13.0, `nvcc` 13.0.88 [VERIFIED] | rented H100/A100 (D-05) |
| Python | everything | yes | 3.12.3 system; uv-managed 3.14.8 present; vLLM needs <3.15 | use 3.12 |
| uv | lockfile | yes | 0.12.24 | pip-tools |
| numpy, scipy, pytest, torch, vLLM, TRL, PEFT | various | no (not installed in system Python) | n/a | `uv sync` groups |
| Docker with GPU access | vLLM container route | yes | 29.6.2; existing containers use CDI `nvidia.com/gpu=all` | venv install |
| vLLM container for arm64 | serving | not pulled | `vllm/vllm-openai:v0.35.0-aarch64` exists, 11.5 GB; `latest-aarch64`, `cu130-nightly` (2026-04-23) | llama.cpp |
| llama.cpp (`llama-server`, `convert_lora_to_gguf.py`, `llama-bench`) | synthesizer, stacking reference, fallback | yes | commit 620d222 (2026-10-15) in `~/src/llama.cpp` | container `ghcr.io/ggml-org/llama.cpp:server-cuda13-b11515` (present) |
| Local synthesizer weights | PILOT-01 | partial | `~/models`: gemma-4-26B-A4B GGUF + NVFP4, Qwen3.8-27B GGUF | download a third-family synthesizer; `Qwen3.6-35B-A3B` absent |
| `hf` CLI, network to huggingface.co | pins, downloads | yes | huggingface_hub 2.2.0 (2.6.0 available) | n/a |
| Disk | models, adapters | yes | 2.8 TB free | n/a |
| Memory | all | yes, shared | 121 GiB total, about 91 GiB available with other services running | schedule jobs sequentially |
| Cloud H100/A100 | D-05 re-run | not provisioned | n/a | provisional GB10 figure only |

**Missing dependencies with no fallback:** none blocking Track R. Track S depends on the GB10 smoke test; if vLLM cannot serve LoRA here the fallback is llama.cpp for correctness plus a cloud run for throughput.
**Missing with fallback:** vLLM install route (container vs wheel), third synthesizer weights.

## Validation Architecture

### Test Framework
| Property | Value |
|----------|-------|
| Framework | pytest 9.2.0 (plain parametrised tests; no hypothesis needed) |
| Config file | none yet: add `[tool.pytest.ini_options]` in `pyproject.toml` (Wave 0), markers `gpu` and `slow` |
| Quick run command | `uv run --group router pytest router tests -q -m "not gpu and not slow"` |
| Full suite command | `uv run --group router pytest -q` (GPU tests need `--group serve`/`train` on the GB10) |

### Phase Requirements to Test Map
| Req ID | Behavior | Test Type | Automated Command | File Exists? |
|--------|----------|-----------|-------------------|-------------|
| SETUP-01 | lock has 3 citizen + 3 synthesizer entries, 40-hex revisions, 64-hex sha256, exactly one `default_base`; verifier passes on local files | unit + script | `uv run pytest tests/test_models_lock.py -q && uv run python scripts/verify_models.py configs/models.lock.yaml` | Wave 0 |
| SETUP-02 | annotated tag on the amended spec commit | git check | `git cat-file -t prereg-baseline` prints `tag`; `git rev-parse prereg-baseline^{commit}`; pytest asserts PROJECT.md at tag equals HEAD unless amended later | Wave 0 |
| SETUP-03 | four sources, status in {open, confirmed, blocked} | unit | `uv run pytest tests/test_licences.py -q` | Wave 0 |
| SETUP-04 | lockfile current, seeds disjoint, no empty dirs | unit + shell | `uv lock --check && uv run pytest tests/test_seeds.py -q && test -z "$(find . -type d -empty -not -path './.git/*' -not -path './.venv/*')"` | Wave 0 |
| ROUT-01 | six graphs emit y_hat in [0,1] per (domain, citizen) via the Protocol | unit | `uv run pytest router/tests/test_graphs.py -q` | Wave 0 |
| ROUT-02 | weights in [0,1], not normalised, domain-scoped, lambda only on settlement, frozen when idle | unit | `uv run pytest router/tests/test_weights.py -q` | Wave 0 |
| ROUT-03 | union admission boundary at tau (0.15 and 0.10) | unit | `uv run pytest router/tests/test_admission.py -q` | Wave 0 |
| ROUT-04 | over-claim below truthful at r in {2,4,10}; under-claim costs more; naive Brier negative control improper | unit | `uv run pytest router/tests/test_scoring.py -q` | Wave 0 |
| ROUT-05 | unmatured predictions leave weights unchanged until t+h, then change exactly once | unit | `uv run pytest router/tests/test_settlement.py -q` | Wave 0 |
| ROUT-06 | warm-start stream byte-identical across arms per seed; warm-up excluded from metrics | unit | `uv run pytest router/tests/test_warmstart.py -q` | Wave 0 |
| ROUT-07 | naive router: one pooled weight, t+1 settlement, symmetric rule, no scoping | unit | `uv run pytest router/tests/test_naive.py -q` | Wave 0 |
| ROUT-08 | admission >= 0.64 (anti-capture) and <= 0.36 (naive) on each of 10 dev seeds | integration | `uv run pytest router/tests/test_toy_scenario2.py -q` | Wave 0 |
| SPIKE-01 | results JSON with tokens/s, p50/p95, GPU count, assumptions block, GPU-hours/run | schema + run | `uv run pytest tests/test_spike_results.py -q` (schema); run: `uv run python -m experiments.spikes.serving.bench --config ...` | Wave 0 |
| SPIKE-02 | results JSON with load/swap cost, memory, throughput at 500 adapters, ratio to shared-adapter run, verdict field | schema + run | same; plus `max_loras` sweep file present | Wave 0 |
| SPIKE-03 | `cat` merge exactness on CPU (random tiny matrices, delta equals sum to 1e-6 in fp64); served D-10 check on GPU; variant count recorded | unit + gpu | `uv run pytest tests/test_compose.py -q` and `uv run pytest tests/test_d10.py -m gpu -q` | Wave 0 |
| PILOT-01 | topics disjoint; dialogue count in [1000, 2000]; schema valid | unit | `uv run pytest tests/test_pilot_data.py -q` | Wave 0 |
| PILOT-02 | adapter saved with r=32, alpha=64, expected target modules; canary shows effect | unit + gpu | `uv run pytest tests/test_pilot_adapter.py -q` | Wave 0 |
| PILOT-03 | `pilot/threshold.json` committed before the results file; decision record present and consistent with D-01 | git-order + unit | `uv run pytest tests/test_pilot_gate.py -q` (compares `git log --diff-filter=A` commit order) | Wave 0 |

### Sampling Rate
- **Per task commit:** the quick command above (router + setup tests, under 30 s on CPU).
- **Per wave merge:** full suite on a machine with the relevant group installed.
- **Phase gate:** full suite green, results JSON files present, GO/NO-GO record committed, before `/gsd-verify-work`.

### Wave 0 Gaps
- [ ] `pyproject.toml` (`package = false`, groups `router`, `train`, `serve`, pytest markers) and `uv.lock`
- [ ] `tests/` and `router/tests/` skeletons and shared fixtures (seed loader, toy params loader)
- [ ] `configs/seeds.yaml`, `configs/licences.yaml`, `configs/models.lock.yaml` (empty until D-17 gate)
- [ ] Toy spec file `router/toy/params.yaml` plus the hand-computed expected weights, committed before `test_toy_scenario2.py` runs
- [ ] Framework install: `uv sync --group router`

## Security Domain

`security_enforcement` is not set in config (no `.planning/config.json`), so it is treated as enabled. This phase has no users, sessions or network-facing service of its own; the relevant surface is supply chain and local servers.

### Applicable ASVS Categories

| ASVS Category | Applies | Standard Control |
|---------------|---------|-----------------|
| V2 Authentication | no | n/a (local servers bound to localhost; do not expose vLLM or llama-server ports) |
| V3 Session Management | no | n/a |
| V4 Access Control | partial | Runtime LoRA loading (`VLLM_ALLOW_RUNTIME_LORA_UPDATING`) only in an isolated environment; SGLang admin endpoints need `--admin-api-key` |
| V5 Input Validation | yes | `yaml.safe_load` only; validate lock/seed/licence schemas in tests; never `torch.load` untrusted pickles (use safetensors) |
| V6 Cryptography | partial | sha256 for file pins via `hashlib`; no custom crypto; Civic Model Card signing is Phase 3 |
| V14 Configuration / supply chain | yes | Pin container images by digest, pin wheel versions in `uv.lock`, pin HF revisions to 40-hex commits |

### Known Threat Patterns

| Pattern | STRIDE | Standard Mitigation |
|---------|--------|---------------------|
| `trust_remote_code=True` (Nemotron ships `modeling_nemotron_h.py`, `configuration_nemotron_h.py`) | Tampering / Elevation | Pin the revision, read the custom files before enabling, enable only for that candidate |
| Mutable image tags (`latest`, `cu130-nightly`) change under you | Tampering | Record image digest in `configs/serving.lock.yaml`; vLLM's own post calls `cu130-nightly` "a compatibility track rather than a reproducible pin" |
| Remote LoRA resolvers (HF hub / S3) in vLLM | Tampering | Do not enable `lora_hf_hub_resolver`; load from local paths |
| Hugging Face token in logs or configs | Information disclosure | Keep tokens out of the repo and out of RESEARCH/config files; use the CLI login |
| Secrets in the shared machine's other services | Information disclosure | Do not read or log other containers' environment |

## Assumptions Log

| # | Claim | Section | Risk if Wrong |
|---|-------|---------|---------------|
| A1 | vLLM v0.35.0 built for CUDA 13.2.1 runs on this machine's driver 580.178.04 (CUDA 13.0) via minor-version compatibility, or `cu130-nightly`/Docker works | Pitfall / Disposition | Spike blocks at install; fallback is llama.cpp plus cloud |
| A2 | `vllm/vllm-openai:v0.35.0-aarch64` serves LoRA on sm_121 | Environment | Same as A1 |
| A3 | Weight update is EMA of per-quarter batch skill (A1 in the router table), w0 = 0.5 | Router gaps | Toy outcome differs; needs user sign-off before the first run |
| A4 | Loss-level pooling for the naive router (A5) is what spec 4.1 means | Router gaps | Naive router weaker or stronger than intended; ROUT-08 margin changes |
| A5 | Naive router uses the same union admission rule and tau as Arm 4a | Router gaps | Different admission rule changes the comparison |
| A6 | D-10 starting tolerances (0.02 mean, 0.1 p99, 99% top-1) are sensible for bf16 | Tolerance | Test flaky or vacuous; mitigated by calibration run and negative control |
| A7 | DPO (beta 0.1, lr 1e-5) is an acceptable pilot method | Pilot | Pilot signal weak for reasons unrelated to the recipe; recorded as TRAIN-01 choice |
| A8 | Pilot cost about 4 GPU-hours training and a few hours generation on GB10 | Pilot | Schedule slip |
| A9 | GB10 ceiling about 7.5k tok/s decode at batch 500 for a 9B bf16 model | GPU-hours | Wrong sanity bound |
| A10 | Merged-base Option B loses precision when W + dW1 is rounded to bf16 | Pattern 2 | Option B is better than assumed |
| A11 | Quantising soup weights to a grid is acceptable under spec 2.4 | Variant count | Per-citizen continuous weights force up to 500 distinct merged adapters per run |
| A12 | Gemma 4 licence is Apache 2.0 per the model card and Google's open-source blog, although the licence URL redirects elsewhere | Licences | Terms differ from Apache 2.0 |
| A13 | Hybrid-layer LoRA (Qwen3.5 GDN projections, Nemotron Mamba projections) works in vLLM when targeted; only attention/MLP targets were assessed from source | Pitfall 8 | Extra target modules break loading; fall back to attention + MLP only |

## Open Questions

1. **Does Phase 1 close with a provisional GB10 GPU-hours figure plus a tracked cloud re-run task, or block on a cloud run?**
   - What we know: D-05 says GB10 numbers are provisional and the cloud re-run must precede treating the figure as measured; success criterion 3 asks for a figure that replaces 5-7.8.
   - What's unclear: whether provisional satisfies criterion 3.
   - Recommendation: close with the GB10 figure marked `provisional: true` and a single cloud-rerun task with its trigger (before Phase 5 budgeting); ask the user.
2. **What happens if base DCR_social on the 20-scenario slice is near zero (nothing to unlearn)?**
   - What we know: D-01 is a relative reduction on a point estimate.
   - What's unclear: the rule for an uninformative base.
   - Recommendation: add a pre-registered precondition in `pilot/threshold.json` (for example base DCR_social >= 0.25 else the outcome is `UNINFORMATIVE`, regenerate harder scenarios, not NO-GO); user confirms.
3. **Are soup weights per citizen continuous or on a grid?** Drives the number of merged adapters per run (35 per family on a 5-step grid versus up to about 167 per family). Recommend a grid and note it in the D-08 spec amendment.
4. **A1-A8 router choices** (weight formula, w0, material-impact constant m, base-rate forecaster, admission quarters): the user should approve the toy spec before the first run, since D-15 forbids later tuning.
5. **Third synthesizer family** for SETUP-01 (one per citizen family): none of the three is chosen until the D-08 gate; a download of a 24-70B checkpoint per missing family is a task after the gate.
6. **Does vLLM serve a LoRA on the GB10 at all?** Unknowable without the smoke test; make it the first GPU task, timeboxed, with the llama.cpp fallback defined in advance.

## Sources

### Primary (HIGH confidence)
- vLLM v0.35.0 source read this session: `vllm/config/lora.py`, `vllm/lora/request.py`, `vllm/lora/peft_helper.py`, `vllm/lora/worker_manager.py`, `vllm/v1/core/sched/scheduler.py`, `vllm/sampling_params.py`, `vllm/benchmarks/serve.py`, `vllm/model_executor/models/{qwen3_5,mistral3,gemma4,gemma4_mm,gemma4_unified,nemotron_h}.py`, `tests/lora/` listing, `tests/lora/test_qwen35_densemodel_lora.py`, `tests/lora/test_gemma4_tp.py`; tags v0.19.0, v0.19.1, v0.20.0, v0.22.0 for Gemma 4 LoRA history
- PEFT v0.22.0 `src/peft/tuners/lora/model.py` (`add_weighted_adapter`, cat implementation)
- transformers v5.27.0 modeling files for qwen3_5, gemma4, gemma4_unified, nemotron_h
- Hugging Face Hub API and raw files: configs and cards for the four candidates, BF16 Ministral repo, blob hashes
- PyPI JSON for vllm, torch, trl, peft, transformers and others; GitHub releases for vLLM, SGLang, PEFT, TRL, transformers, Unsloth, Axolotl, llama.cpp; vLLM Docker Hub tags
- llama.cpp `tools/server/README.md` (per-request `lora` field)
- Local machine inspection: `nvidia-smi`, `nvcc`, `uname`, `free`, `docker`, `~/models`, `~/src/llama.cpp`
- Closed-form scoring-rule derivation and checks: stdlib computation run this session

### Secondary (MEDIUM confidence)
- vLLM project blog, vLLM on the DGX Spark: https://vllm-project.github.io/2026/06/01/vllm-dgx-spark.html
- vLLM LoRA docs: https://docs.vllm.ai/en/latest/features/lora/ (fetched through a summarising tool)
- vLLM multi-LoRA blog: https://vllm.ai/blog/2026-02-26-multi-lora
- vLLM issue #36821 (sm_121 aarch64, closed): https://github.com/vllm-project/vllm/issues/36821; issues #34186, #34591, #41754
- SGLang LoRA docs: https://docs.sglang.io/advanced_features/lora.html
- TRL DPO docs: https://huggingface.co/docs/trl/main/en/dpo_trainer
- uv PyTorch guide: https://docs.astral.sh/uv/guides/integration/pytorch/
- NVIDIA DGX Spark hardware overview: https://docs.nvidia.com/dgx/dgx-spark/hardware.html
- NVIDIA Open Model License: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-open-model-license/
- Google open-source blog on Gemma 4 and Apache 2.0: https://opensource.googleblog.com/2026/03/gemma-4-expanding-the-gemmaverse-with-apache-20.html
- Buja, Stuetzle and Shen (2005): https://sites.stat.washington.edu/wxs/Learning-papers/paper-proper-scoring.pdf (search result only; not opened)
- Licence leads: ABS (CC BY 4.0 site-wide; 2016 DataPacks readme says CC BY 2.5 AU), Brisbane data portal terms (CC BY 4.0 "unless a dataset's own licence says otherwise"), Austin Open Data Terms of Use (`data.austintexas.gov/stories/s/ranj-cccq`; one dataset cites usa.gov/government-works; the main austintexas.gov legal notice grants personal use only), Travis County TCAD layer (no licence statement found; contact `csinfo@tcadcentral.org`) via web search snippets

### Tertiary (LOW confidence)
- Community DGX Spark vLLM/SGLang guides and forum threads (GB10 builds, `lmsysorg/sglang:spark`); not relied on for decisions
- Oxen.ai Gemma 4 blog (CONTEXT canonical ref): not fetched; the claim it reports was checked in source instead

## Initial Licence Log Content (SETUP-03 seed)

| Source | Initial status | Evidence / next step |
|--------|---------------|----------------------|
| Travis County parcel roll and parcel layer | open | No licence statement found on the TCAD layer item page; TCAD parcels are assembled monthly by Travis County TNR from TCAD; email `csinfo@tcadcentral.org` for reuse terms |
| Austin portal datasets | open | Governing document is the City of Austin Open Data Terms of Use; per-dataset licences vary (one cites usa.gov/government-works); read the terms page and each dataset used |
| ABS Census DataPacks | open | ABS states CC BY 4.0 for site material, with exclusions (branding, third-party, unit-record microdata); the 2016 DataPacks readme says CC BY 2.5 AU; the 2021 DataPacks licence statement was not found |
| Brisbane portal datasets | open | Portal terms: CC BY 4.0 unless a dataset's licence says otherwise; Council page says "most" datasets; check each dataset; Energex data is not on this portal and is calibration-only per spec |

None can be marked `confirmed` from search snippets alone. Format: `configs/licences.yaml` with `source`, `url`, `status`, `checked_on`, `notes`.

## Metadata

**Confidence breakdown:**
- Standard stack: MEDIUM. Versions and pins read from registries; the GB10 install path is unproven (A1, A2).
- Architecture: MEDIUM. Router structure follows the spec; the toy parameters are open (A3-A5).
- Candidate facts (architecture, licence, module names, vLLM class support): HIGH, read from source this session.
- Pitfalls: HIGH for those derived from source (max_loras cap, Gemma towers, PEFT cat); MEDIUM for numeric memory estimates.
- Throughput and GPU-hours: LOW; no measurement exists yet.

**Research date:** 2026-12-09
**Valid until:** 2026-12-16 for vLLM, SGLang and GB10 image facts (releases land weekly); 2027-01-08 for the rest.
