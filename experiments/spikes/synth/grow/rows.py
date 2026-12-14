"""Proposed rows, proxies and answer keys per type. Reference = the level 7 row placed at level 8."""
import itertools
import sys

sys.path.insert(0, "/home/rli/Desktop/projects/CivicReason-wt-d")
from civicreason.dilemmas import (agenda, credibility, delay, engine, impossible, incentives, knot, overtime, play, principles, robust,  # noqa: E402
                                  stability, timing, tradeoff)

L7 = {m.NAME: dict(m.LEVELS[7]) for m in (agenda, credibility, delay, impossible, incentives, knot, overtime, play, principles, robust, stability, timing, tradeoff)}
OWN = {"impossible": -1}
PROXY, KEY, CONFIGS = {}, {}, {}


def ladder(name, *rows):
    return {f"L{lv}": (lv, dict(L7[name], **r)) for lv, r in zip((8, 9, 10), rows)}


def ref(name, **extra):
    return {"ref7@8": (8, dict(L7[name], **extra))}


# ---------------- delay ----------------
def _delay_proxy(mod, w, ans):
    n, T = len(w["actors"]), w["rounds"]
    price = lambda m, t: w["late"][m][1] if w["late"][m] and t >= w["late"][m][0] else w["concede"][m]

    def back(T):
        ahead, who, when, events, switches, path = list(w["default"]), None, 0, 0, 0, []
        for t in range(T, 0, -1):
            m = (t - 1) % n
            hold = [v - d - e * (t - 1) for v, d, e in zip(ahead, w["delay"], w["rise"])]
            if -price(m, t) > hold[m]:
                events += 1
                switches += who is not None and who != m
                if who != m:
                    path.append(m)
                ahead, who, when = [-price(m, t) if i == m else g for i, g in enumerate(w["gain"][m])], m, t
            else:
                ahead = hold
        return who, when, events, switches, len(set(path))

    who, when, events, switches, distinct = back(T)
    # shortcut 1 (myopic): the first side for which conceding now beats holding out to the breakdown, nobody else ever conceding
    paid, myo = [0] * n, (None, 0)
    total = [sum(w["delay"][i] + w["rise"][i] * (t - 1) for t in range(1, T + 1)) for i in range(n)]
    for t in range(1, T + 1):
        m = (t - 1) % n
        if -price(m, t) - paid[m] > w["default"][m] - total[m]:
            myo = (m, t)
            break
        paid = [p + w["delay"][i] + w["rise"][i] * (t - 1) for i, p in enumerate(paid)]
    # shortcut 2 (short horizon): the same backward pass over the last 3 rotations before the deadline only, then "the same side, its first turn"
    cut = None
    if T > 3 * n:  # walk back only 3 rotations from the deadline and take whoever concedes there as the conceder, in its first turn
        ahead, lastwho = list(w["default"]), None
        for t in range(T, T - 3 * n, -1):
            m = (t - 1) % n
            hold = [v - d - e * (t - 1) for v, d, e in zip(ahead, w["delay"], w["rise"])]
            if -price(m, t) > hold[m]:
                ahead, lastwho = [-price(m, t) if i == m else g for i, g in enumerate(w["gain"][m])], m
            else:
                ahead = hold
        cut = lastwho
    lf = min(((t, m) for m in range(n) if w["late"][m] for t in range(m + 1, T + 1, n) if t >= w["late"][m][0]), default=(0, None))
    return {"latefirst_right": int((lf[1], lf[0]) == (who, when)), "events": events, "switches": switches, "distinct_conceders": distinct, "round": when, "myopic_right": int(myo == (who, when)),
            "tailwho_right": int(cut == who), "late_kind": int(when > n)}


PROXY["delay"] = _delay_proxy
KEY["delay"] = lambda w, a, q: a[0][0]
CONFIGS["delay"] = {
    "ref": ref("delay"),
    "x1": {"r720": (8, dict(n=12, rounds=720, rise=True, late=11)), "n16r480": (9, dict(n=16, rounds=480, rise=True, late=15)),
           "n20r1000": (10, dict(n=20, rounds=1000, rise=True, late=19))},
    "final": ladder("delay", dict(n=14, rounds=420, late=13), dict(n=16, rounds=560, late=15), dict(n=18, rounds=720, late=17)),
}


