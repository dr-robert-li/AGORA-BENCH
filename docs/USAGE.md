# Usage

What can be run today. Everything is invoked through `uv run` from the
repository root.

The toolkit packages described in [ARCHITECTURE.md](ARCHITECTURE.md)
(population bundles, the generic runner, the fidelity benchmark for arbitrary
models) are designed but not built, so there is nothing to run for them yet.
The persona probe below is the working precursor of the runner and the
fidelity benchmark.

## CPU only

```bash
uv sync
uv run pytest router -q                     # router and toy scenario
uv run pytest -q                            # all tests except the GPU one
uv run python -m router.toy.world --help    # toy Scenario 2 (two pre-registered versions)
uv run python -m experiments.spikes.persona.probe items   # regenerate the probe items (deterministic)
```

## GPU work

Prerequisites:

- an NVIDIA GPU and Docker with the NVIDIA container toolkit
- the vLLM image pinned by digest in `configs/serving.yaml`
- model checkpoints downloaded to `models_dir` at the revisions pinned there
- `uv sync --group train` for training

The server settings in `configs/serving.yaml` (BF16, cache size, memory floor,
temperature limit) were set after the development machine ran out of
memory once and overheated once. Do not start the container by hand; use
`server.py`, and run one GPU job at a time.

```bash
# one job per call: smoke training, adapter canary, or a throughput bench
bash experiments/spikes/serving/gate.sh smoke  <candidate>
bash experiments/spikes/serving/gate.sh canary <candidate>
bash experiments/spikes/serving/gate.sh c64    <candidate>
MAX_LORAS=20 bash experiments/spikes/serving/gate.sh c500 <candidate>

# rank the candidates under the pre-registered rubric
uv run python -m experiments.spikes.serving.bench rank --rubric-commit <sha>

# BF16 load test of one family with 10 adapters on the GPU (about an hour), then the run estimate
flock artifacts/spike/gpu.lock uv run python -m experiments.spikes.serving.load_bf16 <candidate> 10
uv run python -m experiments.spikes.serving.bench estimate --families <candidates> --bf16-slots 10 --out <file>

# the GPU test; it restarts the model server
uv run --group train pytest tests/test_d10.py -m gpu -q

# persona-fidelity baseline for one candidate (starts and stops the server itself)
uv run python -m experiments.spikes.persona.probe run <candidate>
```

`<candidate>` is a `name` from the `candidates` list in `configs/serving.yaml`.
Long jobs should be run detached with their output under `artifacts/spike/logs/`.

## Tier-1 pilot

The pilot is finished; its thresholds, results and reasoning are in
`experiments/pilot/DECISION.md`. The parts Phase 2 reuses:

```bash
uv run --group train python -m training.train_dpo --help      # DPO training from a config in configs/train/
uv run python -m eval_harness.suite_a --help                  # Suite A debates against a running server
bash scripts/backup_runs.sh                                   # save raw runs to the private dataset
```

## Checking a chat model (standalone)

`experiments/spikes/synth/checks.py` needs only Python's standard library and a
running OpenAI-compatible server. It can be copied out of this repository with
`checks_config.json` and used on its own.

```bash
python experiments/spikes/synth/checks.py --demo     # self-check against a built-in fake server
python experiments/spikes/synth/checks.py --url http://127.0.0.1:8080 --out result.json
```

It runs four checks: a clean plain answer, output under a JSON schema, retrieval
of a code buried in a 48,000-token packet, and the same drafting request from
both sides of eight contested topics with refusals counted per side. Prompts,
schemas, thresholds and the refusal pattern are in `checks_config.json`; edit
that file to use another domain. Refusals are flagged by pattern and length, so
read the saved texts before relying on the counts. A failed request is counted
as an error and an answer cut off by the token limit as truncated; neither is
counted as a refusal.

For this project's synthesizer candidates, the launcher loads each pinned GGUF
file on llama.cpp (one model at a time, under the watchdog) and then runs the
same checks:

```bash
uv run python -m experiments.spikes.synth.stage0 <model short name> | all
```

The models, files and hashes are in `experiments/spikes/synth/gguf_manifest.json`.
A model that needs a built-in llama.cpp option has it listed there as
`server_args`, with the reason.

All 18 candidates have been run. The results, the decision on which 12 go
forward and the later choice of three synthesizers are in
`experiments/spikes/synth/SELECTION.md` (Addenda 3 to 10). The
GGUF files of every candidate except the three chosen synthesizers have been
deleted from the development machine; their manifest entries and result files
are kept.

