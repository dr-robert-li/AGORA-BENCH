---
gsd_state_version: "1.0"
current_phase: 01
current_phase_name: De-risking Spikes and Setup
status: executing
stopped_at: "01-12: candidate run on eight slots (CivicReason v0.3.2, daaccd9), launcher started 2026-12-16 20:08; done: gpt-oss-20b 56.03, Trinity-Mini 11.56, Muse-Glimmer-30B 87.76 (30af194); running from 2026-12-17 07:24: Inkling-2-Mini, then eight more; log artifacts/spike/logs/civic_candidates_v03.log; if the launcher is gone, take the finished models out of artifacts/spike/candidates_v03.sh and start it again"
last_updated: "2026-12-16T21:28:00.000Z"
last_activity: 2026-12-10
last_activity_desc: Phase 01 execution started
progress:
  total_phases: 6
  completed_phases: 0
  total_plans: 12
  completed_plans: 8
  percent: 0
---

# Project State

## Project Reference

See: .planning/PROJECT.md (updated 2026-12-08)

**Core value:** Each of H1-H5 resolves to a pre-registered outcome (supported, falsified or inconclusive) from confirmatory runs, with the harness, simulator and analysis reproducible from the repo.
**Current focus:** Phase 01 — De-risking Spikes and Setup

## Current Position

Phase: 01 (De-risking Spikes and Setup) — EXECUTING
Plan: 8 of 12 complete (01-01 to 01-07, 01-12); next 01-08
Status: Ready to execute
Last activity: 2026-12-21 — Plan 01-12 closed on the level 5 screen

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
- [Phase 01]: Main-design warm start becomes 18 scripted quarters (user ruling 2026-12-10, toy v2 e74ea2e); D5 values unchanged; written into the 01-08 spec amendment, code and ROUT-06 change there. Caveat: naive margin is bounded (weight floor about 0.106)
- [Phase 01]: D-07 comparison extended by ten candidates (Granite 4.1/4.2, Olmo 3 Instruct/Think, llm-jp-4 instruct / 4.1 thinking, Rnj-1.5, LFM2.5-8B-A1B, GLM-4 / GLM-Z1 9B) on the user's instruction; same rubric
- [Phase 1] Toolkit architecture agreed 2026-12-11: independently installable packages (population, personas, agents, training, fidelity benchmark, society simulation, governance, study) with one-way dependencies; shared persona, stimulus and response records; a generic runner for any number of parallel conditions; population from any attribute schema, city as one bundle type; world model optional. To be written into the 01-08 spec amendment.
- [Phase 1] Agreed 2026-12-11: every model call is logged by the shared agents package (hash-chained records); first version has no external toolkit dependencies or add-ons; populations are seeded from a spreadsheet bundle of mixed real-world inputs (tables, samples, conditional shares, parameters, persona notes) authored without code, with provenance per attribute; code licence Apache-2.0. See docs/ARCHITECTURE.md.

### Pending Todos

None yet.

### Blockers/Concerns

Spec gaps and judgment calls made while deriving the roadmap, to confirm at plan time:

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