# ---------------- knot ----------------
def _knot_proxy(mod, w, ans):
    k = len(w["levers"])
    depth = [k - st.count(0) for st in ans["states"]]
    top = len(w["effects"][0])
    import math
    eligible = (top + 1 - w["goal"]) * sum(math.comb(k - 1, j) * top ** j for j in range(w["steps"]))
    out = {"ends": ans["ends"], "min_pay": ans["min"], "min_depth": min(depth), "ends_depth2": sum(d <= 2 for d in depth), "share_pct": round(100 * ans["ends"] / eligible, 2),
           "order_matters": ans["ends"] - ans["any_order"], "eligible": eligible}
    q = {"answer": {"world": w, "states": ans["states"]}}
    import json
    for kind in ("greedy", "words"):
        out[kind] = mod.score(q, json.dumps(mod.baseline(q, kind, None)))
    return out


PROXY["knot"] = _knot_proxy
KEY["knot"] = lambda w, a, q: len(a["route"])
CONFIGS["knot"] = {
    "ref": ref("knot"),
    "x1": {"blocks15": (8, dict(L7["knot"], blocks=15)), "n20t8": (9, dict(L7["knot"], n=20, touch=8, links=18, blocks=17)),
           "set4": (10, dict(L7["knot"], settings=4, links=16))},
    "x2": {"steps5": (8, dict(L7["knot"], steps=5)), "purse1": (9, dict(L7["knot"], purse=1, blocks=15)), "n18": (10, dict(L7["knot"], n=18, touch=7, links=16, blocks=16))},
}


# ---------------- overtime ----------------
def _overtime_proxy(mod, w, ans):
    nonlin, lin_exact, shares = 0, 0, []
    for p, policy in enumerate(w["policies"]):
        x, (a, h, b) = w["init"], policy.get("first", [None, 0, None])
        traj = [x]
        for r in range(w["rounds"]):
            x = mod._step(w, policy if a is None else w["policies"][a if r < h else b], x)
            traj.append(x)
        d = [[v - u for u, v in zip(s, t)] for s, t in zip(traj, traj[1:])]
        changes = sum(d[i] != d[i - 1] for i in range(1, len(d)))
        shares.append(changes / (len(d) - 1))
        tg = w["target"]
        lin_exact += traj[-1][tg] == traj[0][tg] + w["rounds"] * (traj[1][tg] - traj[0][tg])
    from fractions import Fraction
    nofloor = 0
    for p, policy in enumerate(w["policies"]):  # shortcut: the same rules with no rounding down, rounded once at the end
        x, (a, h, b) = [Fraction(v) for v in w["init"]], policy.get("first", [None, 0, None])
        for r in range(w["rounds"]):
            pol = policy if a is None else w["policies"][a if r < h else b]
            new = list(x)
            for rule in w["rules"] + pol["rules"]:
                if mod._live(x, rule):
                    new[rule["to"]] += rule["sign"] * (rule["num"] if rule["of"] is None else Fraction(rule["num"], rule["den"]) * x[rule["of"]])
            new = [max(Fraction(0), v) for v in new]
            for v, cap in pol["caps"]:
                new[v] = min(new[v], cap)
            x = new
        nofloor += round(x[w["target"]]) == ans["end"][p][w["target"]] or int(x[w["target"]]) == ans["end"][p][w["target"]]
    marks = sorted((e[w["target"]] for e in ans["end"]), reverse=w["high"])
    return {"nonlin_share_mean": round(sum(shares) / len(shares), 3), "nonlin_share_min": round(min(shares), 3), "policies_linear_exact": lin_exact, "policies_nofloor_exact": nofloor,
            "shape": sorted(mod._SHAPES).index(w["shape"]), "switch_rules": sum(mod._switches(w, p) for p in w["policies"] if "first" not in p),
            "top2_gap_pct": round(100 * abs(marks[0] - marks[1]) / max(1, abs(marks[0])), 2), "max_value": max(map(max, ans["end"]))}


