---
phase: 01-de-risking-spikes-and-setup
plan: 03
subsystem: serving
tags: [vllm, lora, gb10, docker, peft, safetensors, cat-merge]

requires:
  - phase: 01-01
    provides: "uv.lock with the train group (torch 2.14.0+cu130, peft 0.22.0, transformers 5.27.0)"
provides:
  - "vLLM v0.35.0-aarch64 (digest-pinned) serves a LoRA on the GB10; canary mean |delta gold-token logprob| 0.121 nats on the first launch"
  - "configs/serving.yaml: image digests, host facts, four D-07 candidates at 40-hex revisions with target_modules regexes"
  - "server.py: localhost-bound start/stop, prompt log-probs, adapter-has-effect canary, timeboxed smoke"
  - "adapters.py: make_dummy (D-12 shapes), cat_factors/cat_merge (exact composition), variants (D-20 grid)"
  - "tests/test_compose.py: cat_merge equals the weighted sum to 1e-6 and matches PEFT cat"
  - "35 Ministral variants (5 pure rank 64, 30 soups rank 96); a rank-96 soup loads at --max-lora-rank 128 and passes the canary"
affects: [01-04, 01-05, 01-07, serving spikes, composition, pilot]

actuals:
  tokens: 6240
  tasks: 2
  commits: 2
plan_head_before: 6848bf32301f4165238362d6029a290d8d4b40cd8461d6c1c9732773addf39d4
plan_head_after: 92dc6857003b820d270479f59eb89d986787a9f165734fd3eb7dca300693c465
commits: 2

tech-stack:
  added: []
  patterns:
    - "vLLM runs from a digest-pinned container bound to 127.0.0.1 and is driven over plain HTTP, so the harness moves unchanged to cloud GPUs (D-05)"
    - "Adapter-has-effect canary: mean |delta gold-token logprob| between base and adapter on 16 fixed prompts, threshold 0.01 nats"
    - "Composition by cat: A_cat = concat(w_i * alpha_i/r_i * A_i), B_cat = concat(B_i), r = alpha = sum r_i; PEFT is only the test oracle"

key-files:
  created:
    - configs/serving.yaml
    - experiments/spikes/serving/server.py
    - experiments/spikes/serving/adapters.py
    - experiments/spikes/serving/results/smoke.json
    - tests/test_compose.py
  modified: []

key-decisions:
  - "Host port 18000 (container port 8000) instead of the plan's 8000: host ports 8000-8002 are held by other services on the shared machine"
  - "server_flags in serving.yaml name --config-format hf --load-format safetensors, because the BF16 download excludes consolidated.safetensors"
  - "Dummy B-matrix std defaults to 0.002 (set before the first run, not tuned); the canary read 0.121, about 12x the threshold"

requirements-completed: [SPIKE-01, SPIKE-03]

coverage:
  - id: D1
    description: "vLLM serves a LoRA on the GB10 from a digest-pinned image and the adapter measurably changes prompt log-probabilities"
    requirement: SPIKE-01
    verification:
      - kind: other
        ref: "uv run python -c (smoke.json vllm_on_gb10 and canary.passed)"
        status: pass
    human_judgment: false
  - id: D2
    description: "configs/serving.yaml pins every image by sha256 and records host, driver, CUDA and four candidates at 40-hex revisions"
    requirement: SPIKE-01
    verification:
      - kind: other
        ref: "uv run python -c (images match @sha256:[0-9a-f]{64}$)"
        status: pass
    human_judgment: false
  - id: D3
    description: "cat_merge composes adapters exactly and matches PEFT cat; linear is distinguishable; unsafe adapters are rejected"
    requirement: SPIKE-03
    verification:
      - kind: unit
        ref: "tests/test_compose.py"
        status: pass
    human_judgment: false
  - id: D4
    description: "A rank-96 composed adapter (Tier-1 + soup of two Tier-2) loads at --max-lora-rank 128 and passes the canary"
    requirement: SPIKE-03
    verification:
      - kind: other
        ref: "smoke.json rank96_load.passed"
        status: pass
    human_judgment: false
  - id: D5
    description: "Serving numbers for GPU-hours per run and the D-10 logit match against an HF fp32 reference"
    verification: []
    human_judgment: true
    rationale: "Not in this plan. It measured that serving works and that composition is exact on CPU; throughput (SPIKE-01 figure) and the served-vs-reference logit check (D-10) belong to later plans."

