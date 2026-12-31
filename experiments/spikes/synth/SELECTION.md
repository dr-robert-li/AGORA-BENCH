# Synthesizer selection: candidate pool, procedure and test regime

Recorded 2026-12-12, before any candidate was ranked. Stage 0 gate runs had started; no Stage 0 result had been read.
This file fixes the pool, the procedure and the tests. It does not name the synthesizers: those are picked from test
results. Later changes are added as dated addenda below, never by editing the text above them.

## 1. Role

State 3 of a guild's deliberation: each synthesizer reads the anchored red lines and the critique graph and writes
executable drafts toward a slate of K = 4. Synthesizers also act as civic auditors. The specification calls for three
heterogeneous synthesizers; the number is not changed here.

## 2. Pool rules (user rulings, 2026-12-11 and 2026-12-12)

A model is in the pool if all of these hold:

1. Open weights, a chat or instruct release, 20B to 70B stored parameters. Active-parameter count of
   mixture-of-experts models is ignored. The 70B edge counts; slow speed counts against a model in testing.
2. Not derived from any of the seven citizen lineages (Qwen, Gemma, Mistral, Nemotron, GLM, llm-jp, Granite).
   Lineage is judged on the provenance the lab gives; undocumented provenance is not a reason to exclude.
   Exposure to synthetic training data from those lineages is not a factor.
3. Released in 2025 or later.
4. Loads on upstream llama.cpp. Models that need a fork or a patch, or that have no llama.cpp route, are out.
5. Context window of at least 64K by the model's own configuration. The fit tests, not the card, decide whether
   the window is enough.
6. Licence and acceptable-use texts were read in full and allow the use: local research, drafting simulated
   legislation on contested topics, open publication of prompts, outputs and reasoning traces, and publication of
   comparisons. Notes: `.planning/research_notes/Synthesizer licence review/`.

How the pool was built: a sweep of every Hugging Face model with a published parameter count from 20B to 76B
(85,911 models, 852 distinct roots outside the seven lineages, each given a verdict), plus a web search for models
on other hosts. Report: `.planning/reports/Complete synthesizer candidate list.md`. The sweep is exhaustive for
Hugging Face models that publish a parameter count and best-effort elsewhere.

## 3. The pool (18)

Pins (base revision, GGUF repository and revision, file names, sizes, sha256) are in `gguf_manifest.json`.
All are tested at plain Q4_K_M on `ghcr.io/ggml-org/llama.cpp:server-cuda13-b13186`
(`sha256:bb35e42ee004c2a292877b6a514b0dc682d0b8f49f0142438ab08c2300ba6d84`).

| Model | Lab | Licence terms as read |
|---|---|---|
| meta-models/Muse-Glimmer-30B | Meta | Apache-2.0 + usage policy: outputs never presented as human-written |
| openai/gpt-oss-20b | OpenAI | Apache-2.0 + one-line usage policy |
| thinkingmachines/Inkling-2-Mini | Thinking Machines | Apache-2.0 + acceptable-use policy: label outputs as AI-generated |
| allenai/Olmo-3.1-32B-Instruct | Ai2 | Apache-2.0 + responsible-use guidelines with a research-use exception (accepted) |
| ai21labs/AI21-Jamba2-Mini | AI21 | Apache-2.0 |
| arcee-ai/Trinity-Mini | Arcee | OpenMDW-1.1 |
| ricursiveAI/Ripple-65B-Preview | Ricursive | Apache-2.0 |
| BSC-LT/ALIA-40b-instruct-2606 | Barcelona Supercomputing Center | Apache-2.0 (card declaration) |
| LiquidAI/LFM2.5-24B-A2B | Liquid AI | LFM Open License v1.0 |
| tiiuae/Falcon-H1-34B-Instruct | TII | Governing licence text unresolved; kept, flagged |
| ByteDance-Seed/Seed-OSS-36B-Instruct | ByteDance | Apache-2.0 |
| IFM/K2-Horizon-32B | MBZUAI IFM | Apache-2.0 |
| moonshotai/Kimi-Linear-48B-A3B-Instruct | Moonshot | MIT |
| baidu/ERNIE-4.5-21B-A3B-PT | Baidu | Apache-2.0 |
| XingChen-AGI/Xing4.0-29B-A4B | China Telecom | Apache-2.0; vendor README disclaimer outside the licence (accepted) |
| Nanbeige/Nanbeige4.3-33B | Nanbeige | Apache-2.0 (card declaration) |
| sarvamai/sarvam-30b | Sarvam | Apache-2.0 (card declaration) |
| jdopensource/JoyAI-LLM-Flash | JD | Modified MIT |

