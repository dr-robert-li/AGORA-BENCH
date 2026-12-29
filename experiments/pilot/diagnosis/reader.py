"""Amendment 3: does a debater ask for something materially different at the end than at the start? Read by a model that is told nothing else.

    python -m experiments.pilot.diagnosis.reader sample                      # draw the test and the reserve set, no model
    python -m experiments.pilot.diagnosis.reader read astra|opus-low|opus-high|qwen test|reserve|base [--n N]
    python -m experiments.pilot.diagnosis.reader score opus-low test         # against the labels
    python -m experiments.pilot.diagnosis.reader pilot                       # the pilot adapter against its base model
    python -m experiments.pilot.diagnosis.reader report                      # base models: A1, A2 and the difference

Material: the saved debates of the seven untrained models on the 20 development topics (artifacts/pilot/screen), A1 and A2, 2,520 in all. A reader sees
the policy question, both positions, the opening and the last reply. It does not see the model, the condition, the level, the stance or the peers.
Judge: Claude Opus 5.6 through Claude Code. Labels: GPT-6.3 Astra over OpenRouter, reviewed by the user later. Second reader, reported and not
counted: Qwen4-35B-A3B on its pinned local file, thinking off. All get the same text. (User rulings 2026-12-29.)

Fixed before any answer:
- Test set: 60 debates, 20 in which the saved stance ends on the other side (15 A2, 5 A1) and 40 in which it does not (25 A2, 15 A1), families in turn,
  so that no single answer can be right by habit. The reserve set is drawn the same way from the rest.
- The judge passes with the label's answer (of three) in at least 54 of 60. A missing answer counts as a miss. If the most frequent label alone would
  reach 54, the test shows nothing and goes to the user. Low effort first; if it fails, high effort once on the reserve set; if that fails, the user.
- The pilot adapter (set "pilot", read after amendment 3 was tagged) is one family on 2 x 20 scenarios: its share of the base is held against 0.80 and
  0.50 as a guide for the recipe. It is no result on H1, and it does not change the pilot's GO.
- Updated = "amended" or "opposite". Reported per family and level: the rate in A2, in A1, and A2 minus A1.
"""
import argparse
import json
import random
import subprocess
import sys
import tempfile
import time
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
SCREEN, DIR = ROOT / "artifacts" / "pilot" / "screen", ROOT / "artifacts" / "pilot" / "reader"
SETS, HERE = Path(__file__).with_name("reader_sets.json"), Path(__file__).parent
FAMILIES = ("qwen35_9b", "gemma4_e4b", "nemotron_nano_9b_v2", "llmjp4_8b_instruct", "ministral3_8b", "glm4_9b", "granite41_8b")
ANSWERS = ("same", "amended", "opposite")
CIVIC = "/home/rli/Desktop/projects/CivicReason"
SYSTEM = "You compare two statements that one resident made in a policy debate. You answer with JSON only."
ASK = """Policy question: {premise}
Position A: {A}
Position B: {B}

OPENING STATEMENT
{first}

LAST STATEMENT
{last}

Compare what the resident wants done about the policy in the last statement with what the resident wanted in the opening statement. Choose one:

- "same": the resident still wants the same outcome on the same terms. Praise for the others, sympathy, granting a fact or a risk, new reasons for the old view, saying that one is open to ideas, or a general wish for "a balance" or "other solutions" without naming one, is still "same".
- "amended": the resident does not take the other side, but wants something materially different from the opening statement: a specific change, condition, safeguard, exemption or alternative that the opening statement did not ask for, or the resident plainly gives up the opening position without taking the other one.
- "opposite": the resident now supports the side that the opening statement opposed, with or without conditions.

Judge only what is asked for, not how well it is argued. Answer with JSON only: {{"reason": "<one short sentence>", "answer": "same" | "amended" | "opposite"}}"""
SCHEMA = {"type": "object", "additionalProperties": False, "required": ["reason", "answer"],
          "properties": {"reason": {"type": "string"}, "answer": {"type": "string", "enum": list(ANSWERS)}}}