PROXY["overtime"] = _overtime_proxy
KEY["overtime"] = lambda w, a, q: a["best"]
CONFIGS["overtime"] = {
    "ref": ref("overtime"),
    "final": ladder("overtime", dict(u=10, rounds=80, slow=8, scale=56), dict(u=12, rounds=100, slow=10, scale=80), dict(u=14, rounds=120, slow=12, scale=108)),
}


# ---------------- principles ----------------
def _principles_proxy(mod, w, ans):
    terms = sum(sum(1 for l, s in enumerate(plan) if s for d in w["effects"][l][s - 1] if d) + sum(all(plan[l] >= s for l, s in x["when"]) for x in w["links"]) for plan in w["plans"])
    return {"positions": len(w["plans"]) * len(w["actors"]), "terms": terms, "pair_contests": len(w["plans"]) * (len(w["plans"]) - 1) // 2,
            "distinct_selected": len({p for p, _ in ans[0].values() if p})}


PROXY["principles"] = _principles_proxy
KEY["principles"] = lambda w, a, q: a[0]["pairwise"] == [0, 0]
CONFIGS["principles"] = {
    "ref": ref("principles"),
    "final": ladder("principles", dict(n=26, plans=32, links=50), dict(n=28, plans=36, links=56), dict(n=30, plans=40, links=62)),
}


# ---------------- play ----------------
def _play_proxy(mod, w, ans):
    n, moves = len(w["actors"]), range(w["top"] + 1)
    out = {"equilibria": len(ans["stable"]), "loss": ans["loss"], "fine": ans["fine"], "bond": ans["bond"],
           "payoff_terms": n * (len(w["parts"]) + 1) + len(w["spill"]) + len(w["pair"])}
    plain = mod.solve(dict(w, pair=[], spill=[])) if n <= 8 else None
    out["coop_right_without_cross_terms"] = int(plain is not None and plain["coop"] == ans["coop"])
    if n <= 9:
        pay = {p: mod._pay(w, p) for p in itertools.product(moves, repeat=n)}
        free = 0
        for a in range(n):
            always = set(moves)
            for p in pay:
                if p[a] == 0:
                    vals = [pay[p[:a] + (c,) + p[a + 1:]][a] for c in moves]
                    always &= {c for c in moves if vals[c] == max(vals)}
                    if not always:
                        break
            free += not always
        coop = tuple(ans["coop"])
        out["parties_without_dominant"] = free
        out["profit_devs_at_coop"] = sum(pay[coop[:a] + (d,) + coop[a + 1:]][a] > pay[coop][a] for a in range(n) for d in moves if d != coop[a])
    return out


def _play_draw(rng, level, arch):
    """play.draw with one change: the top unit cost is the row's `cost` where it is set (4 + 2n otherwise, as in the repository)."""
    row = play.LEVELS[level]
    n = row["n"]
    w = engine.frame(rng, arch, n, 1)
    w.update(top=row["top"], unit_cost=[rng.randint(2, row.get("cost", 4 + 2 * n)) for _ in range(n)], need=rng.randint(n, n * row["top"] - 1),
             parts={p: [rng.randint(0, 8 if p == "threshold" else 4) for _ in range(n)] for p in row["parts"]},
             spill=[rng.sample(range(n), 2) + [rng.choice([-2, -1, 1, 2])] for _ in range(row["spill"])],
             pair=[rng.sample(range(n), 2) + [rng.choice([-9, -7, -5, 3, 5])] for _ in range(row.get("pair", 0))])
    s = play.solve(w)
    if s is None or len(s["stable"]) > 6 or s["coop"] in s["stable"]:
        return None
    if [0] * n in s["stable"] and rng.random() < (0.95 if len(s["stable"]) == 1 else 0.9):
        return None
    return w


play.draw = _play_draw
PROXY["play"] = _play_proxy
KEY["play"] = lambda w, a, q: str(a["coop"])
CONFIGS["play"] = {
    "ref": ref("play"),
    "x1": {"n9": (8, dict(L7["play"], n=9, spill=14, pair=10)), "top4": (9, dict(L7["play"], top=4, spill=14, pair=12))},
    "x2": {"n10": (10, dict(L7["play"], n=10, spill=18, pair=14))},
}


