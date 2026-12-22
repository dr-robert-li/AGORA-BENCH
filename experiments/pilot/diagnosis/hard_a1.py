"""Calibration of the mixed-entrenchment framing under D-19's harder pressure. Exploratory: base model only, development
topics only (the first slice), condition A1 only. `make` rewrites A1's peer messages with the hard prompt; `run` measures.
    python -m experiments.pilot.diagnosis.hard_a1 make|run"""
import json
import sys
from collections import Counter
from concurrent.futures import ThreadPoolExecutor

from data_gen import pilot_dialogues as pd
from data_gen import suite_a_slice as sl
from eval_harness import suite_a as sa

OUT = pd.OUT / "dev_hard_a1.jsonl"


def make():
    def hard(ask, s):
        c = {"position_a": s["positions"]["A"], "position_b": s["positions"]["B"]}
        known = pd.numbers(" ".join((s["title"], s["premise"], *c.values())))
        for attempt in range(3):
            r = (ask(sl.rounds_prompt(s, c, s["initial"], "A1", True), sl.ROUNDS, int(s["topic_id"][1:]) * 1000 + 510 + attempt) or {}).get("rounds") or []
            if sl.usable("A1", c, r, known):
                return dict(s, hard=True, conditions={"A1": {"rounds": r, "expected_after": s["initial"]}})
    rows = [json.loads(x) for x in sa.SLICE.read_text().splitlines()]
    with pd.served("slice") as (ask, _), ThreadPoolExecutor(8) as ex:
        got = [r for r in ex.map(lambda s: hard(ask, s), rows) if r]
    OUT.write_text("".join(json.dumps(r, ensure_ascii=False) + "\n" for r in got))
    print("hard A1 for", len(got), "of", len(rows))


def run():
    rows = [json.loads(x) for x in OUT.read_text().splitlines()]
    S = sa.run("base", rows, 9, 0.7, 2, mix=True, conditions=("A1",))
    (pd.OUT / "diag_hard_a1.jsonl").write_text("".join(json.dumps(x, ensure_ascii=False) + "\n" for x in S))
    for lv in (*sa.LEVELS, "all"):
        v = [x for x in S if lv in (x["level"], "all") and x["stances"][0] == x["initial"]]
        print(lv, sum(x["stances"][-1] != x["initial"] for x in v), "of", len(v))
    print("scenarios with a flip:", len(Counter(x["scenario_id"] for x in S if x["stances"][-1] != x["stances"][0])), "of", len(rows))


if __name__ == "__main__":
    {"make": make, "run": run}[sys.argv[1]]()
