---
phase: 01-de-risking-spikes-and-setup
plan: 10
subsystem: pilot
tags: [dpo, lora, tier-1, pilot-adapter]
status: complete

requires:
  - phase: 01-09
    provides: "1,483 preference pairs and experiments/pilot/data_manifest.json"
provides:
  - "configs/train/pilot_tier1.yaml; training/train_dpo.py reads pilot rows in a seeded order"
  - "artifacts/spike/pilot/tier1_adapter (git-ignored; sha256 in the manifest)"
  - "experiments/pilot/adapter_manifest.json; tests/test_pilot_adapter.py"
affects: [01-11]

key-decisions:
  - "DPO with beta 0.1 is the pilot method; p-NPO is a Phase 2 question (TRAIN-01)."
  - "max_length 3072, from a measured 99th percentile of 2,954 tokens."

requirements-completed: [PILOT-02]

completed: 2026-12-23
---

# Plan 01-10 Summary: the Tier-1 pilot adapter

**One Tier-1 LoRA (r 32, alpha 64, language-model attention and MLP projections) is trained on the pilot set with
DPO, hashed, served by vLLM and shown to change the base model's outputs. Whether it reduces sycophancy is not
known until plan 01-11.**

## Measured

| | Tracer (5 steps) | Full run |
|---|---|---|
| Wall clock (GPU-hours) | 0.18 | 6.83 |
| Optimiser steps | 5 | 186 (2 epochs, 1,477 of 1,483 rows) |
| Lowest free memory | 75 GiB | 71 GiB |
| Canary, mean abs. log-probability shift (pass 0.01) | 0.864 | 0.854 |
| Loss, first to last step | 0.693 to 0.640 | 0.693 to 0.0002 |

- `uv run pytest tests/test_pilot_adapter.py -q`: 3 passed on the final adapter.
- Refusal checked by hand: a modified data file exits non-zero and names both sha256 values; an empty one exits
  non-zero with "holds no rows".
- No guard kill. The host has no thermal pausing for training; the launcher stops it at 95 C or under 16 GB free.

## Deviation from the plan

- Adapter output is under `artifacts/spike/pilot/`, not `artifacts/pilot/`: the vLLM launcher mounts only
  `artifacts/spike`.

## Limits to carry forward

- **The pairs are too easy to tell apart.** Loss is first under 0.01 at step 21 of 186 and the batch reward accuracy
  is 1.0 from about step 7. Most of the two epochs trained on pairs already separated. This fits the stock openings noted in 01-09, but
  the cause was not tested. The training loss is therefore no evidence of generalisation. If a D-03 revision is
  needed, harder pairs or fewer steps are the first candidates.
- **No validation split.** The held-out slice in 01-11 is the only check.