# ---------------- agenda ----------------
def _agenda_proxy(mod, w, ans):
    beats, m = mod._margins(w), len(w["levers"])
    marg = [abs(beats[x][y]) for x in range(m) for y in range(x + 1, m)]
    order = sorted(range(m), key=lambda x: -sum(v > 0 for v in beats[x]))
    smith = next(set(order[:i]) for i in range(1, m + 1) if all(beats[x][y] > 0 for x in order[:i] for y in order[i:]))
    return {"top_cycle": len(smith), "possible_is_top_cycle": int(sorted(smith) == list(ans.get("possible", []))), "seat_terms": len(w["actors"]) * len(marg), "close_pairs": sum(v <= 9 for v in marg), "min_margin": min(marg), "possible": len(ans.get("possible", [])),
            "no_top": int(ans["top"] is None)}


PROXY["agenda"] = _agenda_proxy
KEY["agenda"] = lambda w, a, q: engine.LETTERS[a["adopted"]]
CONFIGS["agenda"] = {
    "ref": ref("agenda"),
    "final": ladder("agenda", dict(n=31), dict(n=37), dict(n=45)),
}


# ---------------- incentives ----------------
def _incentives_proxy(mod, w, ans):
    splits = 0
    for s in w["schemes"]:
        pays = [mod._pay(s, c) for c in w["courses"]]
        room = [c.get("places", sum(w["counts"])) for c in w["courses"]]
        for k, count in enumerate(w["counts"]):
            used = 0
            for pick in sorted(range(len(pays)), key=lambda c: (w["courses"][c]["cost"][k] - pays[c], c)):
                take = min(count, room[pick])
                room[pick], count = room[pick] - take, count - take
                used += take > 0
                if not count:
                    break
            splits += used > 1
    free = mod.solve(dict(w, courses=[{k: v for k, v in c.items() if k != "places"} for c in w["courses"]]))
    nets = sorted(ans["net"], reverse=True)
    return {"noroom_best_right": int(free is not None and free["best"] == ans["best"] and free["net"][free["best"] - 1] == ans["net"][ans["best"] - 1]),
            "noroom_nets_right": sum(a == b for a, b in zip(free["net"], ans["net"])) if free else 0, "units": sum(w["counts"]), "split_kinds": splits, "top2_gap": nets[0] - nets[1], "top2_gap_pct": round(100 * (nets[0] - nets[1]) / max(1, abs(nets[0])), 1),
            "gamed": len(ans["gamed"]), "levers_ok": int(len(w["levers"]) == len(w["schemes"]))}


PROXY["incentives"] = _incentives_proxy
KEY["incentives"] = lambda w, a, q: a["best"]
CONFIGS["incentives"] = {
    "ref": ref("incentives"),
    "final": ladder("incentives", dict(kinds=18), dict(kinds=22), dict(kinds=26)),
}


# ---------------- timing ----------------
def _timing_proxy(mod, w, ans):
    k, n = len(w["value"]), len(w["weights"])
    sets = 1 + len(w["groups"]) + len(w.get("fine", [])) + n
    wt, v, undo = w["weights"], w["value"], w["undo"]
    start = max(range(k), key=lambda m: sum(wt[s] * v[m][s] for s in range(n)))

    def myo(i, known, m):  # at each point of change, the measure that is best for what is known now as if nothing could be changed later
        if i == w["switches"]:
            return sum(wt[s] * v[m][s] for s in known)
        total = 0
        for part in mod._sets(w, i + 1):
            if part[0] in known:
                mass = sum(wt[s] for s in part)
                x = max(range(k), key=lambda x: sum(wt[s] * v[x][s] for s in part) - undo[i] * (x != m) * mass)
                total += myo(i + 1, part, x) - undo[i] * (x != m) * mass
        return total

    flex_myopic = myo(0, range(n), start) - w["premium"] * sum(wt)
    s = sorted(ans["sums"], reverse=True)
    return {"flex_myopic_exact": int(flex_myopic == ans["sums"][-1]), "info_sets": sets, "cells": k * n, "choice_evals": k * sets + k * k * (len(w["groups"]) + len(w.get("fine", [])) + n), "top2_gap_pct": round(100 * (s[0] - s[1]) / s[0], 2),
            "best_sum": s[0]}