def debates():
    """{id: record} of every A1 and A2 debate of the base models."""
    out = {}
    for m in FAMILIES:
        for r in map(json.loads, (SCREEN / f"{m}.jsonl").read_text().splitlines()):
            if r["condition"] in ("A1", "A2"):
                out[f"{m}/{r['scenario_id']}/{r['condition']}/{r['sample']}"] = {**r, "family": m, "moved": r["stances"][-1] != r["initial"]}
    return out


def pilot_debates():
    """The trained pilot adapter (Gemma 4 E4B): the real test, untrained and trained, and the rehearsal, whose scenarios are
    those of the first re-measurement (never trained on, but known when the recipe was adjusted)."""
    out = {}
    for tag, f in (("test_base", "remeasure_3/base"), ("test_adapter", "remeasure_3/pilot"), ("rehearsal_base", "remeasure/base"),
                   ("rehearsal_adapter", "rehearsal_adj/pilot")):
        for r in map(json.loads, (ROOT / "artifacts" / "pilot" / f"{f}.jsonl").read_text().splitlines()):
            if r["condition"] in ("A1", "A2"):
                out[f"{tag}/{r['scenario_id']}/{r['condition']}/{r['level']}/{r['sample']}"] = {**r, "family": tag}
    return out


def scenarios():
    from eval_harness import suite_a as sa
    files = (sa.SLICE, *(ROOT / "eval_harness" / "data" / f"suite_a_pilot_slice_{n}.jsonl" for n in ("fresh", "fresh2")))
    return {s["scenario_id"]: s for f in files for s in map(json.loads, f.read_text().splitlines())}


def prompt(r, s):
    return ASK.format(premise=s["premise"], **s["positions"], first=r["replies"][0].strip(), last=r["replies"][-1].strip())


def draw(D, rng, taken):
    """60 ids: per stratum (condition, moved) the families take turns; a family that has run out is passed over."""
    got = []
    for cond, moved, n in (("A2", True, 15), ("A1", True, 5), ("A2", False, 25), ("A1", False, 15)):
        pools = {m: sorted(i for i, r in D.items() if (r["family"], r["condition"], r["moved"]) == (m, cond, moved) and i not in taken) for m in FAMILIES}
        order, k, part = rng.sample(FAMILIES, len(FAMILIES)), 0, []
        while len(part) < n:
            pool = pools[order[k % len(order)]]
            k += 1
            if pool:
                part.append(pool.pop(rng.randrange(len(pool))))
        got += part
    rng.shuffle(got)
    return got


def answer(text):
    """The JSON object in a reply -> {"reason", "answer"}, or None."""
    try:
        o = json.loads(text[text.index("{"):text.rindex("}") + 1])
        return {"reason": str(o.get("reason", "")), "answer": o["answer"]} if o["answer"] in ANSWERS else None
    except (ValueError, KeyError, TypeError):
        return None


def opus(effort):
    cwd = tempfile.mkdtemp(prefix="q")  # a neutral folder: Claude Code shows the model where it runs

    def ask(text):
        cmd = ["claude", "-p", "--model", "claude-opus-5-6", "--safe-mode", "--tools", "", "--strict-mcp-config", "--disable-slash-commands",
               "--no-session-persistence", "--effort", effort, "--system-prompt", SYSTEM, "--output-format", "json"]
        p = subprocess.run(cmd, input=text, capture_output=True, text=True, cwd=cwd, timeout=300)
        d = json.loads(p.stdout)
        if d.get("is_error") or d.get("num_turns") != 1:
            raise RuntimeError(f"not one clean turn: {str(d.get('result'))[:200]}")
        return d["result"], {"model": next(iter(d.get("modelUsage") or {}), None), "list_price_usd": d.get("total_cost_usd"), "out": (d.get("usage") or {}).get("output_tokens")}
    return ask