duration: 65min
completed: 2026-12-09
status: complete
---

# Phase 1 Plan 03: GB10 serving smoke test and exact adapter composition Summary

**vLLM v0.35.0-aarch64 (digest-pinned) serves a LoRA on the GB10 on its first launch, and cat composition is exact against PEFT, including a rank-96 soup served at `--max-lora-rank 128`.**

## Performance

- **Duration:** about 65 min wall clock (15:59 to 17:04 AEST). Most of it was waiting on 11.5 GB image pulls, a 17 GB model download and the torch install, all sharing one link.
- **Completed:** 2026-12-09
- **Tasks:** 2 of 2
- **Files created:** 5

## Accomplishments

- **vLLM on the GB10: yes.** The primary image `vllm/vllm-openai@sha256:d23cd898...` (v0.35.0-aarch64) served Ministral 3 8B (BF16 repo, revision fb3313d2...) with a dummy r=32/alpha=64 adapter on the first launch, default flags. Canary mean |delta gold-token logprob| was 0.1208 nats over 277 positions (threshold 0.01). No `--enforce-eager` or fallback image was needed. `vllm_on_gb10: true`, `escalated: false`.
- **Rank 96 loads.** A Tier-1 + soup-of-two-Tier-2 adapter (rank 96, `v_soup_0_1_50`) loaded at `--max-lora-rank 128` and passed the canary at 0.1764.
- **Exact composition.** `cat_factors` gives `B_cat A_cat = sum_i w_i (alpha_i/r_i) B_i A_i` to 1e-6 relative in float64 (weights (1,1) and (1,0.25,0.75), ranks 32/32/16). `cat_merge` matches PEFT `add_weighted_adapter(combination_type="cat")` per module on a tiny Llama (1e-6 rtol, fp32). PEFT `linear` gives a different delta, so the comparison can fail. `cat_merge` raises `ValueError` on mismatched keys or targets, `use_rslora`, `use_dora`, `lora_bias`, rank/alpha patterns and bias tensors.
- **Variant set.** `variants()` built 35 adapters for Ministral: 5 pure (rank 64) and 30 soups (rank 96, 10 pairs x grid 0.25/0.5/0.75), 17 GB under `artifacts/spike/adapters/ministral3_8b/variants/` (git-ignored).
- **Pins.** Both vLLM images and the llama.cpp image are recorded by sha256 digest with driver 580.178.04 and CUDA 13.0. All four D-07 candidates are recorded at 40-hex revisions with licence, lineage and `target_modules` regexes (vision/audio/multimodal excluded; Qwen3.5 adds the GDN projections; Nemotron adds the Mamba `in_proj`/`out_proj` and has no `gate_proj`). Nemotron stays `trust_remote_code: false`.
- The `agora-vllm` container is stopped after each run; no other container was stopped, restarted or inspected.

## Task Commits

1. **Task 1: GB10 smoke test (tracer)** - `e99b304` (feat). The tracer's `<verify>` was re-run before expanding and passed.
2. **Task 2: composition tests, variants, rank-96 check** - `92dc685` (test)

## Deviations from Plan

**1. [Rule 3 - Blocking] Host port 18000 instead of 8000**
- **Found during:** Task 1, first smoke run
- **Issue:** `docker run -p 127.0.0.1:8000:8000` failed with "address already in use". Ports 8000, 8001 and 8002 are held by other services on this shared machine, which this plan must not stop.
- **Fix:** `PORT_MAP = "127.0.0.1:18000:8000"` (still localhost only; container port unchanged), `server.port: 18000` in serving.yaml.
- **Consequence:** The acceptance criterion text "server.py contains `127.0.0.1:8000:8000`" is not literally met. T-01-04 (localhost only, never 0.0.0.0) holds.
- **Files modified:** `experiments/spikes/serving/server.py`, `configs/serving.yaml`
- **Commit:** `e99b304`

