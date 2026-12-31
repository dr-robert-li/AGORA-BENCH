# Plan 01-12: Dilemmas levels 8-10 redesign, shared build brief

Written 2026-12-14 by the orchestrator after the user approved the build ("yes, use parallel subagents where
possible") and accepted a single 64,000-token output cap. Every builder reads this first.

## What is being built

The search question of Dilemmas levels 8, 9 and 10 is replaced. The evidence and the recipe are in
`reports/Dilemmas redesign primary sources.md` (this repository). Read its sections "The revised recipe",
"One 64,000-token cap for every level" and "A two-stage pilot" before writing code. Every number in the recipe is a
starting value to be calibrated, so each one must be a named parameter in one table, never a literal in the code.

The item is a covering 0-1 program: choose the cheapest set of priced measures so that every figure reaches its
need. One figure belongs to one party. Each measure adds a positive whole amount to exactly two figures. Exactly
one set is cheapest. The answer is that set (all or nothing) plus its total cost.

Consequence the user has been told: at levels 8-10 the search question no longer runs a question type's own
dynamics inside the search (that black-box evaluation is what limited the old search to answers of 3-4 measures).
Every type asks the same kind of search in its own words; the type's own reasoning stays in its other question.

## Instance format (the contract between the new files)

A plain JSON-able dict, 0-based indices:

```python
inst = {
    "cost":  [612, 548, ...],                  # n positive whole numbers, three digits
    "moves": [[[0, 14], [3, 9]], ...],         # n entries; each is two [figure, amount] pairs, two different figures, amounts > 0
    "need":  [57, 61, 49, 66],                 # m positive whole numbers: the further amount each figure must gain
}
```

A set is a sorted list of measure indices. It is feasible when, for every figure, the amounts of its measures on
that figure add up to at least the need. Its cost is the sum of its measures' costs. Rows are in the order drawn;
nothing may sort them, because row position must carry no information.

## Files and owners (new files only in the first wave; nobody edits another builder's file)

| File (under `civicreason/dilemmas/`) | Owner | Contents |
|---|---|---|
| `exact.py`, `tests/test_exact.py` | exact | `solve`, `check`, `feasible`, `total` |
| `cover.py`, `stage0.py`, `tests/test_cover.py` | cover | parameter table, generator, rejection gates, heuristic portfolio, relaxation gate, per-item record, stage 0 harness |
| `covertext.py`, `probe.py`, `tests/test_covertext.py` | text | menu table, question text, answer parsing, outcome classes, score, table-reading probe items |
| `audit.py`, `tests/test_audit.py` | audit | signature battery, surface-feature classifier, reference-set share |
| `civicreason/run.py`, `score.py`, `batch.py`, `config.json`, SPEC.md, README.md, `tests/test_runner.py`, `tests/test_batch.py` | run | 64,000 cap, truncation rule, budget columns, reporting |

### `exact.py` interface (fixed; other builders code against it)

```python
class Budget(Exception): ...          # raised when node_budget is exceeded

def feasible(inst, chosen) -> bool
def total(inst, chosen) -> int

def solve(inst, margin=0, node_budget=None, near_cap=100000) -> dict
# {"best": [...],            the cheapest feasible set (sorted indices); None if no set is feasible
#  "cost": int,
#  "ties": int,              how many feasible sets have exactly the cheapest cost (1 = unique)
#  "near": [[cost, [...]], ...],  every inclusion-minimal feasible set with cost <= cheapest + margin, ascending by
#                                 (cost, set), the cheapest included; at most near_cap entries
#  "near_truncated": bool,
#  "nodes": {"find": int, "prove": int, "list": int},
#  "seconds": float}

def check(inst, node_budget=None) -> dict   # {"best", "cost", "ties"} by a DIFFERENT algorithm that shares no helper with solve
```

### `cover.py` interface (fixed)

```python
PARAMS = {8: {...}, 9: {...}, 10: {...}}      # every recipe number, per level; each level has bands "lead" and "contrast"
def draw(rng, level, band="lead", params=PARAMS) -> dict | None
# one attempt. Returns {"inst": inst, "best": [...], "cost": int, "record": {...}} or None; the reason for a
# rejection is counted in the dict passed as draw(..., rejected=counter)
def portfolio(inst) -> list[dict]             # one entry per heuristic: {"name", "set", "cost"}
def relaxation(inst) -> dict                  # {"value": float, "fractional": int, "rounded_up": [...]}
```

## Rules for every builder

- Python standard library only. The tests assert that no CivicReason file imports anything else.
- Levels 1 to 7 of both tiers must stay byte-identical. In the first wave nobody touches an existing module file
  except the run owner, who must not touch any generator. Baseline fingerprint:
  `experiments/spikes/synth/results/civic_hash_levels_1_7.json`; compare with
  `artifacts/spike/civic_hash17.py --compare <that file>` (run from the worktree with PYTHONPATH set to it).
- Everything is deterministic from the seed: no `hash()`, no set iteration order, no wall-clock in results.
- Plain, short code in the style of the files already there (docstrings that say what, not how; no classes where a
  function does; no configuration nobody asked for). One runnable check per piece of logic, in the named test file.
  Tests must be fast: the whole of a new test file in under about two minutes.
- Measure, do not assume: anything about speed, node counts or acceptance rates is reported as measured numbers.
- Run Python as `uv run --project /home/rli/Desktop/projects/AGORA-BENCH python ...` from your worktree.

## Progress logging (the session can drop at any moment; work must be resumable from disk and git)

- Work only in your own worktree and branch (given in your task). Commit each finished unit at once and push it
  (`git push -u origin <branch>`); pushes to the CivicReason repository are authorised. Commit messages in the style
  of the log (`feat(dilemmas): ...`, `test: ...`, `fix(...)`), with no `Co-Authored-By`, `Claude-Session` or
  `Generated-with` lines.
- After every commit, and before and after any job longer than about 5 minutes, append ONE line to
  `/home/rli/Desktop/projects/AGORA-BENCH/.planning/phases/01-de-risking-spikes-and-setup/.continue-here.md`
  in the form `[<your tag> HH:MM] done: <what, commit hash>. In progress: <what, log path>. Next: <exact next step>.`
  and commit only that file in AGORA-BENCH:
  `git -C /home/rli/Desktop/projects/AGORA-BENCH commit -q -m "docs(01-12): checkpoint, <tag> <what>" -- .planning/phases/01-de-risking-spikes-and-setup/.continue-here.md`
  (if git reports a lock, wait a few seconds and retry; never `git add -A` there). Do not edit other lines of that
  file and do not touch `.planning/STATE.md`.
- Long jobs run detached (`nohup setsid ...`) with output under
  `/home/rli/Desktop/projects/AGORA-BENCH/artifacts/spike/logs/`, and the log path goes into the checkpoint line
  before you poll. `artifacts/` is git-ignored: a measured number that matters goes into a tracked file
  (`experiments/spikes/synth/results/` in AGORA-BENCH, or your branch) and a commit before the next job starts.
- Host safety: a GPU pilot is running on this machine. CPU work is fine; keep to at most 4 worker processes, do not
  start or stop any container, do not touch the GPU, and do not read or print any `.env` file.
- No model calls and no spending in this wave.

## Report back

End with: what is committed (hashes), what was measured (numbers), what is not done, and anything in the recipe
that the code showed to be wrong or infeasible. Say plainly what you did not verify.

## Added 14 Dec: sixth builder [wire] (user: "At the same time clear out tests which are no longer relevant given the redesign")

| Files | Owner | Contents |
|---|---|---|
| `civicreason/dilemmas/engine.py`, the 13 type modules, `tests/test_civicreason.py` (Dilemmas parts), Dilemmas samples for levels 8-10 | wire | remove the old levels 8-10 search (code and tests), wire every type to `cover` / `covertext` |

Worktree `../CivicReason-wt-d`, branch `redesign` (the [text] builder's three files are already there). The [run]
builder may touch runner and scorer assertions in `tests/test_civicreason.py`; [wire] keeps to the Dilemmas tests.

## Added 14 Dec: seventh builder [size] (user: "accept the recommendation to resize")

The own (first) question of several Dilemmas types is smaller at levels 8-10 than at level 7, because the rows were
shrunk for the old play-out search. [size] brings every type's own question at levels 8-10 to at least level 7 scale.
Worktree `../CivicReason-wt-size`, branch `resize` (off `redesign` 8828d49). Files: the level 8-10 rows of the 13 type
modules, the Dilemmas level 8-10 samples, the Dilemmas tests only where a constant must follow. Levels 1-7 stay
byte-identical; the covering search item of a scenario must not change.

## Added 14 Dec: eighth builder [ladder] (user: "Approve the ladder table with the two adjustments")

The own question of every Dilemmas type grows across levels 8, 9, 10 (the user: "in anticipation that there will be
more powerful frontier models in the future"). The approved rows are in `.continue-here.md` under "[grow] design
survey DONE" and, runnable, in `experiments/spikes/synth/grow/rows.py` (CONFIGS[type]["final"]; delay "final3").
Adjustments: credibility gets a lighter ladder that stays under about 10 s per scenario; the five types without
evidence of bite (incentives, timing, robust, tradeoff, credibility) get their row ladders now and are noted as
candidates for a borrowed mechanic later. Worktree `../CivicReason-wt-grow`, branch `grow` (off `resize` 1b4ca1d).
Levels 1-7 stay byte-identical; the search item of a scenario does not change.
