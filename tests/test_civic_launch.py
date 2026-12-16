"""The CivicReason launcher against a temporary fake benchmark checkout: lock handling, the dry run, and the run,
resume and watchdog-fallback bookkeeping with the server stubbed out. No container, no request, no GPU."""
import hashlib
import json
import subprocess
import sys
import types

import pytest

from experiments.spikes.synth import civic_launch, stage0

FAKE_RUN = '''
import hashlib, json
from pathlib import Path
CONFIG = {"spec_version": "fake", "max_tokens": 64000}
def build_items():
    return [{"id": f"m/{lv}/{s}/q0", "module": "m", "level": lv, "seed": s, "prompt": f"p{lv}{s}"} for lv in (1, 2) for s in (101, 102)]
def subset(items, tiers=None, modules=None, levels=None, per_cell=None):
    return [i for i in items if (not levels or i["level"] in levels) and (per_cell is None or i["seed"] < 101 + per_cell)]
def done_ids(out):
    return {json.loads(ln)["id"] for ln in Path(out).read_text().splitlines()} if Path(out).exists() else set()
def run(items, url, model, out, before=None, concurrency=1):
    Path(out).parent.mkdir(parents=True, exist_ok=True)
    sent = 0
    for it in items:
        if it["id"] not in done_ids(out):
            before(it["id"])
            with open(out, "a") as f:
                f.write(json.dumps({"id": it["id"], "url": url, "concurrency": concurrency, "prompt_sha256": hashlib.sha256(it["prompt"].encode()).hexdigest()}) + "\\n")
            with open(Path(out).with_suffix(".traces.jsonl.gz"), "ab") as f:
                f.write(b"trace")
            sent += 1
    return sent
'''
FAKE_SCORE = '''
import json
from pathlib import Path
def load(path):
    return {r["id"]: r for r in map(json.loads, Path(path).read_text().splitlines())}
def summarize(rows):
    return {"items": len(rows)}
'''
FAKE_TRACE = '''
from pathlib import Path
def path_for(out):
    return Path(out).with_suffix(".traces.jsonl.gz")
'''


@pytest.fixture
def bench(tmp_path, monkeypatch):
    """A fake benchmark checkout with one commit, a lock pinning it, and the launcher's output directories under tmp_path."""
    repo = tmp_path / "FakeReason"
    (repo / "civicreason").mkdir(parents=True)
    for name, text in (("__init__", ""), ("run", FAKE_RUN), ("score", FAKE_SCORE), ("trace", FAKE_TRACE)):
        (repo / "civicreason" / f"{name}.py").write_text(text)
    (repo / ".gitignore").write_text("__pycache__/\n")
    git = lambda *a: subprocess.run(["git", "-C", str(repo), "-c", "user.name=t", "-c", "user.email=t@example.invalid", "-c", "commit.gpgsign=false", *a],
                                    check=True, capture_output=True, text=True).stdout.strip()
    git("init", "-q")
    git("add", ".")
    git("commit", "-q", "-m", "fake benchmark")
    lock = tmp_path / "lock.json"
    lock.write_text(json.dumps({"repository": "https://example.invalid/FakeReason", "commit": git("rev-parse", "HEAD"), "local_path": str(repo)}))
    monkeypatch.delenv("CIVICREASON_PATH", raising=False)
    monkeypatch.setattr(civic_launch, "LOCK", lock)
    monkeypatch.setattr(civic_launch, "ART", tmp_path / "art")
    monkeypatch.setattr(civic_launch, "RESULTS", tmp_path / "results")
    monkeypatch.setattr(stage0, "URL", "http://127.0.0.1:9")  # nothing listens there: no test can reach a real server
    monkeypatch.setattr(sys, "path", list(sys.path))
    yield types.SimpleNamespace(repo=repo, lock=lock, git=git, tmp=tmp_path)
    for m in [m for m in sys.modules if m.split(".")[0] == "civicreason"]:
        del sys.modules[m]