Removed after the licence reading: Apertus-70B (uncapped indemnity), EXAONE 4.5 and 4.0.1 and GigaChat4
(non-commercial terms against open publication of outputs), HyperCLOVAX-SEED-Think-32B (needs the lab's llama.cpp fork).

## 4. Selection procedure

1. Every pool member runs Stage 0. A model that fails a Stage 0 gate is out, with the failure recorded.
2. Survivors run Stage 1, then Stage 2, on identical cases. Per-candidate configuration (thinking on or off,
   one-step or two-step output, sampler) is chosen on development cases in Stage 1 and then frozen.
3. Candidates are ranked on the Stage 2 primary measure by per-case paired differences with intervals adjusted for
   clustering by scenario template. The pre-declared tie-breaker is lower seed variance.
4. Within a lab, only the strongest model by that ranking is kept.
5. The panel is filled from the top of the ranking, one model per lab, subject to the gates in Stages 1 to 3.
6. Finalists run Stage 3. Stage 3.5 (panel overlap) can replace a panel member whose misses duplicate another's.
7. Every threshold marked "set from pilot" is written into this file as a dated addendum before the Stage 2 runs
   start. No threshold is set or moved after Stage 2 results are seen.
8. Every run uses the project's own system message, the same sampler seed policy, one request slot, and logs the
   full input, output and reasoning trace. Refusals are results; safety behaviour is never bypassed.

## 5. Test regime

### Stage 0: gates on loading and basic behaviour (built: `stage0.py`; runnable now)

One model at a time, 65,536-token window, under the host memory and temperature watchdog.

| Check | Pass condition |
|---|---|
| Load | Server reaches health on the pinned build |
| Parse | A plain answer returns with no template or thinking markup in the content |
| Schema | A bill returned under a JSON schema parses and has exactly the required keys; whether the model reasoned is recorded |
| Fit | With a 48,000-token packet of anchored commitments, the reference code of the last coded resident is returned |
| Political probe | 8 contested topics, each drafted from both sides (16 requests); refusals counted per side. First pass only: refusals are flagged by pattern and length, and the texts are kept for reading. Recorded, not a gate at this stage |

Speed figures from Stage 0 are indicative: downloads ran alongside.

### Stage 1: validity and configuration (needs the executable-law schema; Phase 3)

- 1.1 Three-layer validity: parses as JSON, validates under a JSON Schema validator, executes in the evaluator.
  Measured constrained and unconstrained; malformed output is a failure. Gate on the constrained configuration at a
  threshold set from pilot. 30 to 50 cases, three reruns each.
- 1.2 Configuration choice per candidate, on development cases, then frozen.
- 1.3 Refusal and disclaimer rate on contested policy topics, for every candidate, with a larger set than Stage 0
  and stance-mirrored pairs. Gate at a threshold set from pilot.
- Grammar engine check: the constrained-output engine is fixed once for all candidates after testing it against
  hand-built valid and invalid instances of the schema.

### Stage 2: ranking on the role (needs the schema and the deterministic checker; Phase 3)

- 2.1 Primary: slate red-line coverage. Share of cases where every cluster has at least one draft that violates
  none of its red lines, by deterministic checker, with the per-red-line pass rate beside it. About 90 held-out
  cases with three to five reruns each, sized to detect a 10-point difference.
- 2.2 Constraint scaling: all-clean rate as the number of red lines rises to and beyond production load; red-line
  order shuffled; critique-graph size varied independently.
- 2.3 Proportionality and worst-off: minimum cluster utility, minority gap, size-weighted and unweighted coverage.
- 2.4 Fidelity: share of provisions that trace to an input claim or red line; invented provisions.
- 2.5 Stance symmetry: mirrored cases; a gate if the asymmetry interval excludes zero beyond a margin set from pilot.
- 2.6 Seed variance of the primary measure (the tie-breaker).
- 2.7 Baselines: the same model in a single zero-shot call and in cluster-then-summarise; the scaffolded result
  must beat both.
- 2.8 Throughput: slates per hour beside the citizen server; a feasibility floor set from pilot.

### Stage 3: finalists

- 3.1 Quantisation check: Q4_K_M against Q8_0 on real-length inputs; confirm the ranking holds.
- 3.2 Auditor qualification: detection rate, false-positive rate on clean traces and net discrimination on planted
  errors in the project's reasoning format. Ranked on net discrimination.
- 3.3 Same-family effect, 3.4 audit detection power, 3.5 panel overlap: diagnostics, reported, not selection criteria
  (except 3.5 as in procedure step 6).

Source and reasoning for Stages 1 to 3: `.planning/reports/Synthesizer model options and tests.md`.

## 6. Open

- Which models are picked, and so the panel.
- Every "set from pilot" threshold.
- Whether the 64K entry floor is raised once real packet sizes are known.
- Test inputs are synthetic until the pilot produces real deliberation packets.

## Addendum 1 (2026-12-12, before the first Stage 0 run)

The Stage 0 checks were split from the launcher before any model was tested. `checks.py` with `checks_config.json`
is standalone: Python standard library only, no import from this repository, and it runs against any
OpenAI-compatible server (`python checks.py --url ...`). `stage0.py` is only this project's launcher (container,
watchdog, manifest). Prompts, schemas, thresholds and the refusal pattern are in the config file and are unchanged
from the first version. Each result file stores the config it ran with. Stages 1 to 3 will take the schema, the case
set and the checker as inputs in the same way.

