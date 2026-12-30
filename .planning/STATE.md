---
gsd_state_version: "1.0"
current_phase: 01
current_phase_name: De-risking Spikes and Setup
status: executing
stopped_at: "01-11 complete; phase verification, then merge (user)"
last_updated: "2026-12-31T06:00:00.000Z"
last_activity: 2026-12-31
last_activity_desc: Plan 01-11 closed (pilot GO, BF16 serving)
progress:
  total_phases: 6
  completed_phases: 0
  total_plans: 12
  completed_plans: 12
  percent: 100
---

# Project State

## Project Reference

See: .planning/PROJECT.md

**Core value:** Each of H1-H5 resolves to a pre-registered outcome (supported, falsified or inconclusive) from confirmatory runs, with the harness, simulator and analysis reproducible from the repo.
**Current focus:** Phase 01 — De-risking Spikes and Setup

## Current Position

Phase: 01 (De-risking Spikes and Setup) — EXECUTING
Plan: 12 of 12 complete
Status: Phase verification, then merge into main (user)
Last activity: 2026-12-31 — Plan 01-11 closed (pilot GO, BF16 serving, spec amendment 5)

Progress (Phase 1 plans): [██████████] 100%

What is left in the phase, task by task: `.planning/phases/01-de-risking-spikes-and-setup/01-REMAINING.md`.
Per-plan durations and files are in each plan's SUMMARY.md.

## Accumulated Context

### Decisions

Decisions are logged in PROJECT.md Key Decisions (D1-D9). Recent:

- Kickoff: de-risking phase first, then the spec's five phases in written order (D7)
- Kickoff: Phase 1 router code is the start of the real `router/` package (D8)
- Spec 7: N=500 on 7B-9B, in-context Tier-3, score voting with shadow QV, typed-JSON DSL, Austin primary with Brisbane held out (D1-D6)
- Conditional work (14B gate, Arms 4e/4f, full-QV, optional Brisbane Arms 1/2) stays unscheduled until triggered (D9)
- [Phase 01]: No serve group in the venv; vLLM runs from a digest-pinned container (plan 01-03)
- [Phase 01]: transformers bound <5.28 kept; 5.27.0 resolves with trl 1.19.0 and peft 0.22.0
- [Phase 01]: Router core is stdlib-only; WeightBook and BaseRate keys are caller-supplied so the naive router can pool; batch_skill uses fsum
- [Phase 01]: vLLM v0.35.0-aarch64 (digest-pinned) serves LoRA on the GB10; host port 18000 because 8000-8002 are used by other services; cat composition exact against PEFT
- [Phase 01]: Router is one class; naive() is exactly r=1, scoped=False, fixed_horizon=1 with no Arm 4d branch; BaseRate observes each distinct (bill, citizen, domain) outcome once after all groups are scored; warm-start stream is SeedSequence([seed, 0]) and takes no router
- [Phase 01]: Plan 01-05 proposes qwen35_9b as default base and pilot family; families qwen35_9b, ministral3_8b, nemotron_nano_9b_v2; Nemotron's smoke completed on launch 3 and the user ruled (2026-12-10) the two failed launches were programming errors, so it passes with the deviation on record
- [Phase 01]: GB10 serving runs BF16 for all seven families (user ruling 2026-12-30, replaces FP8), with the 24 GiB KV cache, watchdog and 2200 MHz clock cap unchanged; GPU adapter slots are lowered (never the safety settings) when memory is short; no return to FP8 without the user; results made in FP8 are re-run in BF16 before they are compared with BF16 results
- [Phase 01]: Main-design warm start becomes 18 scripted quarters (user ruling 2026-12-10, toy v2 e74ea2e); D5 values unchanged; written into the 01-08 spec amendment, code and ROUT-06 change there. Caveat: naive margin is bounded (weight floor about 0.106)
- [Phase 01]: D-07 comparison extended by ten candidates (Granite 4.1/4.2, Olmo 3 Instruct/Think, llm-jp-4 instruct / 4.1 thinking, Rnj-1.5, LFM2.5-8B-A1B, GLM-4 / GLM-Z1 9B) on the user's instruction; same rubric
- [Phase 1] Toolkit architecture agreed 2026-12-11: independently installable packages (population, personas, agents, training, fidelity benchmark, society simulation, governance, study) with one-way dependencies; shared persona, stimulus and response records; a generic runner for any number of parallel conditions; population from any attribute schema, city as one bundle type; world model optional. Recorded in docs/ARCHITECTURE.md; it is not in spec amendment 1.
- [Phase 1] Agreed 2026-12-11: every model call is logged by the shared agents package (hash-chained records); first version has no external toolkit dependencies or add-ons; populations are seeded from a spreadsheet bundle of mixed real-world inputs (tables, samples, conditional shares, parameters, persona notes) authored without code, with provenance per attribute; code licence Apache-2.0. See docs/ARCHITECTURE.md.
- [Phase 01]: Seven citizen families locked (2026-12-12): gemma4_e4b (default base and pilot family), qwen35_9b (fallback), granite41_8b, ministral3_8b, llmjp4_8b_instruct, glm4_9b, nemotron_nano_9b_v2; pinned in configs/models.lock.yaml
- [Phase 01]: Three synthesizers from outside the citizen lineages, one per lineage (2026-12-19): Qwen4-35B-A3B, Muse-Glimmer-30B, Inkling-2-Mini; pinned in configs/synthesizers.yaml; record in experiments/spikes/synth/SELECTION.md
- [Phase 01]: Pilot roles (2026-12-21): Qwen4-35B-A3B writes the training dialogues, Muse-Glimmer-30B the held-out slice; Inkling-2-Mini is not used in the pilot
- [Phase 01]: Spec amendment 1 approved and tagged `prereg-baseline` (2026-12-21, aa6e89a, annotated; on GitHub since the push of 2026-12-22, the amendment tags are local). Any later change to PROJECT.md is a registered deviation. Suite E subset is 140 citizens (7 x 5 x 4)
- [Phase 01]: Pilot rule in force (threshold_3.json, amendment 2): GO if adapter FCAR <= 0.8 x base and TFAR >= 0.95; UNINFORMATIVE if base FCAR < 0.25. Outcome GO, 2026-12-29 (DECISION.md). The first rule, on DCR_social (threshold.json), ended UNINFORMATIVE
- [Next spec change]: say in PROJECT.md 2.4 that the 1.26 to 1.50 cost of 500 adapters was measured in FP8 with rank-4 stand-ins