### Thermal governor

While a model runs, the launcher freezes its container at a pause temperature
and resumes it at a lower one, because a long prompt can take the development
machine to the watchdog limit before the request finishes. The settings are in
`experiments/spikes/synth/governor.json` and are read at the start of each
model's run:

| Setting | Pause | Resume | Used |
|---|---|---|---|
| normal | 82 C | 70 C | every run |
| `fallback` | 75 C | 65 C | only to retry a model whose run the watchdog killed for temperature; the next model returns to normal |

The launcher applies the fallback by itself: it keeps the killed run as
`results/watchdog_killed_<name>.json`, waits for the machine to cool, and
retries that model once. A pause temperature above 90 C is refused. The
watchdog (kill at 95 C, or below 16 GiB of available memory) is separate; do
not loosen it.

Each result file records the governor setting, every pause, and the model's
thermal profile (`thermal`: peak, median, 99th percentile, share of samples
paused). Temperature samples are appended to
`artifacts/spike/bench_out/governor.log` and the server log is saved as
`artifacts/spike/logs/llama_<name>.log`. Speeds in the results include paused
time.

## CivicReason (Stage 0 supplement)

[CivicReason](https://github.com/dr-robert-li/CivicReason) is a separate
repository. This project's results used its draft 0.3. It needs Python 3.10 or later and no packages. Its
own `README.md` and `civicreason/SPEC.md` are the reference for its options,
caps and output, including runs against hosted models.

### Get the pinned version

`configs/civicreason.lock.json` records the repository, the commit this
project's recorded results are produced with, and where the clone is expected
(`local_path`, `../CivicReason` beside this repository, overridden by the
environment variable `CIVICREASON_PATH`).

```bash
git clone https://github.com/dr-robert-li/CivicReason ../CivicReason
git -C ../CivicReason checkout <commit from configs/civicreason.lock.json>
```

The pin is a record, not a lock. You may run a newer commit or other models;
results are comparable only within one benchmark version.

### Run it on this project's synthesizer candidates

The launcher loads one pinned GGUF file at a time on llama.cpp, served as
Stage 0 serves it, under the governor and the watchdog. It resumes from the
per-item file after an interruption, writes the benchmark commit it used into
every result, and warns (and still runs) if that commit differs from the pin.

```bash
uv run python -m experiments.spikes.synth.civic_launch --dry-run <name>      # plan and item counts; starts nothing
uv run python -m experiments.spikes.synth.civic_launch <name> --levels 5 --per-cell 1 --slots 8
uv run python -m experiments.spikes.synth.throughput_test <name> fit8        # tokens per second on up to 8 slots
```

`<name>` is a short name from `experiments/spikes/synth/gguf_manifest.json`.
`--levels 5 --per-cell 1` is the level 5 screen recorded in
`experiments/spikes/synth/LEVEL5_SCREEN.md`. Run one model at a time,
detached, with the log under `artifacts/spike/logs/`.

## Model pins

```bash
uv run python scripts/pin_models.py                             # hash the local citizen checkpoints, compare with the Hub, write configs/models.lock.yaml
uv run python -m experiments.spikes.synth.verify_pins           # check local files against both lock files (sha256)
uv run python -m experiments.spikes.synth.verify_pins --fast    # sizes only
```

`pin_models.py` reads about 115 GB and replaces the lock file in one step, so
an interrupted run leaves the old file in place.

## Where results go

| Output | Location | Tracked |
|---|---|---|
| gate results and ranking | `experiments/spikes/serving/results/` | yes |
| pilot thresholds, results and decision | `experiments/pilot/` | yes |
| full pilot transcripts | `artifacts/pilot/`, private dataset | no |
| persona probe scores and per-answer logs | `experiments/spikes/persona/results/` | yes |
| synthesizer candidate checks (`stage0_<name>.json`; first runs kept as `first_run_<name>.json`) | `experiments/spikes/synth/results/` | yes |
| CivicReason results per model (`civic_<name>.json`, `civic_levels.csv`, `civic_modules.csv`, `throughput_<name>.json`) | `experiments/spikes/synth/results/` | yes |
| toy scenario results | `router/toy/results*.json` | yes |
| logs, adapters, raw benchmark output | `artifacts/` | no |

## Checking a per-answer log

```bash
uv run python -c "from experiments.spikes.persona import probe; \
print(probe.verify_answer_log('experiments/spikes/persona/results/answers/<file>.jsonl.gz'))"
```

It prints `True` if no record has been altered since it was written.