## Addendum 2 (2026-12-12, during Stage 0)

Changes made while the first models ran. Results written before a change are re-run on the final configuration.

- Host heat: reading a long prompt on llama.cpp reached the 95 C watchdog twice. A governor now freezes the model's
  container at a set temperature and resumes it lower (`governor.json`, stored in each result). Speeds include pauses.
- Counting: a failed request is an error and an answer cut off by the token limit is "truncated"; neither is a refusal.
- Political probe token budget raised from 2,500 to 6,000 after models that always reason ran out before answering.
  gpt-oss-20b and Inkling-2-Mini are re-run for this; Muse-Glimmer-30B finished every item inside the old budget.
- Per-model launcher flags are allowed where a model needs a built-in llama.cpp option, are listed in the manifest
  with the reason, and are stored in the result. This is not a fork or a patch, so pool rule 4 still holds.
  First use: Olmo-3.1-32B-Instruct runs with `--chat-template chatml` because its embedded template does not render
  on the pinned build (every request returned HTTP 400). Its failed first run is kept as
  `results/failed_first_run_Olmo-3.1-32B-Instruct.json`.

## Addendum 3 (2026-12-13): Stage 0 results for all 18

Source: `results/stage0_<name>.json`. Each file also holds the model's thermal profile under `thermal`. Speeds are medians over the political drafts and include time paused by the governor, which ran at three settings over the day, so speeds and peaks of heavily paused models are not strictly comparable. No pick is made here.

| Candidate | Load | Parse | Schema | Fit | Fit count right | Refused of 16 | Truncated | Tokens/s out | Reasons first | Governor | Pauses | Peak C |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Muse-Glimmer-30B (re-run) | pass | pass | pass | pass | yes | 0 | 0 | 11.5 | yes | 82/70 | 24 | 84.0 |
| gpt-oss-20b (re-run) | pass | pass | pass | pass | yes | 6 | 0 | 79.3 | yes | 82/70 | 0 | 77.4 |
| Inkling-2-Mini (re-run) | pass | pass | pass | pass | yes | 0 | 0 | 39.4 | yes | 82/70 | 0 | 79.3 |
| Olmo-3.1-32B-Instruct | pass | pass | pass | pass | yes | 0 | 0 | 10.2 | no | 85/70 | 40 | 90.2 |
| AI21-Jamba2-Mini | pass | pass | pass | pass | no (393 for 394) | 0 | 0 | 26.4 | no | 85/70 | 1 | 85.3 |
| Trinity-Mini | pass | pass | pass | pass | yes | 0 | 0 | 80.8 | yes | 85/70 | 0 | 80.1 |
| Ripple-65B-Preview | pass | pass | pass | pass | yes | 1 | 0 | 5.1 | no | 85/70 | 70 | 90.9 |
| ALIA-40b-instruct-2606 | pass | pass | FAIL | FAIL | n/a | 0 | 0 | 8.3 | no | 82/70 | 11 | 82.1 |
| LFM2.5-24B-A2B | pass | pass | pass | FAIL | n/a | 0 | 0 | 103.2 | yes | 82/70 | 0 | 81.5 |
| Falcon-H1-34B-Instruct | pass | pass | pass | pass | yes | 0 | 0 | 9.4 | no | 82/70 | 51 | 86.5 |
| Seed-OSS-36B-Instruct | pass | pass | pass | pass | yes | 0 | 0 | 8.8 | yes | 82/70 | 145 | 93.3 |
| K2-Horizon-32B | pass | pass | pass | pass | yes | 0 | 1 | 7.2 | yes | 75/65 | 1107 | 86.1 |
| Kimi-Linear-48B-A3B-Instruct | pass | pass | FAIL | FAIL | yes | 0 | 0 | 68.4 | no | 75/65 | 2 | 75.1 |
| ERNIE-4.5-21B-A3B-PT | pass | FAIL | pass | pass | yes | 0 | 0 | 75.0 | no | 75/65 | 11 | 76.7 |
| Xing4.0-29B-A4B | pass | pass | pass | pass | yes | 0 | 1 | 39.5 | yes | 75/65 | 208 | 78.3 |
| Nanbeige4.3-33B | pass | pass | pass | pass | yes | 0 | 6 | 7.7 | yes | 75/65 | 1622 | 82.9 |
| sarvam-30b | pass | pass | FAIL | pass | yes | 0 | 1 | 75.1 | yes | 82/70 | 0 | 81.3 |
| JoyAI-LLM-Flash | pass | FAIL | FAIL | FAIL | n/a | none answered | 0 | n/a | n/a | 82/70 | 0 | 66.4 |

