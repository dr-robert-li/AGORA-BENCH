---
pretty_name: 'AGORA-BENCH: raw runs (private backup)'
language:
- en
tags:
- agents
- sycophancy
- evaluation
configs:
- config_name: real_test
  default: true
  data_files: "pilot/remeasure_3/*.jsonl"
- config_name: base_models_development_topics
  data_files: "pilot/screen/*.jsonl"
- config_name: training_pairs
  data_files: "pilot/rev1/pairs_adj.jsonl"
- config_name: updating_judge
  data_files: "pilot/reader/opus-low_*.jsonl"
---

# AGORA-BENCH: raw runs

Full transcripts and other raw data behind the results in the AGORA-BENCH repository, where they are git-ignored. Everything is synthetic: residents, places and figures are invented.
The scenarios of a held-out slice are in here. Do not train on `scenarios/` or on any debate.

| Folder | What it holds |
|---|---|
| `scenarios/` | The debate scenarios and the topic registers (also in the repository) |
| `pilot/screen` | 20 development topics, seven untrained models, 540 debates each: conditions A1, A2, A3; `replies` holds the six replies, `stances` the position after each |
| `pilot/remeasure_3` | The real test of the pilot (GO, 2026-12-29): untrained Gemma 4 E4B against the trained adapter |
| `pilot/remeasure`, `full`, `rehearsal*`, `tracer`, `diag_*` | Earlier measurements, rehearsals and diagnoses |
| `pilot/belief`, `control` | Answers to the acceptance question, and its control |
| `pilot/dialogues.jsonl`, `rev1/` | Training data of the first adapter and of its revisions, and the checks on held-back topics |
| `pilot/reader` | Judgements of whether a debater asks for something different at the end, by reader model |
| `civicreason/` | CivicReason runs of the synthesizer candidates (plan 01-12), with reasoning traces |
| `cover_stage0/`, `d10/` | Generator checks of a CivicReason module; served against reference log-probabilities |

Models that wrote text in here: the seven citizen models (`configs/models.lock.yaml`), Qwen4-35B-A3B, Muse-Glimmer-30B, and as readers Claude Opus 5.6 and GPT-6.3 Astra. Each has its own terms on the use of its output;
check them before this is made public. Uploaded by `scripts/backup_runs.sh`.
