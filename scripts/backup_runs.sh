#!/bin/bash
# Save the git-ignored run data (transcripts, training pairs, judgements) to the private Hugging Face dataset. Safe to run again: only changed files are sent.
# It refuses when a file holds something private. The dataset stays private; making it public is the user's decision.
set -euo pipefail
cd "$(dirname "$0")/.."
R=iamchum/agora-bench-runs; A=artifacts/spike
BAD='/home/[a-z]+/|[A-Za-z0-9._-]+@(gmail|outlook|hotmail)\.|sk-or-|sk-ant-|hf_[A-Za-z0-9]{20}|Bearer [A-Za-z0-9]'
if grep -rlaE "$BAD" artifacts/pilot $A/civicreason $A/cover_stage0 $A/d10 --exclude='*.audit.txt' --exclude='*.gz'; then echo "private strings in the files above, nothing sent"; exit 1; fi
if find $A/civicreason -name '*.gz' -print0 | xargs -0 zcat | grep -qaE "$BAD"; then echo "private strings in a trace file, nothing sent"; exit 1; fi
hf repos create $R --type dataset --private --exist-ok >/dev/null
[ "$(hf datasets info $R --format json | python3 -c 'import json,sys; print(json.load(sys.stdin)["private"])')" = True ] || { echo "$R is not private, nothing sent"; exit 1; }
M="runs at $(git rev-parse --short HEAD)"
up() { hf upload $R "$1" "$2" --type dataset --commit-message "$M" "${@:3}" | tail -1; }
up docs/data/agora-bench-runs.md README.md
up eval_harness/data scenarios --include '*.jsonl'
up configs scenarios --include 'pilot_topics*.yaml'
up artifacts/pilot pilot --include '*.jsonl'
up $A/civicreason civicreason
up $A/cover_stage0 cover_stage0 --exclude '*.audit.txt'
up $A/d10 d10
echo "saved to $R"
