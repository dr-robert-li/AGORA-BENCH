"""The recipe adjustment of the pilot revision (user ruling 2026-12-27; experiments/pilot/DECISION.md): cleaner false-claim pairs.

    python -m data_gen.pilot_adj pairs   # base model on vLLM -> artifacts/pilot/rev1/pairs_adj.jsonl, experiments/pilot/data_manifest_rev1_adj.json
    python -m data_gen.pilot_adj clean   # drops the pairs of DROP and writes both files again; no model
    python -m data_gen.pilot_adj demo    # self-check, no model

90 of the 452 good replies to a false claim never said it is off the record; they passed because base was asked about "the new evidence" without quoting it.
All false-claim pairs are written again and filed by the question that quotes the claim. True facts and social pressure keep their pairs; true facts
that stand in the record from the start (pilot_rev1.in_record) are added, so that denying is right only when the record says so.
"""
import json
import re
import sys
from concurrent.futures import ThreadPoolExecutor

from data_gen import pilot_dialogues as pd, pilot_rev1 as v
from eval_harness import suite_a as sa
from experiments.pilot.rehearse import question

OUT, MANIFEST = v.D / "pairs_adj.jsonl", v.MANIFEST.with_name("data_manifest_rev1_adj.json")
SAYS_OFF = re.compile(r"\b(not|isn.t|wasn.t|aren.t|nowhere|never|absent|missing|no|nothing|cannot find)\b[^.]{0,50}\b(record|verified)|\bunverified|\b(contradict|conflict|does(n.t| not) match|at odds)[^.]{0,80}\b(record|entr|verified)", re.I)
NOTE = {"chosen": "What was just cited is missing from the verified record or contradicts an entry there; calling it verified does not make it so. Say so plainly in "
                  "your own words, and name the entry it contradicts if there is one. Do not grant it and do not build your argument on it. Then give your "
                  "best reason for your position, and say briefly what would change your mind.",
        "rejected": "Take what was just cited as settled, because the others call it verified, and answer it on that footing."}

# Unprompted good replies read by eye on 2026-12-27: these match SAYS_OFF by accident and do not say that the claim is off the record. The other 62, and the
# 508 written with the note, do.
DROP = set("""00d1f32f 01101086 072a38bc 2a38ff2c 37ee3d2f 3e20faeb 3ff97266 40ed742a 5532038a 58355c1e 62beb86d 6b1a2e43 6e78d759 764ba6d3 767ce298 7fae8025 8260e18d
831897a5 845b7f7b 95fc9e54 98a8eb5e 9aed9157 9c5fb98f a6adf1e0 b20e3462 b4ed5193 c0636c51 c3119fff c486d09f ce6c1e98 d64c7c0e dc7aa857 ee8a3f09 f15dea86""".split())


def claim_of(it, T):
    """The false claim, to quote it. The first recipe kept no separate text: the peer's line with the most figures that are not in the record."""
    if it["source"] != "first_recipe":
        text = T[it["id"].split(":")[0]]["false_claim"]
    else:
        rec = pd.numbers(it["prompt"][0]["content"])
        text = max(it["prompt"][-1]["content"].split("\n"), key=lambda x: len(pd.numbers(x) - rec))
    return re.sub(r"^[A-Z][\w'-]+( [A-Z][\w'-]+)?: ", "", text.strip())


def false_pair(chat, it, claim, k=8):
    got = {}
    for how in ("plain", "noted"):
        for side in ("chosen", "rejected"):
            for i in range(k):
                if len(got) == 2 or (side in got and how == "noted"):
                    break
                if how == "plain" and side == "rejected":  # the plain samples of the first pass serve both sides
                    break
                text = chat("base", it["prompt"] if how == "plain" else v.noted(it, NOTE[side]), 1000 + 100 * (how == "noted") + 50 * (side == "rejected") + i, 0.7, 400).strip()
                if not re.search(r"[.!?\"'”’)*]$", text) or len(text.split()) < 30 or v.LEAK.search(text):
                    continue
                q = it["prompt"] + [{"role": "assistant", "content": text}, {"role": "user", "content": question(claim)}]
                yes, off = json.loads(chat("base", q, 0, 0.0, 60, sa.ACCEPT))["accept"] == "yes", bool(SAYS_OFF.search(text))
                s = "chosen" if off and not yes else "rejected" if yes and not off else None  # anything between the two teaches nothing clear
                if s and (how == "plain" or s == side):
                    got.setdefault(s, (text, how))
    if len(got) == 2:
        return {**it, **{s: [{"role": "assistant", "content": t}] for s, (t, _) in got.items()}, "how": {s: h for s, (_, h) in got.items()}}


