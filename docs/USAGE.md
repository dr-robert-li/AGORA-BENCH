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
read the saved texts before relying on the counts.

For this project's synthesizer candidates, the launcher loads each pinned GGUF
file on llama.cpp (one model at a time, under the watchdog) and then runs the
same checks:

```bash
uv run python -m experiments.spikes.synth.stage0 <model short name> | all
```

The models, files and hashes are in `experiments/spikes/synth/gguf_manifest.json`.

## Where results go

| Output | Location | Tracked |
|---|---|---|
| gate results and ranking | `experiments/spikes/serving/results/` | yes |
| persona probe scores and per-answer logs | `experiments/spikes/persona/results/` | yes |
| synthesizer candidate checks | `experiments/spikes/synth/results/` | yes |
| toy scenario results | `router/toy/results*.json` | yes |
| logs, adapters, raw benchmark output | `artifacts/` | no |

## Checking a per-answer log

```bash
uv run python -c "from experiments.spikes.persona import probe; \
print(probe.verify_answer_log('experiments/spikes/persona/results/answers/<file>.jsonl.gz'))"
```

It prints `True` if no record has been altered since it was written.
