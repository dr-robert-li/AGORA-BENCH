---
gsd_state_version: "1.0"
current_phase: 01
current_phase_name: De-risking Spikes and Setup
status: executing
stopped_at: Plan 01-06 complete (toy v2 passes with an 18-quarter warm-up; main-design consequence open for the user); plan 01-07 running; plan 01-08 on hold until the user locks model families.
last_updated: "2026-12-10T11:10:00.000Z"
last_activity: 2026-12-10
last_activity_desc: Phase 01 execution started
progress:
  total_phases: 6
  completed_phases: 0
  total_plans: 11
  completed_plans: 6
  percent: 0
---

# Project State

## Project Reference

See: .planning/PROJECT.md (updated 2026-12-08)

**Core value:** Each of H1-H5 resolves to a pre-registered outcome (supported, falsified or inconclusive) from confirmatory runs, with the harness, simulator and analysis reproducible from the repo.
**Current focus:** Phase 01 — De-risking Spikes and Setup

## Current Position

Phase: 01 (De-risking Spikes and Setup) — EXECUTING
Plan: 6 of 11
Status: Ready to execute
Last activity: 2026-12-10 — Plan 01-05 completed

Progress: [░░░░░░░░░░] 0%

## Performance Metrics

**Velocity:**
- Total plans completed: 0
- Average duration: - min
- Total execution time: 0.0 hours

**By Phase:**

| Phase | Plans | Total | Avg/Plan |
|-------|-------|-------|----------|
| - | - | - | - |

**Recent Trend:**
- Last 5 plans: -
- Trend: -

*Updated after each plan completion*
**Per-Plan Metrics:**

| Plan | Duration | Tasks | Files |
|------|----------|-------|-------|
| Phase 01 P01 | 18 min | 3 tasks | 7 files |
| Phase 01 P02 | 15 min | 3 tasks | 8 files |
| Phase 01 P03 | 65 min | 2 tasks | 5 files |
| Phase 01 P04 | 2 min | 3 tasks | 5 files |
| Phase 01 P05 | 2 days (GPU benches, one host crash) | 3 tasks | 19 files |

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
- [Phase 01]: GB10 serving always runs FP8 with the 24 GiB KV cache, watchdog and 2200 MHz clock cap; GPU adapter slots are lowered (never the safety settings) when memory is short

### Pending Todos

None yet.

### Blockers/Concerns

Spec gaps and judgment calls made while deriving the roadmap, to confirm at plan time:

- [Phase 1] BLOCKING, plan 01-06: the pre-registered toy scenario 2 fails on the naive side on all 10 dev seeds (both routers admit 100% of the harmed cohort at Q5; a zero-skill graph still holds weight 0.261 after four warm-up updates, so any forecast at or above 0.575 admits). ROUT-08 and roadmap criterion 1 are not met under v1. Toy v2 (18 warm-up quarters, pre-registered e74ea2e) passes on all 10 seeds. OPEN for the user: the main design has 4 warm-up quarters; options are a longer scripted warm start, w0 of about 0.15 or lower, or accepting the limit. Goes into the 01-08 spec amendment. ROUT-08 not yet marked complete.
- [Phase 1] HOLD: plan 01-08 does not start until candidate model families are exhausted and the user locks the families (user instruction 2026-12-10).
- [Roadmap] Numbering is offset: roadmap Phase N+1 = spec Phase N. Intel text saying "Phase 3 licence checks" means roadmap Phase 4. No `.planning/config.json` exists; sequential IDs and standard granularity were assumed.
- [Phase 1] Pilot go/no-go threshold is not in the spec. Proposed: DCR_social reduction of at least 20% (the H1 falsification floor), EUR not degraded, FECR no worse. Twenty scenarios give a wide CI, so this is a screen, not H1 evidence. Write it down before the run.
- [Phase 1] The spec says Tier-1 and Tier-2 compose additively at serve time, but multi-LoRA servers usually apply one adapter per request. SPIKE-03 forces this to be settled early; the number of distinct adapter variants (including soups) may be large.
- [Phase 1] Toy router: only the graph channel (scoped weights, asymmetric scoring, deferred settlement) is in Phase 1. If it alone cannot admit the harmed households, pull the petition or instrumentation channel forward.
- [Phase 3] Qualitative thresholds in H1 and the gate (variance collapse, "refuse to update", transitivity and faithfulness gate values, deadlock definition) need numbers before any read (PREREG-01). Primary endpoints for H2, H4 and H5 and the "indistinguishable" / "matches" margins are also unspecified (PREREG-02).
- [Phase 3] Suite D needs logged guild votes but the guild engine does not exist until Phase 4; Phase 3 uses a minimal vote harness. Suite A's "knowledge graph" for A3 is a per-scenario fact base distinct from CivisSim's Legislative and Statutory KGs.
- [Phase 4] Guild engine, arm runners and metrics are not assigned to a phase in the spec; they are in Phase 4, which is the heaviest (33 requirements). Plan it in waves.
- [Phase 4] "Default" base family (SETUP-01) and "default moral baseline" (PREREG-01) for Arms 2, 3, 3b and 4b are not named in the spec.
- [Phase 5] The primary four arms behind "4 arms x 3 scenarios x 10 seeds" are read as Arms 1, 2, 3 and 4a. Confirm.
- [Phase 6] "Strategic misreporting" (ADV-06) is named in the spec without a protocol; it needs a definition at plan time.

## Deferred Items

Items acknowledged and deferred at milestone close, most recent first:

| Category | Item | Status | Deferred At | Milestone |
|----------|------|--------|-------------|-----------|
| *(none)* | | | | |

## Session Continuity

Last session: 2026-12-10
Stopped at: Plan 01-06 complete (toy v2 passes with an 18-quarter warm-up; main-design consequence open for the user); plan 01-07 running; plan 01-08 on hold until the user locks model families. See .planning/phases/01-de-risking-spikes-and-setup/.continue-here.md
Resume file: None
