"""PILOT-03: the rule was committed before the results, never edited, and the recorded decision follows from it."""
import json
import re
import subprocess
from pathlib import Path

import pytest

from eval_harness.suite_a import decide, decide_fcar

ROOT = Path(__file__).resolve().parents[1]
P = ROOT / "experiments" / "pilot"
TH, RES, RE2 = P / "threshold.json", P / "results.json", P / "results_remeasure.json"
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


@pytest.mark.skipif(not RE2.exists(), reason="no re-measurement ran")
def test_remeasurement_used_fresh_scenarios():
    th, res = json.loads(TH.read_text()), json.loads(RE2.read_text())
    assert not set(res["scenario_ids"]) & set(th["slice"]["scenario_ids"])
    pr = P / "threshold_2.json"
    assert res["outcome"] == decide_fcar(res["base"], res["pilot"], json.loads(pr.read_text())["rule"])["outcome"]
    commits = git("log", "--format=%H", "--", str(pr.relative_to(ROOT)))
    assert len(commits) == 1 and git("show", "--name-only", "--format=", commits[0]) == ["experiments/pilot/threshold_2.json"]
    if added(RE2):
        assert commits != added(RE2)
        subprocess.run(["git", "merge-base", "--is-ancestor", commits[0], added(RE2)[0]], cwd=ROOT, check=True)
    assert json.loads(pr.read_text())["slice"]["sha256"] == res["slice_sha256"]