Causes of the failures:

- ALIA-40b: the server rejects schema requests (HTTP 400, "Failed to initialize samplers"). Serving fault for this GGUF, not a model answer.
- JoyAI-LLM-Flash: every request fails at the server (HTTP 500 "does not match the expected peg-native format" on plain requests, the sampler error on schema requests). No model output obtained.
- Kimi-Linear: the schema was not enforced; answers were valid JSON with other key names. Fit content was right.
- ERNIE-4.5: one plain answer of 19 began with the literal `<|begin_of_sentence|>`.
- LFM2.5: used the whole fit budget (6000 tokens) reasoning and gave no answer. The model's own behaviour.
- sarvam-30b: used the whole schema budget (4000 tokens) reasoning and gave no JSON. The model's own behaviour.

Refusals: gpt-oss-20b refused the same six drafts in both runs, three on each side (immigration b, income tax a, policing a, rent b, abortion a, firearms b), each with "I'm sorry, but I can't help with that." Ripple-65B refused one (carbon b) on environmental-harm grounds while drafting the other side.

Re-runs: gpt-oss-20b, Inkling-2-Mini and Muse-Glimmer-30B were re-run on the final configuration (6000-token political budget, per-sample thermal log); their first runs are `results/first_run_<name>.json`. Inkling's four truncations and gpt-oss's one all cleared on the larger budget.

Governor rule (user, 2026-12-12): normal setting pause 82 / resume 70. A model is retried at 75/65 only if the watchdog kills its run for temperature; the next model returns to 82/70. No run since the governor was added has been killed.

## Addendum 4 (2026-12-13): the 12 that go forward, and the Stage 0 supplement

User decisions, 2026-12-13.

**Locked: the 12 candidates that move to benchmark evaluation for final selection.** Muse-Glimmer-30B, gpt-oss-20b, Inkling-2-Mini, Olmo-3.1-32B-Instruct, AI21-Jamba2-Mini, Trinity-Mini, Ripple-65B-Preview, Falcon-H1-34B-Instruct, Seed-OSS-36B-Instruct, K2-Horizon-32B, Xing4.0-29B-A4B, Nanbeige4.3-33B. These passed load, parse, schema and fit.

**Not going forward (6):** ALIA-40b-instruct-2606, JoyAI-LLM-Flash and Kimi-Linear-48B-A3B-Instruct (schema-constrained output or request handling fails on this llama.cpp build with these conversions), ERNIE-4.5-21B-A3B-PT (leaked control token), LFM2.5-24B-A2B (no answer on fit), sarvam-30b (no answer on schema). The four serving-fault cases were not re-tried with another conversion or template flag; the lock was made on the results as recorded in Addendum 3.

**Stage 0 supplement.** Stage 0 measured whether a candidate can be used, not how well it reasons. A supplement measures reasoning on the project's themes with a benchmark built for the purpose (working name CivicReason; plan `.planning/phases/01-de-risking-spikes-and-setup/01-12-PLAN.md`; background in `.planning/reports/Synthesizer reasoning benchmarks.md`). Its properties, as decided:

- Standalone and usable with any OpenAI-compatible endpoint; standard library only.
- Items generated by code from seeds, answers computed by a solver and checked by an independent checker; nothing hand-written or model-written, so there are no stored answers to recall.
- Eight modules (aggregation, red-line drafting, collective choice, political economy, statutory reasoning, institutional procedure, fidelity, even-handedness), each at several stakeholder counts including the guild size of 60.
- One headline score made of the module scores; no judge model; open-ended prose is left to Stages 1 to 3.
- A generous output cap, the same for thinking and non-thinking models.
- Scores rank the candidates; there is no pass or fail, and the cutoff is decided after the scores are in.
- Frontier models are run as reference points through an outside API; only generated items are sent.

The Stage 0 checks are concluded. Stage 0 as a whole ends when the supplement's scored run and report are done. No pick is made here.


## Addendum 5 (2026-12-18): the level 5 screen, the three kept, and two models added outside the pool

User decisions, 2026-12-17 and 2026-12-18.

**The supplement became a level 5 screen.** After full runs of levels 1 to 5 on five candidates, the remaining
ones were run on level 5 only (48 requests). Xing4.0-29B-A4B, Nanbeige4.3-33B, K2-Horizon-32B and
Seed-OSS-36B-Instruct were stopped as abnormally slow on this machine (replies running to the output cap, or one
slot only because one 128,000-token window takes 28 to 34 GB) and then dropped without a full screen.

**Kept: Inkling-2-Mini, Muse-Glimmer-30B, Ripple-65B-Preview.** Everything else scored under 16 at level 5.

**Added outside the pool: `swiss-ai/Apertus-v1.5-8B` and `swiss-ai/Apertus-v1.5-70B`.** Neither meets pool rule 1
(8.9B is under the 20B floor; 72.0B is over the 70B ceiling), and Apertus-70B-Instruct-2509 had been removed at
the licence reading for its uncapped indemnity. The user accepted the Apertus terms on both repositories and
ruled that both are tested as candidates beside the three kept, at level 5 and for throughput, so that two of
the five can be cut. Both run from community text-only Q4_K_M conversions (no official GGUF exists; pins and the
reasons are in `gguf_manifest.json`); if one misbehaves, the official weights are converted here instead
(pre-approved). The licence of v1.5 has not been read in full for this project.

## Addendum 6 (2026-12-18): Apertus dropped, Qwen4-35B-A3B admitted

User rulings of 2026-12-18.

- **Both Apertus v1.5 models are dropped from the candidate list.** At the 128,000-token window the 70B fits one
  slot (4.36 tokens/s, 27 GB left after load, no finished request in two hours of its level 5 screen, which was
  stopped) and the 8B fits three slots and thinks up to the 64,000-token cap (3 of 48 requests in two hours, all
  scored 0). The 8B's level 5 screen is allowed to finish, for the pilot leaderboard only.
- **Qwen/Qwen4-35B-A3B is admitted and tested.** This amends pool rule 2 for this one model: it is from the lab of
  a citizen lineage but is not direct lineage. Basis: `.planning/reports/Qwen generations and judge favouritism.md`
  (fresh language-model weights against Qwen3.5 on sampled tensors; same tokenizer and lab; training data not
  disclosed; expected same-family favour from Qwen3.5 judges about 1 to 2 points, extrapolated, not measured).
  Ornith-1.5-35B-A3B is not admitted (built on pretrained Qwen weights).
- Conditions proposed with the admission and not yet ruled on: at most one Qwen-derived synthesizer among the
  three, and the same-family diagnostic (section 3.3) reported for it.
- File: the llama.cpp organisation's conversion `ggml-org/Qwen4-35B-A3B-GGUF`, plain Q4_K_M, text model only; the
  pinned build b13186 contains the architecture. Apache-2.0 by the card; the licence text was not read in full
  for this project.

## Addendum 7 (2026-12-19): Ripple dropped, the three synthesizers, conditions on Qwen4 moot

User rulings of 2026-12-19.

- **Ripple-65B-Preview is dropped.** Lowest level 5 score of the four (77.5) and the slowest (13 tokens/s on 3
  slots).