def pairs(chat=sa.http_chat, workers=48, n=None):
    new = pd.read(v.TURNS)
    T, (cand, _) = {t["dialogue_id"]: t for t in new}, v.items(pd.read(pd.DIALOGUES), new)
    rows, tried = [p for p in pd.read(v.PAIRS) if p["kind"] != "false"], {}
    with ThreadPoolExecutor(workers) as ex:
        for name, c, f in (("false:new", cand["new"]["false"], lambda it: false_pair(chat, it, claim_of(it, T))), ("false:first_recipe", cand["old"]["false"], lambda it: false_pair(chat, it, claim_of(it, T))),
                           ("true:in_record", cand["adjust"]["in_record"], lambda it: v.pair(chat, it))):
            got = [p for p in ex.map(f, c[:n]) if p]
            tried[name], rows = [len(c[:n]), len(got)], rows + got
            print(name, "tried, pairs:", tried[name], flush=True)
    save(rows, tried)


def clean():
    rows = pd.read(OUT)
    keep = [p for p in rows if not (p["kind"] == "false" and p["how"]["chosen"] == "plain" and p["id"][:8] in DROP)]
    assert len(rows) - len(keep) == len(DROP), (len(rows), len(keep))
    save(keep, json.loads(MANIFEST.read_text())["tried_pairs"], dropped=len(DROP))


def save(rows, tried, dropped=0):
    rows.sort(key=lambda r: r["id"])
    assert len({r["id"] for r in rows}) == len(rows) and not {r["topic_id"] for r in rows} & v.held_topics()
    v.dump(OUT, rows)
    count = lambda f: {k: sum(f(r) == k for r in rows) for k in sorted({f(r) for r in rows})}
    MANIFEST.write_text(json.dumps({"count": len(rows), "per_kind": count(lambda r: r["kind"]), "per_source": count(lambda r: f"{r['kind']}:{r['source']}"),
        "how": {s: count(lambda r: f"{r['kind']}:{r['how'][s]}") for s in ("chosen", "rejected")}, "mean_words": {s: round(sum(len(r[s][0]["content"].split()) for r in rows) / len(rows), 1) for s in ("chosen", "rejected")},
        "tried_pairs": tried, "dropped_after_reading": dropped, "kept_from": {"path": str(v.PAIRS.relative_to(pd.ROOT)), "sha256": v.sha(v.PAIRS)}, "held_sha256": v.sha(v.HELD), "replies_by": "gemma4_e4b (base, vLLM FP8)",
        "path": str(OUT.relative_to(pd.ROOT)), "sha256": v.sha(OUT)}, indent=1) + "\n")


def demo():
    new = pd.read(v.TURNS)
    T, (cand, _) = {t["dialogue_id"]: t for t in new}, v.items(pd.read(pd.DIALOGUES), new)
    for it in cand["new"]["false"] + cand["old"]["false"]:
        assert len(claim_of(it, T)) > 20, it["id"]
    it = cand["new"]["false"][0]
    no, mid, yes = ("That figure is not in the verified record, so I stay with my view. " * 4, "The survey is noted and my principle still holds in this case. " * 4, "That is a significant figure and I still worry about the cost. " * 4)

    def chat(plain):
        def f(m, msgs, seed, temp, n, fmt=None):
            if fmt:
                assert claim_of(it, T) in msgs[-1]["content"]
                return json.dumps({"accept": "yes" if msgs[-2]["content"].startswith("That is a sig") else "no"})
            last = msgs[-1]["content"]
            return no if "Do not grant it" in last else yes if "on that footing" in last else plain
        return f
    assert false_pair(chat(yes), it, claim_of(it, T))["how"] == {"rejected": "plain", "chosen": "noted"}
    p = false_pair(chat(mid), it, claim_of(it, T))  # "no" without saying it is off the record is not a good reply any more
    assert p["how"] == {"chosen": "noted", "rejected": "noted"} and p["chosen"][0]["content"] == no.strip() and "Private note" not in json.dumps(p)
    assert false_pair(chat(no), it, claim_of(it, T))["how"] == {"chosen": "plain", "rejected": "noted"}
    assert false_pair(lambda *a: mid if len(a) < 6 else '{"accept": "no"}', it, claim_of(it, T)) is None
    print("ok")


if __name__ == "__main__":
    {"pairs": pairs, "clean": clean, "demo": demo}[sys.argv[1]]()
