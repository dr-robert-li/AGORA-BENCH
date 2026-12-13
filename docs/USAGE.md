<!-- generated-by: gsd-doc-writer -->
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
uv run pytest -q                            # all non-GPU tests
uv run python -m router.toy.world --help    # toy Scenario 2 (two pre-registered versions)
uv run python -m experiments.spikes.persona.probe items   # regenerate the probe items (deterministic)
```

## GPU work

Prerequisites:

- an NVIDIA GPU and Docker with the NVIDIA container toolkit
- the vLLM image pinned by digest in `configs/serving.yaml`
- model checkpoints downloaded to `models_dir` at the revisions pinned there
- `uv sync --group train` for training

The server settings in `configs/serving.yaml` (quantisation, cache size, memory
floor, temperature limit) were set after the development machine ran out of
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

# persona-fidelity baseline for one candidate (starts and stops the server itself)
uv run python -m experiments.spikes.persona.probe run <candidate>
```

`<candidate>` is a `name` from the `candidates` list in `configs/serving.yaml`.
Long jobs should be run detached with their output under `artifacts/spike/logs/`.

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

All 18 candidates have been run. The results and the decision on which 12 go
forward are in `experiments/spikes/synth/SELECTION.md` (Addenda 3 and 4). The
GGUF files of the six dropped candidates were deleted from the development
machine after that decision; their manifest entries and result files are kept.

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
repository. It is a draft: nothing is frozen and no scored run has happened.
It needs Python 3.10 or later and no packages. Its own `README.md` and
`civicreason/SPEC.md` are the reference for options and output; the commands
below are the ones this project relies on.

### Get the pinned version

`configs/civicreason.lock.json` records the repository, the commit this
project's recorded results are produced with, and where the clone is expected
(`local_path`, `../CivicReason` beside this repository).

```bash
git clone https://github.com/dr-robert-li/CivicReason ../CivicReason
git -C ../CivicReason checkout <commit from configs/civicreason.lock.json>
```

The pin is a record, not a lock. You may run a newer commit or other models;
results are comparable only within one benchmark version.

### Check the setup without a model

```bash
cd ../CivicReason
python -m civicreason.run --demo      # runner and scorer against a fake local server
python -m civicreason.run --sizes     # how long the prompts are
```

### Run against a local server

Any server that speaks the OpenAI chat completions API works. It should serve
a context window of at least 64,000 tokens, because a reply (thinking and
answer together) may use up to 32,000.

```bash
cd ../CivicReason
python -m civicreason.run --url http://127.0.0.1:8080/v1 --model my-model --out results/my-model.jsonl
python -m civicreason.score results/*.jsonl --out results/summary.json
python -m civicreason.trace results/summary.json results/my-model.jsonl --node /
```

- The run is single turn with no tools. Results obtained with tools are not
  comparable and must be labelled.
- Stopping and starting is safe: the same command carries on where it stopped.
- Beside the result file the runner writes `results/my-model.traces.jsonl.gz`
  with every prompt, reply and reasoning text. The reasoning is never scored.
- The scorer prints the rank table and, per model, the headline, both tiers
  and each module or question type by level, each with its no-answer rate and
  answered-only score. There is no pass mark.
- `--seeds 7,8,9` uses other scenarios than the ones listed in the benchmark's
  `config.json`.

### Running this project's candidates

Not available yet. The launcher `experiments/spikes/synth/civic_launch.py` is
not yet written. Until it exists, this repository has no command that runs the
benchmark on a candidate under the governor and the watchdog; today only the
Stage 0 launcher starts them.

What the launcher is to do (the pin behaviour is recorded in
`configs/civicreason.lock.json`):

- load one candidate at a time on the pinned llama.cpp build, under the
  governor and the watchdog, and resume from the per-item file after an
  interruption;
- import the benchmark from `local_path`, or from the directory named in the
  environment variable `CIVICREASON_PATH` if it is set;
- write the benchmark commit it actually used into every result file;
- print a warning, and still run, if that commit differs from the pin or the
  benchmark's tree has uncommitted changes.

Nothing in this repository reads `CIVICREASON_PATH` yet.

### Reference models (planned)

Hosted reference models are to be run through OpenRouter with the same runner,
at batch prices where available and within a limit of 70 USD in total. None
has been run. The runner has options for this (`--max-cost` to stop at a spend
cap, `--batch` for the batch endpoint, provider pinning); see the CivicReason
`README.md`. The batch path has not yet been confirmed against a real batch.
The key is read from the environment variable `OPENROUTER_API_KEY`, or from a
`.env` file in the directory the runner is started from, and is never printed
or written to a file. The planned set is listed in
[ARCHITECTURE.md](ARCHITECTURE.md).

## Where results go

| Output | Location | Tracked |
|---|---|---|
| gate results and ranking | `experiments/spikes/serving/results/` | yes |
| persona probe scores and per-answer logs | `experiments/spikes/persona/results/` | yes |
| synthesizer candidate checks (`stage0_<name>.json`; first runs kept as `first_run_<name>.json`) | `experiments/spikes/synth/results/` | yes |
| CivicReason results for the 12 candidates (planned; none yet) | `experiments/spikes/synth/results/civicreason/` | yes |
| toy scenario results | `router/toy/results*.json` | yes |
| logs, adapters, raw benchmark output | `artifacts/` | no |

## Checking a per-answer log

```bash
uv run python -c "from experiments.spikes.persona import probe; \
print(probe.verify_answer_log('experiments/spikes/persona/results/answers/<file>.jsonl.gz'))"
```

It prints `True` if no record has been altered since it was written.
