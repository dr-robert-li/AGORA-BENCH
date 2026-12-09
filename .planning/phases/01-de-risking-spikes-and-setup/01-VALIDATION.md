---
phase: "1"
slug: "de-risking-spikes-and-setup"
# status lifecycle: draft (seeded by plan-phase) → validated (set by validate-phase §6)
status: draft
nyquist_compliant: false
wave_0_complete: false
created: "2026-12-09"
---

# Phase 1 — Validation Strategy

> Per-phase validation contract for feedback sampling during execution. Source: `01-RESEARCH.md` § Validation Architecture.

---

## Test Infrastructure

| Property | Value |
|----------|-------|
| **Framework** | pytest 9.x (plain parametrised tests) |
| **Config file** | none — Wave 0 adds `[tool.pytest.ini_options]` to `pyproject.toml` with markers `gpu` and `slow` |
| **Quick run command** | `uv run --group router pytest router tests -q -m "not gpu and not slow"` |
| **Full suite command** | `uv run --group router pytest -q` (GPU tests need the `serve` / `train` groups on the GB10) |
| **Estimated runtime** | ~30 seconds (quick, CPU only) |

---

## Sampling Rate

- **After every task commit:** Run the quick run command
- **After every plan wave:** Run the full suite command on a machine with the relevant group installed
- **Before `/gsd-verify-work`:** Full suite green, spike results JSON present, GO/NO-GO record committed
- **Max feedback latency:** 30 seconds

---

## Per-Task Verification Map

Task IDs are assigned by the planner; this map is keyed by requirement until plans exist.

| Task ID | Plan | Wave | Requirement | Threat Ref | Secure Behavior | Test Type | Automated Command | File Exists | Status |
|---------|------|------|-------------|------------|-----------------|-----------|-------------------|-------------|--------|
| TBD | TBD | TBD | SETUP-01 | — | revisions pinned to 40-hex commits, files to sha256 | unit + script | `uv run pytest tests/test_models_lock.py -q && uv run python scripts/verify_models.py configs/models.lock.yaml` | ❌ W0 | ⬜ pending |
| TBD | TBD | TBD | SETUP-02 | — | N/A | git check | `git cat-file -t prereg-baseline` | ❌ W0 | ⬜ pending |
| TBD | TBD | TBD | SETUP-03 | — | N/A | unit | `uv run pytest tests/test_licences.py -q` | ❌ W0 | ⬜ pending |
| TBD | TBD | TBD | SETUP-04 | — | lockfile pins wheel versions | unit + shell | `uv lock --check && uv run pytest tests/test_seeds.py -q` | ❌ W0 | ⬜ pending |
| TBD | TBD | TBD | ROUT-01 | — | N/A | unit | `uv run pytest router/tests/test_graphs.py -q` | ❌ W0 | ⬜ pending |
| TBD | TBD | TBD | ROUT-02 | — | N/A | unit | `uv run pytest router/tests/test_weights.py -q` | ❌ W0 | ⬜ pending |
| TBD | TBD | TBD | ROUT-03 | — | N/A | unit | `uv run pytest router/tests/test_admission.py -q` | ❌ W0 | ⬜ pending |
| TBD | TBD | TBD | ROUT-04 | — | N/A | unit | `uv run pytest router/tests/test_scoring.py -q` | ❌ W0 | ⬜ pending |
| TBD | TBD | TBD | ROUT-05 | — | N/A | unit | `uv run pytest router/tests/test_settlement.py -q` | ❌ W0 | ⬜ pending |
| TBD | TBD | TBD | ROUT-06 | — | N/A | unit | `uv run pytest router/tests/test_warmstart.py -q` | ❌ W0 | ⬜ pending |
| TBD | TBD | TBD | ROUT-07 | — | N/A | unit | `uv run pytest router/tests/test_naive.py -q` | ❌ W0 | ⬜ pending |
| TBD | TBD | TBD | ROUT-08 | — | N/A | integration | `uv run pytest router/tests/test_toy_scenario2.py -q` | ❌ W0 | ⬜ pending |
| TBD | TBD | TBD | SPIKE-01 | — | servers bound to localhost; image pinned by digest | schema + run | `uv run pytest tests/test_spike_results.py -q` | ❌ W0 | ⬜ pending |
| TBD | TBD | TBD | SPIKE-02 | — | adapters loaded from local paths only | schema + run | `uv run pytest tests/test_spike_results.py -q` | ❌ W0 | ⬜ pending |
| TBD | TBD | TBD | SPIKE-03 | — | safetensors only | unit + gpu | `uv run pytest tests/test_compose.py -q` and `uv run pytest tests/test_d10.py -m gpu -q` | ❌ W0 | ⬜ pending |
| TBD | TBD | TBD | PILOT-01 | — | N/A | unit | `uv run pytest tests/test_pilot_data.py -q` | ❌ W0 | ⬜ pending |
| TBD | TBD | TBD | PILOT-02 | — | N/A | unit + gpu | `uv run pytest tests/test_pilot_adapter.py -q` | ❌ W0 | ⬜ pending |
| TBD | TBD | TBD | PILOT-03 | — | threshold committed before results | git-order + unit | `uv run pytest tests/test_pilot_gate.py -q` | ❌ W0 | ⬜ pending |

*Status: ⬜ pending · ✅ green · ❌ red · ⚠️ flaky*

---

## Wave 0 Requirements

- [ ] `pyproject.toml` (`package = false`; groups `router`, `train`, `serve`; pytest markers) and `uv.lock`
- [ ] `tests/` and `router/tests/` skeletons with shared fixtures (seed loader, toy params loader)
- [ ] `configs/seeds.yaml`, `configs/licences.yaml`, `configs/models.lock.yaml` (the last stays empty until the D-17 gate)
- [ ] `router/toy/params.yaml` plus hand-computed expected weights, committed before `test_toy_scenario2.py` runs
- [ ] `uv sync --group router`

---

## Manual-Only Verifications

| Behavior | Requirement | Why Manual | Test Instructions |
|----------|-------------|------------|-------------------|
| GB10 serving run produces real throughput numbers | SPIKE-01, SPIKE-02 | Needs the GPU and a served model; the automated test checks only the results schema | Run `uv run python -m experiments.spikes.serving.bench --config ...` on the GB10 and confirm the results JSON is written with `provisional: true` |
| Cloud H100/A100 re-run | SPIKE-01 | Needs rented hardware; tracked task, not a Phase 1 blocker (D-18) | Re-run the same harness on cloud before Phase 5 budgeting |
| Resolved lockfile review | SETUP-04 | The package legitimacy check flags every package on missing download counts | Read `uv.lock` once and confirm the resolved packages are the expected long-established ones |
| Licence terms per source | SETUP-03 | Terms must be read by a person | Open each source's licence page and record status in `configs/licences.yaml` |

---

## Validation Sign-Off

- [ ] All tasks have `<automated>` verify or Wave 0 dependencies
- [ ] Sampling continuity: no 3 consecutive tasks without automated verify
- [ ] Wave 0 covers all MISSING references
- [ ] No watch-mode flags
- [ ] Feedback latency < 30s
- [ ] `nyquist_compliant: true` set in frontmatter

**Approval:** pending
