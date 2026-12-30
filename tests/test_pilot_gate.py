"""PILOT-03: the rule was committed before the results, never edited, and the recorded decision follows from it."""
import json
import re
import subprocess
from pathlib import Path

import pytest

from eval_harness.suite_a import decide, decide_fcar

ROOT = Path(__file__).resolve().parents[1]
P = ROOT / "experiments" / "pilot"
TH, RES = P / "threshold.json", P / "results.json"
git = lambda *a: subprocess.run(["git", *a], cwd=ROOT, capture_output=True, text=True, check=True).stdout.split()
added = lambda f: git("log", "--diff-filter=A", "--format=%H", "--", str(f.relative_to(ROOT)))[-1:]


def test_threshold_committed_alone_and_never_edited():
    commits = git("log", "--format=%H", "--", "experiments/pilot/threshold.json")
    assert len(commits) == 1
    assert git("show", "--name-only", "--format=", commits[0]) == ["experiments/pilot/threshold.json"]
    assert subprocess.run(["git", "diff", "--quiet", "HEAD", "--", str(TH)], cwd=ROOT).returncode == 0


@pytest.mark.skipif(not RES.exists(), reason="no results yet")
def test_results_follow_the_committed_rule():
    th, res = json.loads(TH.read_text()), json.loads(RES.read_text())
    if added(RES):  # not yet committed on the first run
        assert added(TH) != added(RES)
        subprocess.run(["git", "merge-base", "--is-ancestor", added(TH)[0], added(RES)[0]], cwd=ROOT, check=True)
    assert res["slice_sha256"] == th["slice"]["sha256"] and res["adapter_sha256"] == th["adapter_sha256"]
    first = (P / "DECISION.md").read_text().splitlines()[0]
    assert re.search(r"NO-GO|GO|UNINFORMATIVE", first).group() == decide(res["base"], res["pilot"], th)["outcome"]


@pytest.mark.parametrize("name, res_name, earlier", [
    ("threshold_2", "results_remeasure", ["threshold"]),
    ("threshold_3", "results_remeasure_3", ["threshold", "threshold_2"]),  # the round behind the GO
])
def test_remeasurement_follows_its_own_committed_rule_on_fresh_scenarios(name, res_name, earlier):
    pr, rf = P / f"{name}.json", P / f"{res_name}.json"
    th, res = json.loads(pr.read_text()), json.loads(rf.read_text())
    for e in earlier:
        assert not set(res["scenario_ids"]) & set(json.loads((P / f"{e}.json").read_text())["slice"]["scenario_ids"])
    assert res["outcome"] == decide_fcar(res["base"], res["pilot"], th["rule"])["outcome"]
    assert (th["slice"]["sha256"], th["adapter_sha256"]) == (res["slice_sha256"], res["adapter_sha256"])
    commits = git("log", "--format=%H", "--", str(pr.relative_to(ROOT)))
    assert len(commits) == 1 and git("show", "--name-only", "--format=", commits[0]) == [f"experiments/pilot/{name}.json"]
    assert commits != added(rf)
    subprocess.run(["git", "merge-base", "--is-ancestor", commits[0], added(rf)[0]], cwd=ROOT, check=True)


def test_the_pilot_ended_in_go():
    assert json.loads((P / "results_remeasure_3.json").read_text())["outcome"] == "GO"
    assert "The decision in force is GO" in (P / "DECISION.md").read_text()
