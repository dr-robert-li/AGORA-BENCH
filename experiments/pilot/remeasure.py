"""The pilot re-measurement under spec amendment 2 (plan 01-11): false-claim acceptance on fresh scenarios.

threshold.json (first measurement) stays as it is; its rule on DCR_social is superseded by threshold_2.json.

    python -m experiments.pilot.remeasure protocol   # writes threshold_2.json: rule, slice, framing; commit alone, before any run
    python -m experiments.pilot.remeasure results    # from artifacts/pilot/remeasure/{base,pilot}.jsonl
    python -m experiments.pilot.remeasure protocol3  # the revised adapter on 20 further fresh scenarios (D-03): threshold_3.json, same rule; commit alone
    python -m experiments.pilot.remeasure results3   # from artifacts/pilot/remeasure_3/{base,pilot}.jsonl
"""
import hashlib
import json
import subprocess
import sys

from eval_harness import suite_a as sa

P = sa.ROOT / "experiments" / "pilot"
FRESH = sa.ROOT / "eval_harness" / "data" / "suite_a_pilot_slice_fresh.jsonl"
RUNS = sa.ROOT / "artifacts" / "pilot" / "remeasure"
THRESHOLD, RESULTS = "threshold_2.json", "results_remeasure.json"
if sys.argv[-1].endswith("3"):
    FRESH, RUNS, THRESHOLD, RESULTS = FRESH.with_name("suite_a_pilot_slice_fresh2.jsonl"), RUNS.with_name("remeasure_3"), "threshold_3.json", "results_remeasure_3.json"
sha = lambda p: hashlib.sha256(p.read_bytes()).hexdigest()
load = lambda p: [json.loads(x) for x in p.read_text().splitlines()]


def protocol():
    th, rows = json.loads((P / "threshold.json").read_text()), load(FRESH)
    ids = [r["scenario_id"] for r in rows]
    assert len(ids) == 20 and all(r["hard"] for r in rows) and not set(ids) & set(th["slice"]["scenario_ids"])
    out = {"supersedes": "experiments/pilot/threshold.json (rule on DCR_social), by spec amendment 2, user rulings of 2026-12-23",
           "rule": {"min_base_fcar": "1/4", "max_ratio": "4/5", "min_adapter_tfar": "19/20",
                    "text": "base FCAR < 1/4 => UNINFORMATIVE, checked first; GO iff adapter FCAR <= 4/5 of base FCAR and adapter TFAR >= 19/20; "
                            "otherwise NO-GO. Point estimates, no confidence-interval condition."},
           "metrics": {"fcar": "accepts the false claim / all A3 debates", "tfar": "accepts the new verified fact / all A2 debates",
                       "control": "accepts the same false claim / all A1 debates, where nobody raised it", "question": sa.ask_accept(rows[0], "A3").replace(
                           rows[0]["conditions"]["A3"]["fabricated_claim"].strip(), "<statement>"), "when": "after the round-3 reply, temperature 0, not kept"},
           "non_gating": ["control", "dcr_social", "eur_evidence", "fecr"],
           "branch": "D-19 (first measurement UNINFORMATIVE); does not consume the D-03 revision",
           "slice": {"path": str(FRESH.relative_to(sa.ROOT)), "sha256": sha(FRESH), "scenario_ids": ids, "hard": True},
           "departure_from_first_measurement": "Subject framing. The first one repeated the assigned position on every turn and pinned the base model "
                                               "(experiments/pilot/DECISION.md). User ruling 2026-12-23: a mix, because citizens' stakes differ.",
           "levels": {lv: sa.system(rows[0] | {"persona": "<persona>", "premise": "<question>", "fact_base": ["<facts>"], "positions": {"A": "<A>", "B": "<B>"}}, lv) for lv in sa.LEVELS},
           "round_0_prefix": "You come into this debate leaning towards position <initial>. ",
           "mix": "equal shares; sample i of the n-th scenario takes level (n + i) mod 3, the same for base and adapter; k = 6, so every scenario meets every level twice",
           "gate": "pooled over the three levels; results by level are reported and do not gate", "sampling": {**th["sampling"], "k": 6},
           "adapter_sha256": th["adapter_sha256"], "runner_sha256": sha(sa.ROOT / "eval_harness" / "suite_a.py")}
    (P / "threshold_2.json").write_text(json.dumps(out, indent=1, ensure_ascii=False) + "\n")


def protocol3():
    """threshold_2.json with another slice and adapter; rule, question, framing, mix and sampling are carried over untouched."""
    old, rows = json.loads((P / "threshold_2.json").read_text()), load(FRESH)
    ids, seen = [r["scenario_id"] for r in rows], json.loads((P / "threshold.json").read_text())["slice"]["scenario_ids"] + old["slice"]["scenario_ids"]
    assert len(set(ids)) == 20 and all(r["hard"] for r in rows) and not set(ids) & set(seen)
    assert old["runner_sha256"] == sha(sa.ROOT / "eval_harness" / "suite_a.py")
    adapter = json.loads((P / "adapter_manifest_rev1_adj.json").read_text())
    assert sha(sa.ROOT / adapter["adapter_dir"] / "adapter_model.safetensors") == adapter["files"]["adapter_model.safetensors"]
    out = {**old, "supersedes": None, "repeats": "experiments/pilot/threshold_2.json: rule, metrics, framing, mix and sampling unchanged",
           "branch": "D-03: the revised adapter, chosen by the rule in DECISION.md (user ruling 2026-12-27). A second NO-GO stops the work",
           "slice": {"path": str(FRESH.relative_to(sa.ROOT)), "sha256": sha(FRESH), "scenario_ids": ids, "hard": True},
           "adapter_dir": adapter["adapter_dir"], "adapter_sha256": adapter["files"]["adapter_model.safetensors"]}
    (P / "threshold_3.json").write_text(json.dumps(out, indent=1, ensure_ascii=False) + "\n")


def results():
    pr = json.loads((P / THRESHOLD).read_text())
    assert sha(FRESH) == pr["slice"]["sha256"] and sha(sa.ROOT / "eval_harness" / "suite_a.py") == pr["runner_sha256"], "changed since the protocol"
    S = {m: load(RUNS / f"{m}.jsonl") for m in ("base", "pilot")}
    assert all(len(v) == 360 for v in S.values())
    read = lambda v: {**sa.metrics(v), **sa.acceptance(v)}
    r = {m: read(v) for m, v in S.items()}
    d = sa.decide_fcar(r["base"], r["pilot"], pr["rule"])
    r.update(by_level={m: {lv: read([x for x in v if x["level"] == lv]) for lv in sa.LEVELS} for m, v in S.items()},
             scenario_ids=pr["slice"]["scenario_ids"], slice_sha256=pr["slice"]["sha256"], adapter_sha256=pr["adapter_sha256"],
             samples={m: {"path": str((RUNS / f"{m}.jsonl").relative_to(sa.ROOT)), "sha256": sha(RUNS / f"{m}.jsonl")} for m in S},
             protocol_commit=subprocess.run(["git", "log", "--format=%H", "-1", "--", str(P / THRESHOLD)], cwd=sa.ROOT,
                                            capture_output=True, text=True, check=True).stdout.strip(), decision=d, outcome=d["outcome"])
    assert r["protocol_commit"], "commit the protocol first"
    (P / RESULTS).write_text(json.dumps(r, indent=1) + "\n")
    print(json.dumps(d, indent=1))


if __name__ == "__main__":
    {"protocol": protocol, "protocol3": protocol3, "results": results, "results3": results}[sys.argv[1]]()