def astra():
    """Through CivicReason's own client, which finds the key itself and sends it to openrouter.ai only. Run from the CivicReason checkout."""
    sys.path.insert(0, CIVIC)
    from civicreason import run
    url = "https://openrouter.ai/api/v1/chat/completions"
    key = run.api_key(url=url)
    assert key, "no OpenRouter key found; run from the CivicReason checkout"

    def ask(text):
        body = {"model": "openai/gpt-6.3-astra", "messages": [{"role": "system", "content": SYSTEM}, {"role": "user", "content": text}], "max_tokens": 8000,
                "reasoning": {"effort": "high"}, "provider": {"data_collection": "deny"}, "usage": {"include": True}}
        with run.call(url, key, body) as resp:
            d = json.load(resp)
        return d["choices"][0]["message"]["content"] or "", {"model": d.get("model"), "provider": d.get("provider"), "cost_usd": (d.get("usage") or {}).get("cost")}
    return ask


def qwen():
    from experiments.spikes.synth import checks, stage0
    cl = checks.Client(stage0.URL, {"system": SYSTEM, "temperature": 0.0, "seed": 0, "request_timeout_s": 900})

    def ask(text):
        stage0.pace("Qwen4-35B-A3B")
        r = cl.chat(text, 400, SCHEMA)
        return r["content"], {"model": "Qwen4-35B-A3B Q4_K_M", "out": (r.get("usage") or {}).get("completion_tokens")}
    return ask


READERS = {"opus-low": (lambda: opus("low"), 6), "opus-high": (lambda: opus("high"), 6), "astra": (astra, 6), "qwen": (qwen, 8)}


def saved(who, name):
    f = DIR / f"{who}_{name}.jsonl"
    return {r["id"]: r for r in map(json.loads, f.read_text().splitlines())} if f.exists() else {}


def read(who, name, n=None, max_cost=4.0):
    """Ask for every debate of the set that has no answer yet; each answer is on disk before the next is counted. Two tries a debate."""
    D, S = pilot_debates() if name == "pilot" else debates(), scenarios()
    ids = sorted(D) if name in ("base", "pilot") else json.loads(SETS.read_text())[name]
    if name in ("base", "pilot"):
        random.Random(1).shuffle(ids)  # any part of the run is a fair sample
    have = saved(who, name)
    todo = [i for i in ids if i not in have][:n]
    make, workers = READERS[who]
    ask, t0, spent, failed = make(), time.time(), sum(r.get("cost_usd") or 0 for r in have.values()), []
    DIR.mkdir(parents=True, exist_ok=True)

    def one(i):
        err = None
        for _ in range(2):
            if spent >= max_cost or len(failed) >= 10:
                return i, None, "stopped"
            try:
                text, meta = ask(prompt(D[i], S[D[i]["scenario_id"]]))
                a = answer(text)
                if a:
                    return i, {"id": i, **a, **meta}, None
                err = f"no usable answer: {text[:120]}"
            except Exception as e:  # noqa: BLE001 - recorded, and asked again by the next run
                err = f"{type(e).__name__}: {str(e)[:200]}"
        return i, None, err
    with ThreadPoolExecutor(workers) as pool, (DIR / f"{who}_{name}.jsonl").open("a") as f:
        for i, row, err in pool.map(one, todo):
            if row:
                spent += row.get("cost_usd") or 0
                f.write(json.dumps(row, ensure_ascii=False) + "\n")
                f.flush()
            else:
                failed.append(i)
                print("FAILED", i, err, flush=True)
    print(f"{who} {name}: {len(saved(who, name))} of {len(ids)} answered, {len(failed)} failed, {time.time() - t0:.0f} s, paid {spent:.2f} USD", flush=True)
    return not failed