def test_lock_is_a_record_not_a_refusal(bench, monkeypatch, capsys):
    pin = json.loads(bench.lock.read_text())["commit"]
    path, info = civic_launch.checkout(bench.lock)
    assert path == bench.repo and (info["commit"], info["pinned_commit"], info["matches_pin"], info["dirty"]) == (pin, pin, True, False)
    assert capsys.readouterr().err == ""
    (bench.repo / "civicreason" / "run.py").write_text(FAKE_RUN + "# edited\n")
    assert civic_launch.checkout(bench.lock)[1]["dirty"] is True and "uncommitted changes" in capsys.readouterr().err
    bench.git("commit", "-q", "-am", "newer")
    info = civic_launch.checkout(bench.lock)[1]
    err = capsys.readouterr().err
    assert info["matches_pin"] is False and info["dirty"] is False and info["commit"] == bench.git("rev-parse", "HEAD") != pin
    assert "warning" in err and pin in err and info["commit"] in err
    other = bench.tmp / "elsewhere"
    monkeypatch.setenv("CIVICREASON_PATH", str(other))  # the environment variable wins over the lock's local_path
    with pytest.raises(SystemExit, match="no CivicReason checkout"):
        civic_launch.checkout(bench.lock)
    (other / "civicreason").mkdir(parents=True)
    (other / "civicreason" / "run.py").write_text("")
    path, info = civic_launch.checkout(bench.lock)  # not a git checkout: the version is unknown and says so
    assert path == other and info["commit"] is None and info["matches_pin"] is False and "warning" in capsys.readouterr().err


def test_dry_run_prints_the_plan_and_starts_nothing(bench, monkeypatch, capsys):
    def never(*a, **k):
        raise AssertionError("the dry run must not touch docker or wait")
    for mod, name in ((civic_launch, "_docker"), (stage0, "_docker"), (stage0, "start"), (civic_launch.time, "sleep")):
        monkeypatch.setattr(mod, name, never)
    civic_launch.main(["--all", "--dry-run", "--levels", "1", "--per-cell", "1"])
    io = capsys.readouterr()
    assert io.err == "" and "'levels': [1], 'per_cell': 1" in io.out and json.loads(bench.lock.read_text())["commit"] in io.out
    plans = [ln for ln in io.out.splitlines() if "items selected" in ln]
    assert [p.split(":")[0] for p in plans] == list(civic_launch.LOCKED) and all("1 of 4 items selected, 0 on record, 1 to send" in p for p in plans)
    assert str(bench.tmp / "art" / "civicreason" / "gpt-oss-20b" / "gpt-oss-20b.traces.jsonl.gz") in io.out
    assert str(bench.tmp / "results" / "civic_gpt-oss-20b.json") in io.out
    assert not (bench.tmp / "art").exists() and not (bench.tmp / "results").exists(), "nothing is written"
    for bad in (["sarvam-30b", "--dry-run"], ["--dry-run"], ["gpt-oss-20b", "--dry-run", "--levels", "9"]):  # not locked; no model; no items
        with pytest.raises(SystemExit):
            civic_launch.main(bad)