**2. [Rule 1 - Bug] Harness errors hid docker's message, and the first smoke run was not a real attempt**
- **Found during:** Task 1
- **Issue:** My first `smoke` run recorded six failures within seconds, each "exit status 125" from `docker run` itself (the port clash above), with no stderr. None reached vLLM, so I discarded that `smoke.json`, fixed `_docker` to raise with docker's stderr, and re-ran. The timebox of two images x three launches was not consumed: the recorded run is the first real launch.
- **Files modified:** `experiments/spikes/serving/server.py`
- **Commit:** `e99b304`

**3. [Rule 3 - Blocking] `--config-format hf --load-format safetensors` on every launch**
- **Issue:** The download excludes `consolidated.safetensors` (per the plan) but the repo ships `params.json` and `tekken.json`, so vLLM's Mistral-format auto-detection could look for the missing file. The flags are in `server_flags` in serving.yaml and are therefore part of the recorded default launch.

**4. [Rule 1 - Bug] `make_dummy` loads the architecture class named in config.json**
- **Issue:** `AutoModelForCausalLM.from_config` rejects `Mistral3Config`. It now uses `getattr(transformers, cfg.architectures[0])`, which is also the class whose key prefixes (`model.language_model.layers...`) vLLM has to map (Pitfall 6).

**5. TDD order for Task 2 (process note)**
- Task 2 is `tdd="true"`, but `cat_factors`, `cat_merge` and `variants` were written together with the rest of `adapters.py` in Task 1's commit, before the tests. There is no separate RED commit, and I did not observe the tests failing against missing code. The tests did fail once on their own bug (PEFT `linear` needs equal ranks, so the negative control now uses ranks 4 and 4), which I fixed in the test, not in the code under test.

**Total deviations:** 4 auto-fixed (2 Rule 1, 2 Rule 3) plus one process note. **Impact:** none on the outcome; the port change is recorded in `smoke.json` as `host_port: 18000`.

## Issues Encountered

- Downloads were slow because four transfers shared one link; no failures.
- `uv run` without `--group train` re-syncs the venv to the default group and uninstalls train packages between runs; `uv run --group train` restores them. Harmless but costs a few seconds.

## Open Items for Review

- **The canary is a no-op detector, not a D-10 check.** It shows the adapter changes outputs (0.12 and 0.18 nats), not that the served composed adapter equals base + both deltas. The D-10 served-vs-HF-fp32 comparison is a later plan.
- **Only one candidate was served.** Qwen3.5, Gemma 4 12B and Nemotron were not downloaded or served here; their LoRA serving is untested (Pitfalls 6 and 8 remain open).
- **Dummy magnitude.** `b_std=0.002` was chosen before the run and not changed; the resulting adapters are random, so these canary values say nothing about trained-adapter effect size.
- **Memory.** The server ran at `--gpu-memory-utilization 0.5` next to the other services; I did not record peak memory, so slot cost at rank 128 is still unmeasured.

## Known Stubs

None.

## Threat Flags

None beyond the plan's register. T-01-04 holds (publish `127.0.0.1` only, container listens on 0.0.0.0 inside its own namespace), T-01-05 holds (every image run by digest), T-01-06 holds (no runtime-LoRA-updating variable, no resolver, adapters read-only at `/work`), T-01-07 holds (safetensors only), T-01-08 holds (0.5 utilization, only `agora-vllm` ever stopped). `HF_HUB_OFFLINE=1` is set inside the container. The recorded `adapter_config.json` files contain the local models path.

## Next Phase Readiness

Ready for 01-04. vLLM serving works on the GB10 for one candidate, so plans 01-05 and 01-07 are not blocked on a cloud run. The harness takes `--engine`, image digest and flags, so the D-05 cloud re-run can reuse it.

## Self-Check: PASSED

- All five created files exist; commits `e99b304` and `92dc685` are ancestors of HEAD.
- `uv run --group train pytest tests/test_compose.py -q` gives 7 passed; both Task 1 verify commands exit 0; `docker ps --filter name=agora-vllm` prints nothing.
- Known gap: the acceptance string `127.0.0.1:8000:8000` is absent (Deviation 1).