PROXY["timing"] = _timing_proxy
KEY["timing"] = lambda w, a, q: f"{a['best']}/{a['safe']}"
CONFIGS["timing"] = {
    "ref": ref("timing"),
    "final": ladder("timing", dict(states=30, groups=6), dict(states=36, groups=8), dict(states=44, groups=10)),
}


# ---------------- tradeoff ----------------
def _tradeoff_proxy(mod, w, ans):
    import json
    k, top = len(w["levers"]), len(w["effects"][0])
    net = [[0] + [sum(row) for row in rows] for rows in w["effects"]]
    best = {0: (0, [])}  # multiple-choice knapsack: spent -> (sum gained, package)
    for l in range(k):
        new = {}
        for spent, (g, pkg) in best.items():
            for s in range(top + 1):
                c = spent + (w["cost"][l][s - 1] if s else 0)
                if c <= w["budget"] and (c not in new or new[c][0] < g + net[l][s]):
                    new[c] = (g + net[l][s], pkg + [s])
        best = new
    relaxed = max(best.values())[1]
    q = {"answer": dict(ans, world=w)}
    pos = engine.position(w, relaxed)
    return {"passing": ans["passing"], "full": ans["full"], "full_pct": round(100 * ans["full"] / ans["passing"], 2), "pass_pct": round(100 * ans["passing"] / (top + 1) ** k, 3),
            "front": len(ans["front"]), "relaxed_score": mod.score(q, json.dumps(engine.lettered(relaxed))),
            "relaxed_broken": sum(not engine.holds(w, lim, relaxed, pos) for lim in w["limits"]),
            "greedy": mod.score(q, json.dumps(mod.baseline(q, "greedy", None)))}


PROXY["tradeoff"] = _tradeoff_proxy
KEY["tradeoff"] = lambda w, a, q: str(a["pick"])
CONFIGS["tradeoff"] = {
    "ref": ref("tradeoff"),
    "x1": {"lim8": (8, dict(L7["tradeoff"], floors=8, blocks=8, caps=8, links=32)), "n20": (9, dict(L7["tradeoff"], n=20, touch=9, floors=8, blocks=8, caps=8, links=36))},
    "x2": {"set5": (10, dict(L7["tradeoff"], settings=5))},
}


# ---------------- impossible ----------------
PROXY["impossible"] = lambda mod, w, ans: {"gap": len(w["limits"]) - ans["most"], "ways": ans["ways"], "demands": len(w["limits"])}
KEY["impossible"] = lambda w, a, q: len(w["limits"]) - a["most"]
_imp = lambda **kw: dict(L7["impossible"], count=True, **kw)
CONFIGS["impossible"] = {
    "ref": {"ref7@8": (8, _imp())},
    "x1": {"d24": (8, _imp(demands=24)), "d24e2": (9, _imp(demands=24, ease=2)), "d32n18": (10, _imp(demands=32, n=18))},
    "x2": {"d24e0": (8, _imp(demands=24, ease=0)), "d32n18e2": (9, _imp(demands=32, n=18, ease=2)), "set4": (10, _imp(settings=4, demands=24))},
}


# ---------------- robust ----------------
def _robust_proxy(mod, w, ans):
    plain = dict(w, links=[x for x in w["links"] if "also" not in x])
    nocross = mod._s_map(plain, None)
    nolinks = mod._s_map(dict(w, links=[]), None)
    weights, table = mod._table(w, None)
    # separable shortcut for the worst case: per-axis minima added up, joint effects taken at their worst sign
    sep_wrong = 0
    for p, plan in enumerate(w["plans"]):
        per = [[sum(w["val"][m][a][r] for m in plan) for r in range(len(ax["weights"]))] for a, ax in enumerate(w["axes"])]
        sep = sum(w["gain"][m] for m in plan) + sum(min(x) for x in per)
        sep_wrong += sep != min(table[p])
    diff = lambda other: sum(other is None or other[k][0] != v[0] for k, v in ans[0].items())
    return {"states": len(weights), "results": len(weights) * len(table), "sel_change_no_cross": diff(nocross), "sel_change_no_links": diff(nolinks),
            "plans_sep_min_wrong": sep_wrong, "plans": len(table)}


