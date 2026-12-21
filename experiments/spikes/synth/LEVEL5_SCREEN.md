# The level 5 screen: results note (plan 01-12)

Written 2026-12-21. Plan 01-12 closes on this screen (user ruling, 2026-12-21). The full record is
`SELECTION.md`, Addenda 4 to 10; the per-model files are `results/civic_<model>.json`, and
`results/civic_levels.csv` and `results/civic_modules.csv` hold the tables.

## What was run

CivicReason draft 0.3, level 5 only, one scenario per module (`--per-cell 1`): 48 requests, of which 42 are
scored questions (26 Dilemmas, 16 Foundations). Output cap 64,000 tokens, context window 128,000 tokens. Local
models ran as Q4_K_M GGUF files on llama.cpp build b13186. A reply that reaches the cap or gives no usable
answer scores zero.

## Result

| Synthesizer | Level 5 score | Dilemmas | Foundations | Cut off at the cap | Tokens/s (slots) | Run on |
|---|---:|---:|---:|---:|---:|---|
| `Qwen/Qwen4-35B-A3B` | 78.8 | 78.8 | 78.8 | 9.5% no answer in all | 166 (8) | pinned local file |
| `meta-models/Muse-Glimmer-30B` | 78.1 | 87.7 | 62.5 | 3% D, 28% F | 68 (8) | pinned local file |
| `thinkingmachines/Inkling-2-Mini` | 64.6 | 76.9 | 44.6 | 15 of 48 | 57 (8) | pinned local file |
| the same, sampling seed 202 | 64.3 | 76.9 | 43.8 | 13 of 48 | | pinned local file |
| the same, hosted (DeepInfra, fp4) | 81.6 | 88.5 | 70.4 | 7 of 48 | | hosted |

These three are the synthesizers, pinned in `configs/synthesizers.yaml`. Dropped after a level 5 score:
Ripple-65B-Preview (77.5 hosted; 13 tokens/s on 3 slots), gpt-oss-20b (15.1), Olmo-3.1-32B-Instruct (9.9),
Falcon-H1-34B-Instruct (4.9), Apertus-v1.5-8B (2.1), AI21-Jamba2-Mini (1.5), Trinity-Mini (0.7). Dropped as
too slow on this machine, without a full screen: Xing4.0-29B-A4B, Nanbeige4.3-33B, K2-Horizon-32B,
Seed-OSS-36B-Instruct, Apertus-v1.5-70B.

## What it shows

- A wide gap between the four models near 78 to 82 and everything else (15 and under). The choice of the
  three does not rest on small differences, except the cut of Ripple, which was made on speed.
- Where Inkling's local file answers it scores 97; its lower local score is replies that run to the cap. That
  repeats on a second sampling seed, so it is not sampling chance.

## What it does not show

- An order among the three. One scenario per cell and one seed give wide intervals (Foundations: 62 to 94 for
  Qwen4, 39 to 82 for Muse, 24 to 66 for local Inkling).
- Anything above level 5, or the benchmark's headline: no candidate was run on levels 6 to 10.
- Why local Inkling is below hosted Inkling: the 4-bit conversion or the provider's serving. Not established.
- Fitness for writing dialogues. The screen measures civic reasoning; agreement with Stages 1 to 3 of the
  selection procedure can only be tested later.

## Departures from plan 01-12 as written

| Plan | What happened |
|---|---|
| Task 4: freeze the specification as 1.0 and tag it | Not done. CivicReason is a separate repository at draft 0.3; the freeze is on its own roadmap |
| Task 5: full scored run on the 12 candidates | Five candidates ran levels 1 to 5; the rest ran level 5 only; five were stopped as too slow (user decisions, Addendum 5) |
| Pool of 12 fixed before the run | Apertus v1.5 8B and 70B were added and dropped; Qwen4-35B-A3B was admitted from outside the pool (Addenda 5 and 6) |
| Task 6: rank table with separability, validity evidence, second seed set | A pilot leaderboard and the tables above. A second seed exists for local Inkling only. No formal validity report |
| All candidates on local files | Inkling's and Ripple's first level 5 scores were hosted runs; Inkling was re-run on its pinned file (Addenda 9 and 10) |

The CivicReason leaderboard shows the hosted Inkling score and is not changed (user ruling, 2026-12-21).
