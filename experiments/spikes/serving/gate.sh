#!/bin/bash
# One GPU job per call, run detached by the caller: gate.sh <smoke|canary|c64|c500> <candidate>
# Host safety lives in server.py (BF16, 24 GiB KV cache, watchdog); this script only sequences jobs.
# Training needs Python.h for triton's launcher: apt-get download libpython3.12-dev; dpkg -x it to ~/.local/share/py312-headers.
set -u
cd "$(dirname "$0")/../../.."
cand=$2
A=artifacts/spike
H=$HOME/.local/share/py312-headers/usr/include
SRV="uv run python -m experiments.spikes.serving.server"
BENCH="uv run python -m experiments.spikes.serving.bench"
ADP="uv run --group train python -m experiments.spikes.serving.adapters"
case $1 in
  smoke)
    CPATH=$H/python3.12:$H:$H/aarch64-linux-gnu/python3.12 \
      uv run --group train python -m training.train_dpo --config configs/train/smoke.yaml --candidate "$cand" ;;
  canary)
    $SRV start --candidate "$cand" --adapter "trained=$A/smoke_adapters/$cand" --max-lora-rank 32 --max-loras 2 --max-cpu-loras 4 \
      && $SRV canary trained > "$A/logs/canary_$cand.json"
    rc=$?; $SRV stop; echo "done rc=$rc"; exit $rc ;;
  c64)
    [ -d "$A/adapters/$cand/dummy8" ] || $ADP make --candidate "$cand" --count 8 --out "$A/adapters/$cand/dummy8"
    $BENCH bench --candidate "$cand" --adapters-dir "$A/adapters/$cand/dummy8" --concurrency 64 --num-prompts 256 \
      --out-name "c64_8a_$cand" --max-lora-rank 32 ;;
  c500)
    [ -d "$A/adapters/$cand/base/a5" ] || $ADP make --candidate "$cand" --count 6 --out "$A/adapters/$cand/base"
    [ -d "$A/adapters/$cand/variants/v_pure_4" ] || $ADP variants --t1 "$A/adapters/$cand/base/a0" \
      --t2 "$A/adapters/$cand/base"/a{1,2,3,4,5} --out "$A/adapters/$cand/variants"
    $BENCH bench --candidate "$cand" --adapters-dir "$A/adapters/$cand/variants" --concurrency 500 --num-prompts 2000 \
      --out-name "c500_$cand" --max-lora-rank 128 --spike01 ${MAX_LORAS:+--max-loras $MAX_LORAS} ;;
esac
echo "done rc=$?"