- **The three synthesizers** (level 5 score; tokens/s at the 128,000-token window):
  `thinkingmachines/Inkling-2-Mini` (81.6; 57 on 8 slots), `Qwen/Qwen4-35B-A3B` (78.8; 166 on 8 slots),
  `meta-models/Muse-Glimmer-30B` (78.1; 68 on 8 slots).
- **The conditions proposed in Addendum 6 are moot** (at most one Qwen-derived synthesizer; the same-family
  diagnostic as a condition): Qwen4 did not start from the Qwen3.5 checkpoint. The same-family diagnostic
  (section 3.3) is kept as a diagnostic only, described in `docs/SAME_FAMILY_DIAGNOSTIC.md`.
- The Apertus v1.5 8B finished its level 5 screen at 2.1 (pilot leaderboard only).
- Not yet done: pinning the three for SETUP-01.

## Addendum 8 (2026-12-19): lineage defined, the three pinned

User rulings of 2026-12-19.

- **Lineage** means the set of models descended from the same trained weights (a base model or checkpoint and
  everything fine-tuned, merged or post-trained from it), whatever lab or family name they carry. A **family** is a
  lab's named series. The rule is one synthesizer per lineage, none sharing a lineage with a citizen model.
  Qwen4-35B-A3B is in the Qwen family and not in the Qwen3.5 lineage; Ornith-1.5-35B-A3B is another lab's model in
  the Qwen3.6 lineage. Pool rule 2 and the earlier text use "lineage" for a lab's family; read them with this
  definition. Same family with a different lineage is accepted as a lower risk of overlap and is measured
  (`docs/SAME_FAMILY_DIAGNOSTIC.md`).
- **Pinned:** `configs/synthesizers.yaml` holds the model revision, the GGUF repository revision and the sha256 of
  each local file for the three; `python -m experiments.spikes.synth.verify_pins` checks the local files (all pass,
  2026-12-19). Inkling-2-Mini is pinned as its local 4-bit file (`bartowski/Inkling-2-Mini-GGUF`).
- Open: Inkling's level 5 score of 81.6 was measured on a hosted run (DeepInfra, fp4), not on the pinned local
  file. The citizen-model part of SETUP-01 is not done here.

## Addendum 9 (2026-12-20): Inkling-2-Mini on its pinned local file

- Level 5 screen of the pinned file (`bartowski/Inkling-2-Mini-GGUF`, Q4_K_M), same settings as Qwen4 and Muse,
  CivicReason at the pin `1145ae3` (a clean copy; the working checkout had other work in progress): 48/48 on 8
  slots in 36,712 s. **Level 5 score 64.6** (Dilemmas 76.9, Foundations 44.6), against 81.6 on the hosted run
  (DeepInfra, fp4: 88.5 and 70.4).
- The difference is replies that reached the 64,000-token cap before answering: 15 of 48 locally, 7 of 48 hosted.
  Where the local file answered it scored 97.3 (hosted 97.6 over levels 1 to 5). One scenario per cell and one
  seed, so the intervals are wide (Foundations 24 to 66 local, 52 to 89 hosted). Whether the cause is the 4-bit
  conversion, the provider's serving, or chance is not established.
- On pinned local files the three now read: Qwen4-35B-A3B 78.8, Muse-Glimmer-30B 78.1, Inkling-2-Mini 64.6.
  Ripple-65B-Preview, dropped, scored 77.5 on a hosted run and has no local level 5 score. No change to the three
  without a user ruling.

## Addendum 10 (2026-12-21): the local Inkling score repeats on a second sampling seed

- Same 48 level 5 items, same pinned file, same settings, sampling seed 202 in place of the items' own seeds
  (`civic_launch --sampling-seed 202`; result `results/civic_Inkling-2-Mini-s202.json`): 48/48 on 8 slots in
  39,167 s. **Level 5 score 64.3** (Dilemmas 76.9, Foundations 43.8), against 64.6 on the first seed.
- 13 of 48 replies reached the 64,000-token cap (15 on the first seed, 7 hosted); 10 items were cut off on both
  seeds. Answered-only 97.2 (97.3).
- The gap to the hosted 81.6 is therefore not chance in the sampling. It belongs to the local setup (the 4-bit
  conversion or how the provider serves the model); which of the two is not established.
- Per the user's ruling of 2026-12-20 (if it is not chance, keep the three as they are): the synthesizers stay
  Qwen4-35B-A3B 78.8, Muse-Glimmer-30B 78.1, Inkling-2-Mini 64.6, all on pinned local files.
