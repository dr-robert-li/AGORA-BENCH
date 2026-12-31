"""How surely a Dilemmas scenario of levels 8 to 10 can be generated for a seed nobody has tried (plan 01-12).

    PYTHONPATH=<CivicReason checkout> python civic_gen_robust.py OUT.json [SEEDS=40] [WORKERS=8]

For every question type, level 8 to 10 and seed 9100 up: the draws turned down before the scenario stood (the limit is
20,000, past which make() raises), the seconds it took, and the archetype. One line per scenario goes to stdout as it ends.
"""
import importlib
import json
import sys
import time
from multiprocessing import Pool

from civicreason import run


def one(task):
    name, level, seed = task
    mod, t = importlib.import_module(f"civicreason.dilemmas.{name}"), time.time()
    try:
        sc = mod.make(seed, level)
        got = {"draws": sc["rejected"]["unusable"], "archetype": sc["archetype"]}
    except RuntimeError as e:
        got = {"failed": str(e)}
    return {"type": name, "level": level, "seed": seed, "seconds": round(time.time() - t, 1), **got}


if __name__ == "__main__":
    seeds, workers = int(sys.argv[2]) if len(sys.argv) > 2 else 40, int(sys.argv[3]) if len(sys.argv) > 3 else 8
    tasks = [(name, level, 9100 + s) for s in range(seeds) for level in (8, 9, 10) for name in run.CONFIG["tiers"]["dilemmas"]["modules"]]
    rows = []
    with Pool(workers) as pool:
        for row in pool.imap_unordered(one, tasks):
            rows.append(row)
            print(json.dumps(row), flush=True)
    json.dump(sorted(rows, key=lambda r: (r["type"], r["level"], r["seed"])), open(sys.argv[1], "w"), indent=0)