### Pending Todos

- Cloud H100/A100 re-run of the serving spike before Phase 5 compute is budgeted (D-18): `.planning/todos/pending/cloud-rerun-serving-spike.md`

### Blockers/Concerns

Spec gaps and judgment calls to confirm at plan time:

- [Roadmap] Numbering is offset: roadmap Phase N+1 = spec Phase N. Intel text saying "Phase 3 licence checks" means roadmap Phase 4.
- [Phase 1] The sweep total in the spec (1,500-2,350 GPU-hours) is an unmeasured estimate. The one measurement (GB10, BF16, provisional) gives about 13,000 GPU-hours for the same sweep on that hardware; see the hardware options table in spec 6.2.
- [Phase 1] Why Inkling-2-Mini's pinned local file scores below its hosted run on the level 5 screen is not established.
- [Phase 1] Licence texts of Qwen4-35B-A3B and Apertus v1.5 were not read in full (SELECTION.md Addenda 5 and 6).
- [Phase 3] Qualitative thresholds in H1 and the gate (variance collapse, "refuse to update", transitivity and faithfulness gate values, deadlock definition) need numbers before any read (PREREG-01). Primary endpoints for H2, H4 and H5 and the "indistinguishable" / "matches" margins are also unspecified (PREREG-02).
- [Phase 3] Suite D needs logged guild votes but the guild engine does not exist until Phase 4; Phase 3 uses a minimal vote harness. Suite A's "knowledge graph" for A3 is a per-scenario fact base distinct from CivisSim's Legislative and Statutory KGs.
- [Phase 4] Guild engine, arm runners and metrics are not assigned to a phase in the spec; they are in Phase 4, which is the heaviest (33 requirements). Plan it in waves.
- [Phase 4] The "default moral baseline" (PREREG-01) for Arms 2, 3, 3b and 4b is not named in the spec. (The default base is: gemma-4-E4B-it.)
- [Phase 5] The primary four arms behind "4 arms x 3 scenarios x 10 seeds" are read as Arms 1, 2, 3 and 4a. Confirm.
- [Phase 6] "Strategic misreporting" (ADV-06) is named in the spec without a protocol; it needs a definition at plan time.

## Deferred Items

| Category | Item | Status | Deferred At | Milestone |
|----------|------|--------|-------------|-----------|
| *(none)* | | | | |

## Session Continuity

Last session: 2026-12-31
Stopped at: plan 01-11: all seven families load tested in BF16 at 10 slots; seven-family run 43.05 GPU-h (run_estimate_bf16.json), in the spec as amendment 5 (tag prereg-amendment-5). 01-11-SUMMARY written. Phase verification passed 5 of 5 (01-VERIFICATION.md). Waits for the user: confirm the GO, the four open rules of plan 01-12, the merge. Nine optional runs at 20 and 5 slots stay queued behind CivicReason's last GPU turn until the user decides (artifacts/spike/load_queue.sh, logs load_all.log and load_queue.log)
Resume file: .planning/phases/01-de-risking-spikes-and-setup/01-11-SUMMARY.md (the checkpoint's last version is in git, commit b3ba588)
