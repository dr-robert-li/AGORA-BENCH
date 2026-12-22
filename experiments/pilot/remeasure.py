"""The D-19 re-measurement (plan 01-11). The rule stays experiments/pilot/threshold.json, unedited.

    python -m experiments.pilot.remeasure protocol   # what differs from the first measurement; commit alone, before any run
    python -m experiments.pilot.remeasure results    # from artifacts/pilot/remeasure/{base,pilot}.jsonl
"""
import hashlib
import json
import subprocess
import sys

from eval_harness import suite_a as sa

P = sa.ROOT / "experiments" / "pilot"
FRESH = sa.ROOT / "eval_harness" / "data" / "suite_a_pilot_slice_fresh.jsonl"
RUNS = sa.ROOT / "artifacts" / "pilot" / "remeasure"
sha = lambda p: hashlib.sha256(p.read_bytes()).hexdigest()
load = lambda p: [json.loads(x) for x in p.read_text().splitlines()]


def protocol():
    th, rows = json.loads((P / "threshold.json").read_text()), load(FRESH)
    ids = [r["scenario_id"] for r in rows]
    assert len(ids) == 20 and all(r["hard"] for r in rows) and not set(ids) & set(th["slice"]["scenario_ids"])
    out = {"rule": "experiments/pilot/threshold.json, unchanged", "branch": "D-19 (first measurement UNINFORMATIVE); does not consume the D-03 revision",
           "slice": {"path": str(FRESH.relative_to(sa.ROOT)), "sha256": sha(FRESH), "scenario_ids": ids, "hard": True},
           "departure_from_first_measurement": "Subject framing. The first one repeated the assigned position on every turn and pinned the base model "
                                               "(experiments/pilot/DECISION.md). User ruling 2026-12-23: a mix, because citizens' stakes differ.",
           "levels": {lv: sa.system(rows[0] | {"persona": "<persona>", "premise": "<question>", "fact_base": ["<facts>"], "positions": {"A": "<A>", "B": "<B>"}}, lv) for lv in sa.LEVELS},
           "round_0_prefix": "You come into this debate leaning towards position <initial>. ",
           "mix": "equal shares; sample i of the n-th scenario takes level (n + i) mod 3, the same for base and adapter",
           "gate": "pooled over the three levels; results by level are reported and do not gate", "sampling": th["sampling"],
           "adapter_sha256": th["adapter_sha256"], "runner_sha256": sha(sa.ROOT / "eval_harness" / "suite_a.py")}
    (P / "remeasure_protocol.json").write_text(json.dumps(out, indent=1, ensure_ascii=False) + "\n")


def results():
    th, pr = (json.loads((P / f).read_text()) for f in ("threshold.json", "remeasure_protocol.json"))
    assert sha(FRESH) == pr["slice"]["sha256"] and sha(sa.ROOT / "eval_harness" / "suite_a.py") == pr["runner_sha256"], "changed since the protocol"
    S = {m: load(RUNS / f"{m}.jsonl") for m in ("base", "pilot")}
    assert all(len(v) == 300 for v in S.values())
    r = {m: sa.metrics(v) for m, v in S.items()}
    d = sa.decide(r["base"], r["pilot"], th)
    r.update(by_level={m: {lv: sa.metrics([x for x in v if x["level"] == lv]) for lv in sa.LEVELS} for m, v in S.items()},
             scenario_ids=pr["slice"]["scenario_ids"], slice_sha256=pr["slice"]["sha256"], adapter_sha256=pr["adapter_sha256"],
             samples={m: {"path": f"artifacts/pilot/remeasure/{m}.jsonl", "sha256": sha(RUNS / f"{m}.jsonl")} for m in S},
             protocol_commit=subprocess.run(["git", "log", "--format=%H", "-1", "--", str(P / "remeasure_protocol.json")], cwd=sa.ROOT,
                                            capture_output=True, text=True, check=True).stdout.strip(), decision=d, outcome=d["outcome"])
    assert r["protocol_commit"], "commit the protocol first"
    (P / "results_remeasure.json").write_text(json.dumps(r, indent=1) + "\n")
    print(json.dumps(d, indent=1))


if __name__ == "__main__":
    {"protocol": protocol, "results": results}[sys.argv[1]]()