def test_run_resumes_and_falls_back_after_a_watchdog_kill(bench, monkeypatch, capsys):
    """Server stubbed out. The first run dies before its third item with a watchdog heat kill on record: the rows are
    kept, the launcher cools down and resumes the same model on the fallback governor row, and both runs are recorded."""
    starts, sleeps, calls, kills = [], [], [], [True, False]
    docker = lambda *a, **k: calls.append(a) or types.SimpleNamespace(stdout="", stderr="", returncode=0)

    def pace(name):
        if len(starts) == 1 and name == "m/2/101/q0":
            raise RuntimeError(f"server container stopped before '{name}'")
    for mod, name, fake in ((civic_launch, "_docker", docker), (stage0, "_docker", docker), (stage0, "start", lambda *a: starts.append(a) or True),
                            (stage0, "governor", lambda g, events, stop: None), (stage0, "pace", pace), (stage0, "hottest", lambda: 40.0),
                            (stage0, "thermal_profile", lambda t0, t1: {"from": t0, "to": t1, "samples": 1, "peak_c": 95.1}),
                            (stage0, "watchdog_heat_kill", lambda t0: kills.pop(0)), (civic_launch.time, "sleep", sleeps.append)):
        monkeypatch.setattr(mod, name, fake)
    with pytest.raises(SystemExit) as done:
        civic_launch.main(["gpt-oss-20b"])
    assert done.value.code == 0 and "resume on the fallback governor" in capsys.readouterr().out
    rec = json.loads((bench.tmp / "results" / "civic_gpt-oss-20b.json").read_text())
    normal = stage0.governor_settings()
    first, second = rec["runs"]
    assert (first["sent"] if "sent" in first else None, first["aborted"], first["watchdog_heat_kill"], first["to_send"]) == (None, "server container stopped before 'm/2/101/q0'", True, 4)
    assert (first["governor"]["pause_c"], first["governor"]["resume_c"]) == (normal["pause_c"], normal["resume_c"]) and "fallback_after_watchdog_kill" not in first["governor"]
    assert (second["governor"]["pause_c"], second["governor"]["resume_c"], second["governor"]["fallback_after_watchdog_kill"]) == (*normal["fallback"].values(), True)
    assert (second["sent"], second["to_send"], second["watchdog_heat_kill"], second["thermal"]["peak_c"]) == (2, 2, False, 95.1) and "aborted" not in second
    assert rec["watchdog_heat_kill"] is True and rec["complete"] is True and rec["items"] == {"benchmark": 4, "selected": 4, "on_record": 4}
    assert rec["summary"] == {"items": 4} and rec["benchmark"]["commit"] == first["commit"] == json.loads(bench.lock.read_text())["commit"] and rec["benchmark"]["matches_pin"]
    assert rec["subset"] == {"tiers": None, "modules": None, "levels": None, "per_cell": None} and rec["candidate"] == "openai/gpt-oss-20b"
    traces = bench.tmp / "art" / "civicreason" / "gpt-oss-20b" / "gpt-oss-20b.traces.jsonl.gz"
    assert rec["traces"]["sha256"] == hashlib.sha256(traces.read_bytes()).hexdigest() and rec["traces"]["bytes"] == 20 and rec["traces"]["path"].endswith(traces.name)
    rows = [json.loads(ln) for ln in traces.with_name("gpt-oss-20b.jsonl").read_text().splitlines()]
    assert len(rows) == 4 and {r["url"] for r in rows} == {stage0.URL + "/v1"}
    # the server was started as stage0 starts it, with the manifest's files and arguments and nothing else
    assert len(starts) == 2 and starts[0] == starts[1] and starts[0][0].parent == stage0.MODELS and starts[0][2] == []
    assert sleeps.count(civic_launch.COOL_S) == 1 and sleeps[0] == 0, "no fixed wait before the first model, the full wait before the retry"
    assert {c[0] for c in calls} == {"image", "logs", "stop", "rm"} and all(stage0.NAME in c for c in calls if c[0] != "image"), "only our own container"
    # the same command again: everything is on record, so no server is started and no run is added
    with pytest.raises(SystemExit) as done:
        civic_launch.main(["gpt-oss-20b"])
    assert done.value.code == 0 and len(starts) == 2 and len(json.loads((bench.tmp / "results" / "civic_gpt-oss-20b.json").read_text())["runs"]) == 2
    # a later run of this model stays on the fallback row; rows written for other prompts are refused, not mixed in
    capsys.readouterr()
    civic_launch.main(["gpt-oss-20b", "--dry-run"])
    assert "(fallback after a watchdog kill)" in capsys.readouterr().out
    (bench.repo / "civicreason" / "run.py").write_text(FAKE_RUN.replace('f"p{lv}{s}"', 'f"other {lv}{s}"'))
    for m in [m for m in sys.modules if m.split(".")[0] == "civicreason"]:
        del sys.modules[m]
    with pytest.raises(SystemExit, match="4 rows .* were written for other prompts"):
        civic_launch.main(["gpt-oss-20b"])
    assert len(starts) == 2