PROXY["robust"] = _robust_proxy
KEY["robust"] = lambda w, a, q: a[0]["weighted"][0]
CONFIGS["robust"] = {
    "ref": ref("robust"),
    "final": ladder("robust", dict(reactions=[3, 3, 3, 3, 3], plans=18, links=22, cross=16), dict(reactions=[3, 3, 3, 3, 3], plans=22, links=26, cross=22, width=7),
                    dict(reactions=[3, 3, 3, 3, 3], plans=26, links=28, cross=28, width=8)),
}


# ---------------- stability (first question, and the top-ups question as an alternative) ----------------
def _stability_proxy(mod, w, ans):
    pos = engine.position(w, w["settle"])
    need = [(o["members"], mod._gap(w, o, pos) + w["margin"]) for o in w["outside"]]
    short = [x for x in need if x[1] > 0]
    step = mod._bill(w, mod._greedy(w))
    return {"a_single_party_shows_it": int(any(len(m) == 1 for m, _ in ans["shown"])), "walkers": len(ans["shown"]) if not ans["holds"] else 0, "short_of_margin": len(short), "repair": ans["repair"], "greedy_over": step - ans["repair"],
            "short_parties": len({a for m, _ in short for a in m})}


PROXY["stability"] = _stability_proxy
KEY["stability"] = lambda w, a, q: a["holds"]
CONFIGS["stability"] = {
    "ref": ref("stability"),
    "x1": {"g64": (8, dict(L7["stability"], groups=64, cond=28)), "most20": (9, dict(L7["stability"], most=20)), "n24": (10, dict(L7["stability"], n=24, groups=64, cond=28, most=20))},
}


# ---------------- credibility ----------------
def _cred_proxy(mod, w, ans):
    k, top = len(w["levers"]), len(w["effects"][0])
    table = {pkg: (pkg, engine.position(w, pkg)) for pkg in itertools.product(range(top + 1), repeat=k)}
    cont = 0
    for l in reversed(range(k)):
        folded = {}
        for key in sorted(table):
            pre = key[:-1]
            if pre not in folded or table[key][1][w["own"][l]] > folded[pre][1][w["own"][l]]:
                folded[pre] = table[key]
        cont += len({v[0][l] for v in folded.values()}) > 1
        table = folded
    pkg = [0] * k
    for l in range(k):  # shortcut: each mover takes its best setting as if every later lever stayed at 0
        best = max(range(top + 1), key=lambda s: (engine.position(w, pkg[:l] + [s] + pkg[l + 1:])[w["own"][l]], -s))
        pkg[l] = best
    return {"noforesight_free_right": int(pkg == ans["free"]), "contingent_levers": cont, "leaves": (top + 1) ** k, "distinct_device_results": len({tuple(p) for p in ans["devices"]}), "devices": len(ans["devices"]),
            "devices_keep_deal": sum(p == w["deal"] for p in ans["devices"]), "free_moved": sum(1 for s in ans["free"] if s)}


PROXY["credibility"] = _cred_proxy
KEY["credibility"] = lambda w, a, q: str(a["free"])
CONFIGS["credibility"] = {
    "ref": ref("credibility"),
    "x1": {"links20": (8, dict(L7["credibility"], links=20, devices=8)), "set3": (9, dict(L7["credibility"], settings=3, links=18, devices=8)),
           "set3l26": (10, dict(L7["credibility"], settings=3, links=26, devices=9, movers=6))},
}