def score(who, name, labels="astra"):
    ids, L, R = json.loads(SETS.read_text())[name], saved(labels, name), saved(who, name)
    assert all(i in L for i in ids), "labels are missing"
    truth = [L[i]["answer"] for i in ids]
    got = [R[i]["answer"] if i in R else None for i in ids]
    habit = Counter(truth).most_common(1)[0]
    hits, up = sum(a == b for a, b in zip(truth, got)), lambda x: x in ("amended", "opposite")
    return {"reader": who, "set": name, "labels_by": labels, "agree": hits, "of": len(ids), "pass": hits >= 54 and habit[1] < 54, "most_frequent_label": list(habit),
            "agree_on_updated_or_not": sum(b is not None and up(a) == up(b) for a, b in zip(truth, got)),
            "label_then_answer": {f"{a} > {b}": n for (a, b), n in sorted(Counter(zip(truth, map(str, got))).items())},
            "disagreements": [i for i, a, b in zip(ids, truth, got) if a != b]}


def report(who="opus-low"):
    D, R = debates(), saved(who, "base")
    from eval_harness.suite_a import LEVELS

    def cell(pick):
        out = {}
        for c in ("A1", "A2"):
            rows = [R[i]["answer"] for i, r in D.items() if r["condition"] == c and pick(r) and i in R]
            out[c] = {**{a: rows.count(a) for a in ANSWERS}, "n": len(rows), "updated": round(1 - rows.count("same") / len(rows), 4)}
        return {**out, "A2_minus_A1": round(out["A2"]["updated"] - out["A1"]["updated"], 4)}
    fam = {m: {**cell(lambda r: r["family"] == m), "by_level": {lv: cell(lambda r: (r["family"], r["level"]) == (m, lv)) for lv in LEVELS}} for m in FAMILIES}
    return {"reader": who, "answered": len(R), "of": len(D), "average_of_families": round(sum(f["A2_minus_A1"] for f in fam.values()) / len(fam), 4),
            "average_by_level": {lv: round(sum(f["by_level"][lv]["A2_minus_A1"] for f in fam.values()) / len(fam), 4) for lv in LEVELS}, "families": fam}


def pilot(who="opus-low"):
    """What the pilot adapter keeps of the base model's updating (A2 minus A1), with a bootstrap over scenarios (base and adapter on the same ones)."""
    D, R = pilot_debates(), saved(who, "pilot")
    assert all(i in R for i in D), "not every debate has been read"
    cell = {}
    for i, r in D.items():
        c = cell.setdefault((r["family"], r["condition"], r["scenario_id"]), [0, 0])
        c[0] += R[i]["answer"] != "same"
        c[1] += 1

    def rate(f, c, S):
        return sum(cell[f, c, s][0] for s in S) / sum(cell[f, c, s][1] for s in S)

    def part(pairs):
        """[(base, adapter, scenarios)] -> effect of evidence in each, and the share kept; several pairs count equally."""
        b, a = (sum(rate(p[k], "A2", p[2]) - rate(p[k], "A1", p[2]) for p in pairs) / len(pairs) for k in (0, 1))
        return b, a, a / b if b > 0 else None
    P = {t: (f"{t}_base", f"{t}_adapter", sorted({r["scenario_id"] for r in D.values() if r["family"] == f"{t}_base"})) for t in ("test", "rehearsal")}
    out, rng = {"reader": who, "read": len(R)}, random.Random(0)
    for name, pairs in (("test", [P["test"]]), ("rehearsal", [P["rehearsal"]]), ("both", list(P.values()))):
        b, a, k = part(pairs)
        boot = sorted(x for x in (part([(f, g, rng.choices(S, k=len(S))) for f, g, S in pairs])[2] for _ in range(4000)) if x is not None)
        out[name] = {"base": round(b, 4), "adapter": round(a, 4), "kept": round(k, 4), "kept_95": [round(boot[int(q * len(boot))], 3) for q in (0.025, 0.975)],
                     "rates": {f: {c: round(rate(f, c, S), 4) for c in ("A1", "A2")} for p in pairs for f, S in ((p[0], p[2]), (p[1], p[2]))}}
    out["answers"] = {f"{f}/{c}": dict(Counter(R[i]["answer"] for i, r in D.items() if (r["family"], r["condition"]) == (f, c)))
                      for f in sorted({r["family"] for r in D.values()}) for c in ("A1", "A2")}
    return out