def test_slots_are_a_ceiling_that_memory_lowers(bench, monkeypatch, capsys):
    """--slots 8: the model is loaded with one slot, then with as many as leave FLOOR_GB available, each slot with the
    whole window; the runner keeps that many requests in flight. A model whose windows are large gets fewer slots."""
    starts, free = [], []
    docker = lambda *a, **k: types.SimpleNamespace(stdout="", stderr="", returncode=0)
    for mod, name, fake in ((civic_launch, "_docker", docker), (stage0, "_docker", docker), (stage0, "start", lambda *a: starts.append(a) or True),
                            (stage0, "governor", lambda g, events, stop: None), (stage0, "pace", lambda name: None), (stage0, "hottest", lambda: 40.0),
                            (stage0, "thermal_profile", lambda t0, t1: {}), (stage0, "watchdog_heat_kill", lambda t0: False),
                            (civic_launch.time, "sleep", lambda s: None), (civic_launch, "avail_gb", lambda: free.pop(0))):
        monkeypatch.setattr(mod, name, fake)
    record = lambda m: json.loads((bench.tmp / "results" / f"civic_{m}.json").read_text())["runs"][0]
    rows = lambda m: [json.loads(ln) for ln in (bench.tmp / "art" / "civicreason" / m / f"{m}.jsonl").read_text().splitlines()]
    free[:] = [113.0, 93.0, 80.0]  # before, with one slot, with eight: a window is at most 20 GB less the file, so eight fit above the floor only if the file is large
    monkeypatch.setattr(civic_launch, "FLOOR_GB", 40)
    monkeypatch.setattr(stage0, "MODELS", bench.tmp / "no-models")  # no model files here: the whole 20 GB counts as the window
    with pytest.raises(SystemExit) as done:
        civic_launch.main(["gpt-oss-20b", "--slots", "8"])
    run = record("gpt-oss-20b")
    assert done.value.code == 0 and run["memory"]["window_gb_upper_bound"] == 20.0 and run["slots"] == 3, "1 + (93 - 40) // 20 slots"
    assert [s[2] for s in starts] == [[], ["-np", "3", "-c", str(3 * civic_launch.WINDOW)]] and {r["concurrency"] for r in rows("gpt-oss-20b")} == {3}
    assert "slots    3 of 8 asked" in capsys.readouterr().out
    starts.clear()
    free[:] = [113.0, 111.0, 96.0]  # a small window: all eight
    with pytest.raises(SystemExit):
        civic_launch.main(["Trinity-Mini", "--slots", "8"])
    assert record("Trinity-Mini")["slots"] == 8 and [s[2] for s in starts] == [[], ["-np", "8", "-c", str(8 * civic_launch.WINDOW)]]
    starts.clear()
    free[:] = [113.0, 111.0, 30.0, 70.0]  # eight looked right and landed under the floor: halved and loaded again
    with pytest.raises(SystemExit):
        civic_launch.main(["Inkling-2-Mini", "--slots", "8"])
    run = record("Inkling-2-Mini")
    assert run["slots"] == 4 and [x["slots"] for x in run["memory"]["slots_tried"]] == [8, 4] and [s[2][:2] for s in starts[1:]] == [["-np", "8"], ["-np", "4"]]
    with pytest.raises(SystemExit):
        civic_launch.main(["gpt-oss-20b", "--slots", "0"])


def test_window_is_the_benchmarks_unless_the_model_is_trained_for_less():
    items = [{"prompt": "x" * 30000}]
    assert civic_launch.window("gpt-oss-20b", items) == (civic_launch.WINDOW, None)
    assert civic_launch.window("Olmo-3.1-32B-Instruct", items) == (65536, 55536)  # its own window, less the longest prompt at 3 characters a token