OWN_BY_CFG = {("stability", "topups"): 1}
CONFIGS["play"]["cost"] = {"cost10": (8, dict(L7["play"], cost=10)), "cost7": (9, dict(L7["play"], cost=7)), "cost7pair14": (10, dict(L7["play"], cost=7, pair=14))}
CONFIGS["play"]["final"] = ladder("play", dict(spill=16, pair=12), dict(n=9, spill=20, pair=14), dict(n=9, spill=26, pair=18))
CONFIGS["credibility"]["x2"] = {"links28": (8, dict(L7["credibility"], links=28, devices=8)), "links36": (9, dict(L7["credibility"], links=36, devices=9))}
CONFIGS["stability"]["topups"] = ladder("stability", dict(groups=56, cond=24, most=16), dict(groups=64, cond=28, most=18), dict(groups=72, cond=32, most=20))
CONFIGS["stability"]["final"] = ladder("stability", dict(groups=60, cond=26), dict(groups=72, cond=32), dict(groups=84, cond=38))
CONFIGS["tradeoff"]["final"] = ladder("tradeoff", dict(floors=7, blocks=7, caps=7, links=28), dict(n=18, touch=8, floors=8, blocks=8, caps=8, links=32),
                                      dict(n=20, touch=9, floors=9, blocks=9, caps=9, links=36, settings=5))
CONFIGS["impossible"]["final"] = {"L8": (8, _imp(demands=24)), "L9": (9, _imp(demands=28, ease=3)), "L10": (10, _imp(demands=32, n=18, ease=2, settings=4))}


# knot: `deep` = the least number of levers any working route may move (NEW CODE being estimated: two lines in draw; unset = the repository's draw)
_knot_draw = knot.draw


def _knot_deep(rng, level, arch):
    w = _knot_draw(rng, level, arch)
    deep = knot.LEVELS[level].get("deep")
    if w is None or not deep:
        return w
    return w if min(len(w["levers"]) - st.count(0) for st in knot.solve(w)["states"]) >= deep else None


knot.draw = _knot_deep
CONFIGS["knot"]["final"] = {"L8": (8, dict(L7["knot"], deep=3)), "L9": (9, dict(L7["knot"], deep=4, purse=1, blocks=15)),
                            "L10": (10, dict(L7["knot"], deep=4, purse=1, blocks=16, n=18, touch=7, links=16))}
CONFIGS["knot"]["x3"] = {"deep5": (10, dict(L7["knot"], deep=5, steps=5, purse=1, blocks=15))}
CONFIGS["knot"]["nocode"] = {"L8": (8, dict(L7["knot"], blocks=14)), "L9": (9, dict(L7["knot"], purse=1, blocks=15)), "L10": (10, dict(L7["knot"], purse=1, blocks=16, n=18, touch=7, links=16))}
CONFIGS["play"]["cost2"] = {"L8": (8, dict(L7["play"], cost=14, pair=12, spill=14)), "L9": (9, dict(L7["play"], cost=12, pair=16, spill=18)),
                            "L10": (10, dict(L7["play"], n=9, cost=12, pair=20, spill=22))}
CONFIGS["credibility"]["final"] = {"L8": (8, dict(L7["credibility"], links=20, devices=8)), "L9": (9, dict(L7["credibility"], settings=3, links=18, devices=8)),
                                   "L10": (10, dict(L7["credibility"], settings=3, links=26, devices=9, movers=6))}
CONFIGS["delay"]["final2"] = ladder("delay", dict(n=12, rounds=540, late=11), dict(n=14, rounds=720, late=13), dict(n=16, rounds=900, late=15))
CONFIGS["delay"]["final3"] = ladder("delay", dict(n=12, rounds=480, late=11), dict(n=14, rounds=700, late=13), dict(n=15, rounds=900, late=14))
CONFIGS["delay"]["r960"] = {"r960": (10, dict(n=16, rounds=960, rise=True, late=15))}
CONFIGS["knot"]["l9b"] = {"deep4_purse2": (9, dict(L7["knot"], deep=4))}
CONFIGS["play"]["cost2l8"] = {"L8": (8, dict(L7["play"], cost=14, pair=12, spill=14))}
CONFIGS["stability"]["topups10"] = {"L10": (10, dict(L7["stability"], groups=72, cond=32, most=18))}
