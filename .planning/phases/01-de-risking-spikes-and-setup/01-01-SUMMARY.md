---
phase: 01-de-risking-spikes-and-setup
plan: 01
subsystem: infra
tags: [uv, lockfile, pytorch-cu130, pytest, seeds, licences]

requires: []
provides:
  - "uv.lock pinning the router and train dependency groups (75 packages, torch 2.14.0+cu130 from the pytorch cu130 index)"
  - "Router group installed in .venv from the reviewed lock"
  - "configs/seeds.yaml with disjoint dev [0..9] and confirmatory [1001..1010] seeds"
  - "configs/licences.yaml with four sources, all status open"
  - "tests/test_seeds.py (validate()) and tests/test_licences.py"
affects: [01-02, 01-03, 01-04, 01-05, 01-06, router, toy, training, serving spikes]

actuals:
  tokens: 25798
  tasks: 3
  commits: 3
plan_head_before: e2aec0179441bc929325c284578193ae89af6c97f93c78362f766e77864e9929
plan_head_after: e4ec3db91761defa376c922f9214eef89fd3d9780608c5e4b67d2f50f1a375a8
commits: 3

tech-stack:
  added: [uv lockfile, numpy 2.5.5, pyyaml 6.0.4, pytest 9.2.0]
  patterns:
    - "Virtual uv project (package = false) with dependency groups; default group router"
    - "YAML configs read with yaml.safe_load only, list order preserved"
    - "Registry validation lives in the test module as validate(); no loader module"

key-files:
  created:
    - pyproject.toml
    - uv.lock
    - .gitignore
    - configs/seeds.yaml
    - configs/licences.yaml
    - tests/test_seeds.py
    - tests/test_licences.py
  modified: []

key-decisions:
  - "transformers upper bound left at <5.28: transformers 5.27.0 resolved against trl 1.19.0 and peft 0.22.0 without lowering"
  - "No serve group: vLLM runs from a digest-pinned container (plan 01-03)"
  - "Licence statuses stay open for all four sources; no person has read the terms yet (confirmation completes in Phase 4, LIC-01)"

requirements-completed: [SETUP-03, SETUP-04]

coverage:
  - id: D1
    description: "uv.lock is current and pins the router and train groups with torch from the cu130 index"
    requirement: SETUP-04
    verification:
      - kind: other
        ref: "uv lock --check && grep -q 'download.pytorch.org/whl/cu130' uv.lock && grep -q 'name = \"trl\"' uv.lock && grep -q 'name = \"pytest\"' uv.lock"
        status: pass
    human_judgment: false
  - id: D2
    description: "Seed registry has disjoint dev and confirmatory lists in file order; bad inputs are rejected"
    requirement: SETUP-04
    verification:
      - kind: unit
        ref: "tests/test_seeds.py"
        status: pass
    human_judgment: false
  - id: D3
    description: "Licence log tracks the four sources with an honest status each"
    requirement: SETUP-03
    verification:
      - kind: unit
        ref: "tests/test_licences.py"
        status: pass
    human_judgment: true
    rationale: "A test checks the log's shape. Whether each source's terms permit reuse needs a person to read them; all four are still open."
  - id: D4
    description: "User reviewed the resolved package list before the first install"
    verification: []
    human_judgment: true
    rationale: "Package legitimacy gate; the user replied approved at the Task 2 checkpoint."

duration: 18min
completed: 2026-12-09
status: complete
---

# Phase 1 Plan 01: Environment lock, seed registry and licence log Summary

**Locked 75-package uv environment (router + train groups, torch 2.14.0+cu130), a disjoint dev/confirmatory seed registry, and a four-source licence log with every source still open.**

## Performance

- **Duration:** about 18 min wall clock, including the wait at the Task 2 checkpoint (start time was not recorded precisely)
- **Completed:** 2026-12-09
- **Tasks:** 3 of 3 (Task 2 was the blocking-human checkpoint)
- **Files created:** 7

## Accomplishments

- `uv lock` resolved 75 packages without installing anything. torch 2.14.0+cu130 comes from the explicit `pytorch-cu130` index; the other 73 come from PyPI.
- The user reviewed the package list and replied "approved" before the first `uv sync`. `uv sync --locked` then installed only the router group (numpy, pyyaml, pytest and their dependencies).
- `configs/seeds.yaml` holds dev `[0..9]` and confirmatory `[1001..1010]`. `tests/test_seeds.py::validate()` rejects overlap, an empty list, a duplicate, a non-int seed, an extra key and a missing key, and the real file is asserted as exact ordered lists.
- `configs/licences.yaml` has the four sources at `open` with `confirmed_by: null`. `tests/test_licences.py` enforces the id set, the status vocabulary, `confirmed_by` on confirmed entries, notes on blocked entries and ISO `checked_on` dates.

## Task Commits

1. **Task 1: Lockfile and licence log** - `5976881` (feat)
2. **Task 2: Package and licence review** - checkpoint, no commit; user replied "approved" with no licence changes
3. **Task 3 RED: seed and licence tests** - `1efd5c9` (test); the real-registry test failed with FileNotFoundError before `seeds.yaml` existed
4. **Task 3 GREEN: seed registry** - `e4ec3db` (feat)

## Deviations from Plan

None - plan executed exactly as written. Two small points:

- Task 3 is `tdd="true"`, so it was committed as a RED test commit then a GREEN feat commit (3 commits in total, not 2).
- The transformers bound did not need lowering, so there is no resolution note to record.

## Issues Encountered

- **Protected-branch guard.** The first commit was refused because HEAD was on `main`, a protected branch with no `git.allow_default_branch_commits` override. The user chose to commit on `gsd/phase-01-de-risking-spikes-and-setup`; all three task commits are on that branch.

## Open Items for Review

- **Three licence URLs are unverified.** The plan gave a URL only for the Austin portal. The `url` values for `travis_county_parcels` (`https://www.tcadcentral.org/`), `abs_census_datapacks` (`https://www.abs.gov.au/census/find-census-data/datapacks`) and `brisbane_portal` (`https://www.data.brisbane.qld.gov.au/`) were written from the source names and not checked.
- **`httpx2` and `httpcore2` (2.18.1).** These look like look-alikes of `httpx` and `httpcore`. They enter the lock as dependencies of `huggingface-hub 2.6.0`. I flagged them at the checkpoint and did not verify them on PyPI; the user approved the list with that note in front of them.
- **Licences are not confirmed.** All four sources are `open`. SETUP-03 is met as a tracked log with honest statuses, and confirmation by a named person completes in Phase 4 (LIC-01).

## Known Stubs

None.

## Threat Flags

None. No new network endpoints, auth paths or trust-boundary file access beyond the plan's threat model. T-01-01 holds (no `yaml.load` or `unsafe_load` in the repo), T-01-02 holds (no tokens in any file; `.venv/` and `artifacts/` ignored), and T-01-SC was handled by the lock-then-review-then-install order.

## Next Phase Readiness

Ready for 01-02. Later plans install from this lock; `uv sync --group train` is left to plan 01-03.

## Self-Check: PASSED

- All seven created files exist; commits `5976881`, `1efd5c9` and `e4ec3db` are ancestors of HEAD.
- `uv lock --check` exits 0; `uv run pytest tests/test_seeds.py tests/test_licences.py -q` gives 9 passed; no empty directories outside `.git`, `.venv` and `artifacts`.