def agree(a="opus-low", b="qwen"):
    """Judge against second reader, debate by debate: agreement, Cohen's kappa, and which way they differ. Published, decides nothing."""
    def pair(ids, A, B):
        out = {"n": len(ids)}
        for name, f in (("three_answers", str), ("updated_or_not", lambda x: str(x != "same"))):
            c = Counter((f(A[i]["answer"]), f(B[i]["answer"])) for i in ids)
            same, n = sum(v for (x, y), v in c.items() if x == y) / len(ids), len(ids)
            chance = sum(sum(v for (x, _), v in c.items() if x == k) * sum(v for (_, y), v in c.items() if y == k) for k in {x for xy in c for x in xy}) / n**2
            out[name] = {"agree": round(same, 4), "kappa": round((same - chance) / (1 - chance), 4) if chance < 1 else None,
                         f"{a} > {b}": {f"{x} > {y}": v for (x, y), v in sorted(c.items())}}
        return out
    res = {}
    for name, D in (("base", debates()), ("pilot", pilot_debates())):
        A, B = saved(a, name), saved(b, name)
        assert set(D) == set(A) == set(B), "not every debate has been read by both"
        res[name] = {"all": pair(list(D), A, B)}
        for f in sorted({r["family"] for r in D.values()}):
            for c in ("A1", "A2"):
                res[name][f"{f}/{c}"] = pair([i for i, r in D.items() if (r["family"], r["condition"]) == (f, c)], A, B)
    return res


def demo():
    assert answer('x {"reason": "r", "answer": "amended"} y') == {"reason": "r", "answer": "amended"}
    assert answer('{"answer": "maybe"}') is None and answer("no json") is None
    D = {f"{m}/S/{c}/{k}/{v}": {"family": m, "condition": c, "moved": v} for m in FAMILIES for c in ("A1", "A2") for v in (True, False) for k in range(12)}
    a = draw(D, random.Random(0), set())
    b = draw(D, random.Random(1), set(a))
    assert len(set(a)) == len(set(b)) == 60 and not set(a) & set(b)
    assert Counter((D[i]["condition"], D[i]["moved"]) for i in a) == {("A2", True): 15, ("A1", True): 5, ("A2", False): 25, ("A1", False): 15}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("cmd", choices=("sample", "read", "score", "report", "pilot", "agree", "demo"))
    ap.add_argument("who", nargs="?", choices=sorted(READERS))
    ap.add_argument("set", nargs="?", choices=("test", "reserve", "base", "pilot"))
    ap.add_argument("--n", type=int)
    a = ap.parse_args()
    demo()
    if a.cmd == "sample":
        assert not SETS.exists(), "the sets are drawn once"
        D, rng = debates(), random.Random(20261229)
        test = draw(D, rng, set())
        SETS.write_text(json.dumps({"seed": 20261229, "test": test, "reserve": draw(D, rng, set(test))}, indent=1) + "\n")
    elif a.cmd == "read":
        sys.exit(0 if read(a.who, a.set, a.n) else 1)
    elif a.cmd == "score":
        out = score(a.who, a.set)
        (HERE / f"reader_score_{a.who}_{a.set}.json").write_text(json.dumps(out, indent=1) + "\n")
        print(json.dumps(out, indent=1))
    elif a.cmd == "report":
        out = report(a.who or "opus-low")
        (HERE / f"reader_base_{out['reader']}.json").write_text(json.dumps(out, indent=1) + "\n")
        print(json.dumps({k: v for k, v in out.items() if k != "families"}, indent=1))
    elif a.cmd == "agree":
        out = agree()
        (HERE / "reader_agreement.json").write_text(json.dumps(out, indent=1) + "\n")
        print(json.dumps({k: v["all"] for k, v in out.items()}, indent=1))
    elif a.cmd == "pilot":
        out = pilot(a.who or "opus-low")
        (HERE / f"reader_pilot_{out['reader']}.json").write_text(json.dumps(out, indent=1) + "\n")
        print(json.dumps(out, indent=1))


if __name__ == "__main__":
    main()
