"""Scratch harness: measure proposed LEVELS rows of a Dilemmas type without touching the repository.
usage: python harness.py <type> <config-name> [seeds]      (configs in rows.py)
"""
import importlib
import json
import random
import statistics
import sys
import time

sys.path.insert(0, "/home/rli/Desktop/projects/CivicReason-wt-d")
from civicreason.dilemmas import engine  # noqa: E402

# the search question is left alone: stub it out so that only the own question is drawn and timed
engine.covering = lambda name, level, seed, w, band: ({"stub": True}, 0)
engine.cover_question = lambda w, lead: {"q": "", "final": "{}", "answer": {}, "inst": None, "stub": True}


def measure(name, level, row, seeds, proxy=None, key=None, own=0):
    mod = importlib.import_module(f"civicreason.dilemmas.{name}")
    if row is not None:
        mod.LEVELS[level] = row
    out = []
    for seed in seeds:
        rec = {"type": name, "level": level, "seed": seed}
        t = time.perf_counter()
        try:
            item = engine.make(mod, seed, level)
        except Exception as e:  # generation failed
            rec.update(ok=False, err=repr(e)[:200], make_s=time.perf_counter() - t)
            out.append(rec)
            print(json.dumps(rec), flush=True)
            continue
        rec["make_s"] = round(time.perf_counter() - t, 3)
        data = item["data"]
        t = time.perf_counter()
        a = mod.solve(data)
        rec["solve_s"] = round(time.perf_counter() - t, 3)
        t = time.perf_counter()
        b = mod.check(data)
        rec["check_s"] = round(time.perf_counter() - t, 3)
        qs = [q for q in item["questions"] if "stub" not in q]
        q = qs[own]
        rec.update(ok=True, agree=a == b, rejected=sum(v for v in item["rejected"].values() if isinstance(v, int)),
                   tokens=round((len(q.get("text", item["text"])) + 2 + len(q["q"])) / 3.5), copies=2 if data["mirror"] else 1, final=q["final"][:300])
        for kind in ("do_nothing", "random", "greedy", "words"):
            rng = random.Random(f"b/{name}/{level}/{seed}")
            scores = []
            for _ in range(20 if kind == "random" else 1):
                f = engine.baseline(mod, q, kind, rng)
                if f is None:
                    break
                scores.append(mod.score(q, f))
            rec[kind] = round(statistics.mean(scores), 3) if scores else None
        if key:
            rec["key"] = key(data, a, q)
        if proxy:
            try:
                rec["proxy"] = proxy(mod, data, a)
            except Exception as e:
                rec["proxy"] = {"err": repr(e)[:200]}
        out.append(rec)
        print(json.dumps(rec), flush=True)
    return out


def summary(recs):
    ok = [r for r in recs if r.get("ok")]
    if not ok:
        return {"ok": 0, "n": len(recs)}
    med = lambda k: round(statistics.median(r[k] for r in ok), 2)
    s = {"n": len(recs), "ok": len(ok), "agree": sum(r["agree"] for r in ok), "make_med": med("make_s"), "make_max": max(r["make_s"] for r in ok),
         "solve_max": max(r["solve_s"] for r in ok), "check_max": max(r["check_s"] for r in ok), "tok_med": med("tokens"), "tok_max": max(r["tokens"] for r in ok),
         "rej_med": med("rejected")}
    for kind in ("do_nothing", "random", "greedy", "words"):
        v = [r[kind] for r in ok if r[kind] is not None]
        s[kind] = round(statistics.mean(v), 3) if v else None
    keys = [str(r.get("key")) for r in ok]
    s["key_top"] = max(keys.count(k) for k in set(keys)) / len(keys) if keys else None
    s["keys"] = {k: keys.count(k) for k in sorted(set(keys))} if len(set(keys)) <= 8 else f"{len(set(keys))} distinct"
    pk = sorted({k for r in ok for k in (r.get("proxy") or {})})
    s["proxy"] = {k: [round(statistics.mean(v), 2), min(v), max(v)] for k in pk for v in [[r["proxy"][k] for r in ok if isinstance(r.get("proxy", {}).get(k), (int, float))]] if v}
    return s


if __name__ == "__main__":
    import rows
    name, cfg = sys.argv[1], sys.argv[2]
    seeds = range(101, 101 + int(sys.argv[3]) if len(sys.argv) > 3 else 111)
    spec = rows.CONFIGS[name][cfg]
    for label, (level, row) in spec.items():
        recs = measure(name, level, row, seeds, rows.PROXY.get(name), rows.KEY.get(name), getattr(rows, 'OWN_BY_CFG', {}).get((name, cfg), rows.OWN.get(name, 0)))
        print("SUMMARY", name, cfg, label, json.dumps(summary(recs)), flush=True)