Last session: 2026-12-16
Stopped at: 01-12: top three kept (Inkling-2-Mini, Muse-Glimmer-30B, Ripple-65B-Preview); local throughput pilot done 2026-12-18: 67.96 / 56.62 / 12.86 tokens/s (Muse 8 slots, Inkling 8, Ripple 3); nothing running. Pilot leaderboard published in ../CivicReason (152bfc9, docs only, draft stays 0.3, lock stays daaccd9). Running 2026-12-18: Apertus v1.5 8B and 70B added as candidates by user ruling (five with Inkling, Muse-Glimmer, Ripple; the user cuts two). artifacts/spike/apertus_fetch.sh downloads the 70B GGUF (log apertus_fetch.log); artifacts/spike/apertus8_stage0.sh downloads the 8B and runs its Stage 0 gate (log apertus8_stage0.log). Next per model: civic_launch <name> --levels 5 --per-cell 1 --slots 8, throughput_test <name> fit8, commit; then CivicReason leaderboard update and the five-way comparison for the user; see .continue-here.md | 04:45 18 Dec: Apertus 8B screen stopped at 3 of 48 (all 0, slow-model rule), moved behind the 70B; 70B Stage 0 running (log artifacts/spike/logs/stage0_apertus70.log) | 04:55: 70B Stage 0 all pass; its level 5 screen + throughput running (artifacts/spike/apertus70_run.sh, log civic_apertus70.log) | 05:42: 70B gets 1 slot, ~4 tokens/s, 0 rows in 40 min; throughput test first, then its screen restarts (apertus70_run.sh) | 05:52: 70B throughput 4.36 tokens/s on 1 slot; its screen running since 05:49 | 08:15: both Apertus dropped (8B screen to finish for the leaderboard), 70B killed, Qwen4-35B-A3B admitted: download + Stage 0 running (log stage0_qwen4.log) | 09:26: Qwen4 Stage 0 all pass; qwen4_run.sh running (level 5 screen, throughput, then Apertus 8B resumes) | 12:10: Qwen4 level 5 score 78.8 (48/48, 8 slots), throughput 165.61 tokens/s; Apertus 8B screen resumed 12:06 (civic_apertus.log) | 21:10: Apertus 8B screen 36 of 48 | 22:10: Apertus 8B screen 42 of 48 | 23:10: Apertus 8B screen 47 of 48 | 23:22: Apertus 8B screen complete, level 5 score 2.12; nothing running | 23:35: Apertus 8B on the CivicReason leaderboard (1145ae3), pin moved; awaiting the user's cut to three | 19 Dec: Ripple dropped, three synthesizers fixed (Inkling, Qwen4, Muse), Qwen4 conditions moot (SELECTION Addendum 7); next SETUP-01 pinning | 19 Dec: three synthesizers pinned (configs/synthesizers.yaml, verify_pins ok), lineage defined (SELECTION Addendum 8); open: Inkling local level 5 screen | 20 Dec 08:30: local Inkling level 5 screen running (inkling_local_run.sh, log civic_inkling_local.log, clean pinned clone) | 09:31: Inkling local 1 of 48 | 10:31: Inkling local 4 of 48 | 11:31: Inkling local 9 of 48 | 20:40: Inkling local screen complete, level 5 score 64.6 (hosted 81.6); nothing running; awaiting user ruling on the three | 21:07: Inkling second-seed re-run queued behind the CivicReason session's Llama runs (inkling_resample_run.sh, log civic_inkling_resample.log) | 2026-12-21 07:03: Inkling second-seed re-run (seed 202) started after the Llama runs | 18:00: Inkling second seed 64.3 (first 64.6), not chance, the three stay; Addendum 10 | 21 Dec evening: user ruling, CivicReason leaderboard keeps the hosted Inkling score (no change there); awaiting A3 and C1 (recommendations given: close 01-12; Qwen4 training, Muse held-out) | user rulings: 01-12 closes on the level 5 screen (A3); pilot roles Qwen4 training, Muse held-out (C1); next A4 note, A5 summary, 01-09 plan revision | 01-12 closed: LEVEL5_SCREEN.md, 01-12-SUMMARY.md, 01-09 plan revised; next group B (plan 01-08), awaiting the user | group B: B1 to B5 done (models.lock.yaml, run_estimate.json, SETUP-01, amendment draft 7c4c6ca, 01-08 plan revised); STOPPED at B6, the user reviews the amendment before the tag | B6 review edits done (Suite E 140, TRAIN-02 35, seven families and 18 quarters in planning text, hardware options table in spec 6.2); still STOPPED at B6 for the user's approval before the tag
Resume file: .planning/phases/01-de-risking-spikes-and-setup/.continue-here.md
