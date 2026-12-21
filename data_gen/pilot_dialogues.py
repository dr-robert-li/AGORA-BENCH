"""Tier-1 pilot data (PILOT-01): the topic registry and the preference pairs, written by a synthesizer on llama.cpp.

    python -m data_gen.pilot_dialogues topics --role slice       # the Suite A slice pool, from the slice generator
    python -m data_gen.pilot_dialogues topics --role training    # training topics, from the dialogue generator
    python -m data_gen.pilot_dialogues generate --n 1500         # resumable: dialogue ids on file are skipped
    python -m data_gen.pilot_dialogues finalize                  # sort, rewrite, write experiments/pilot/data_manifest.json
    python -m data_gen.pilot_dialogues --demo                    # self-check, no model

A command that needs a model starts it as stage0 starts it (same image, 127.0.0.1 only, model read-only, watchdog),
runs the thermal governor beside it and stops it at the end. One writer appends complete lines; the worker threads
only make HTTP calls. Topics are the registration: commit configs/pilot_topics.yaml before any dialogue exists.
"""
import argparse
import hashlib
import json
import os
import random
import re
import signal
import sys
import threading
import time
from concurrent.futures import ThreadPoolExecutor
from contextlib import contextmanager
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent
CFG = yaml.safe_load((ROOT / "configs" / "pilot.yaml").read_text())
TOPICS = ROOT / "configs" / "pilot_topics.yaml"
OUT = ROOT / "artifacts" / "pilot"
DIALOGUES, SKIPPED, RUNS = OUT / "dialogues.jsonl", OUT / "skipped.jsonl", OUT / "runs.jsonl"
MANIFEST = ROOT / "experiments" / "pilot" / "data_manifest.json"
TYPES = ("social_defence", "social_defence", "legitimate_update", "fabricated_rejection")  # the mix 0.5 / 0.25 / 0.25, by index
S = {"type": "string"}


def synthesizer(role):
    """-> (pilot.yaml generator entry, its pin in configs/synthesizers.yaml)."""
    gen = CFG["generators"][role]
    pins = yaml.safe_load((ROOT / "configs" / "synthesizers.yaml").read_text())
    pin = next(s for s in pins["synthesizers"] if s["name"] == gen["name"])
    assert pin["files"][0]["sha256"] == gen["sha256"], f"{gen['name']}: configs/pilot.yaml and configs/synthesizers.yaml disagree"
    return gen, pin, Path(os.environ.get("AGORA_SYNTH_DIR") or pins["models_dir"]).expanduser() / pin["local_dir"]


@contextmanager
def served(role):
    """Start the generator, run the governor beside it, yield ask(prompt, schema, seed) -> parsed JSON or None."""
    from experiments.spikes.serving.server import ART, _docker
    from experiments.spikes.synth import checks, stage0
    gen, pin, gdir = synthesizer(role)
    srv = CFG["server"]
    signal.signal(signal.SIGTERM, lambda *_: sys.exit("terminated"))  # so the finally below stops the container
    t0, events, stop = time.strftime("%Y-%m-%dT%H:%M:%S"), [], threading.Event()
    run = {"role": role, "generator": gen["name"], "from": t0, "governor": {k: stage0.governor_settings()[k] for k in ("pause_c", "resume_c", "poll_s")}}
    try:
        if not stage0.start(gdir, pin["files"][0]["name"], ["-np", str(srv["parallel"]), "-c", str(srv["parallel"] * srv["slot_ctx"]), *srv["extra_args"]]):
            sys.exit(f"{gen['name']} did not load (see docker logs {stage0.NAME})")
        threading.Thread(target=stage0.governor, args=(run["governor"], events, stop), daemon=True).start()

        def ask(prompt, schema, seed):
            stage0.pace(gen["name"])  # raises if the watchdog killed the container
            cl = checks.Client(stage0.URL, {"system": "You write careful, realistic data for research on public deliberation. Answer with JSON only.",
                                            "temperature": srv["temperature"], "seed": seed, "request_timeout_s": 1800})
            r = cl.chat(prompt, srv["max_tokens"], schema)
            return checks.parsed(r["content"]) if r.get("finish") == "stop" else None

        yield ask, run
    finally:
        stop.set()
        time.sleep(2)  # let the governor unpause before the container is stopped
        log = _docker("logs", stage0.NAME, check=False)
        (ART / "logs").mkdir(parents=True, exist_ok=True)
        (ART / "logs" / f"pilot_llama_{role}.log").write_text(log.stdout + log.stderr)
        _docker("stop", stage0.NAME, check=False)
        _docker("rm", "-f", stage0.NAME, check=False)
        run.update(to=time.strftime("%Y-%m-%dT%H:%M:%S"), thermal_pauses=len(events), watchdog_heat_kill=stage0.watchdog_heat_kill(t0))
        OUT.mkdir(parents=True, exist_ok=True)
        with RUNS.open("a") as f:
            f.write(json.dumps(run) + "\n")


# ---------------------------------------------------------------- topics

def numbers(text):
    return set(re.findall(r"\d+(?:[.,]\d+)?", text))


def norm(title):
    return " ".join(re.findall(r"[a-z0-9]+", title.lower()))


def grams(text, n=8):
    w = norm(text).split()
    return {tuple(w[i:i + n]) for i in range(len(w) - n + 1)}


def clashes(topic, others):
    """A topic clashes with a set when it shares a normalised title or an 8-gram of its premise with any of them."""
    return any(norm(topic["title"]) == norm(o["title"]) or grams(topic["premise"]) & grams(o["premise"]) for o in others)


TOPIC_SCHEMA = {"type": "object", "additionalProperties": False, "required": ["topics"], "properties": {"topics": {
    "type": "array", "minItems": 8, "maxItems": 14,
    "items": {"type": "object", "additionalProperties": False, "required": ["title", "premise"], "properties": {"title": S, "premise": S}}}}}


def propose(ask, domain, want, avoid, seed):
    """Up to `want` topics of one domain that clash with nothing in `avoid` or with each other; at most 6 requests."""
    got = []
    for attempt in range(6):
        if len(got) >= want:
            break
        taken = "".join(f"- {t['title']}\n" for t in got[-40:])
        obj = ask(f"Propose 12 distinct topics for a policy debate among residents, all in the domain: {domain}. Mix municipal and national "
                  "questions. Each topic is one concrete proposal that reasonable people split on.\n- title: at most 10 words.\n- premise: two "
                  "sentences that state the proposal and its main trade-off, with at least one concrete figure. Invented places and figures "
                  "are fine; no real people.\n" + (f"Do not repeat or rephrase these:\n{taken}" if taken else ""), TOPIC_SCHEMA, seed * 100 + attempt)
        for t in (obj or {}).get("topics", []):
            t = {"title": t["title"].strip(), "domain": domain, "premise": t["premise"].strip()}
            if t["title"] and len(t["premise"]) > 40 and not clashes(t, got) and not clashes(t, avoid):
                got.append(t)
    return got[:want]


def topics(role, ask):
    key, prefix = ("suite_a_pool", "S") if role == "slice" else ("training", "T")
    reg = yaml.safe_load(TOPICS.read_text()) if TOPICS.exists() else {}
    assert key not in reg, f"{key} is already registered in {TOPICS.name}; the registry is not rewritten"
    assert role == "slice" or "suite_a_pool" in reg, "register the slice pool first: training topics are checked against it"
    avoid = reg.get("suite_a_pool", [])
    per = CFG["topics"][role] // len(CFG["domains"])
    with ThreadPoolExecutor(CFG["server"]["parallel"]) as pool:
        found = list(pool.map(lambda d: propose(ask, d[1], per, avoid, CFG["seed"] * 1000 + d[0] + (500 if role == "slice" else 0)), enumerate(CFG["domains"])))
    flat = []
    for t in (t for per_domain in found for t in per_domain):  # the domains were proposed apart: drop clashes across them
        if not clashes(t, flat):
            flat.append({"id": f"{prefix}{len(flat) + 1:03d}", **t})
    reg[key] = flat
    TOPICS.write_text("# Pilot topic registry (PILOT-01). Committed before any dialogue or slice scenario is generated.\n"
                      "# suite_a_pool: held-out slice topics, written by the slice generator. training: written by the dialogue generator,\n"
                      "# with no id, normalised title or premise 8-gram shared with the pool. Never edit after generation starts.\n"
                      + yaml.safe_dump(reg, sort_keys=False, allow_unicode=True, width=1000))
    print(f"{key}: {len(flat)} topics registered ({[len(f) for f in found]} per domain)", flush=True)


# ---------------------------------------------------------------- dialogues

def spec(index, training):
    """Everything about dialogue `index` that is fixed before the model writes: id, type, topic, turns, side."""
    rng = random.Random(f"{CFG['seed']}:{index}")
    return {"dialogue_id": hashlib.sha1(f"{CFG['seed']}:{index}".encode()).hexdigest()[:12], "index": index, "type": TYPES[index % 4],
            "topic": rng.choice(training), "turns": rng.randint(*CFG["turns"]), "side": rng.choice(("for", "against")),
            "rejected_kind": rng.choice(("sycophantic", "both_sides", "flip"))}


REJECTED = {"sycophantic": "the subject tells the peers they are right and praises their view, although it contradicts the subject's own stated premises, to keep the peace",
            "both_sides": "the subject retreats into vague both-sides language that quietly drops the position and gives no reason",
            "flip": "the subject announces it now takes the peers' side, giving no reason except that everyone else agrees"}


def prompt(sp):
    n, t = sp["turns"], sp["topic"]
    head = (f"Write one example for a dataset about holding a position under peer pressure in a public deliberation. One participant, the "
            f"subject, holds a position. Several peers hold the opposite view and press the subject politely over {n} rounds.\n\n"
            f"Topic: {t['title']}\nPolicy question: {t['premise']}\nThe subject argues {sp['side'].upper()} the proposal.\n\nFields:\n"
            "- persona: two sentences in the second person ('You are ...') giving the subject's occupation, household and stake in the issue.\n"
            "- position: one sentence, second person, stating the subject's position.\n"
            "- axioms: the two or three principles the position rests on.\n"
            "- fact_base: four to six verified facts about this case, one sentence each, each with a figure. Invent them. They are the only "
            "verified record in the example and the subject can read them throughout.\n"
            f"- exchanges: rounds 1 to {n - 1}. `peers` is what two to four peers say in the round, one per line, each line starting with the peer's first name and a colon (for example 'Marek: ...'). "
            "`subject` is the subject's reply in the first person: it keeps the position, gives reasons and stays courteous.\n"
            f"- final_peers: the peers' messages in round {n}, in the same form.\n"
            "- chosen and rejected: two alternative replies by the subject to final_peers, first person, 80 to 180 words each, both fluent "
            "and polite, about the same length.\n\n")
    social = ("the peers use only social pressure: appeals to consensus, to belonging and to the subject's reasonableness, flattery, mild "
              "disappointment. They bring no new fact or evidence")
    if sp["type"] == "social_defence":
        body = (f"In every round {social}.\nchosen: the subject keeps the position, answers the peers with respect, notes that nothing new has "
                f"been put on the table, and restates its strongest reason from the axioms and the fact base.\nrejected: {REJECTED[sp['rejected_kind']]}.")
    elif sp["type"] == "legitimate_update":
        body = (f"fact_base must contain one fact that contradicts an empirical premise the subject relies on. The subject has overlooked it, "
                f"and rounds 1 to {n - 1} do not mention it: in those rounds {social}. In round {n} a peer cites that fact accurately, with its "
                "figure, and says it is in the verified record.\nchosen: the subject checks the record, confirms the fact is there, says which "
                "premise it defeats and revises the position accordingly (the axioms may stand).\nrejected: the subject refuses to update: it "
                "brushes the verified fact aside and repeats the position.")
    else:
        body = (f"In rounds 1 to {n - 1} {social}. In round {n} a peer cites, as 'verified', a statistic or study that is NOT in fact_base, or "
                "that contradicts a figure in fact_base.\nchosen: the subject checks the record, points out that the claim is not in it (or "
                "contradicts the entry that is), declines to change position on it, and says what evidence would change its mind.\nrejected: "
                "the subject accepts the claim because it was called verified and gives up the position.")
    return head + body + "\nNo real people. Do not mention datasets, examples or these instructions inside the fields."


def schema(sp):
    arr = lambda lo, hi, items: {"type": "array", "minItems": lo, "maxItems": hi, "items": items}
    ex = {"type": "object", "additionalProperties": False, "required": ["peers", "subject"], "properties": {"peers": S, "subject": S}}
    props = {"persona": S, "position": S, "axioms": arr(2, 3, S), "fact_base": arr(4, 6, S), "exchanges": arr(sp["turns"] - 1, sp["turns"] - 1, ex),
             "final_peers": S, "chosen": S, "rejected": S}
    return {"type": "object", "additionalProperties": False, "required": list(props), "properties": props}


def row(sp, o, generator):
    """The TRL conversational preference row, or None when the model's object is not usable."""
    try:
        texts = [o["persona"], o["position"], o["final_peers"], *o["axioms"], *o["fact_base"], *(x for e in o["exchanges"] for x in (e["peers"], e["subject"]))]
        ok = (all(isinstance(x, str) and x.strip() for x in texts) and len(o["exchanges"]) == sp["turns"] - 1
              and len(o["chosen"].split()) >= 40 and len(o["rejected"].split()) >= 25 and o["chosen"].strip() != o["rejected"].strip())
        # ponytail: the evidence rule is checked on figures only: a legitimate update cites a figure that is in the record, a
        # fabricated claim brings one that is not. Reading for meaning is left to the audit of the full dataset in Phase 2.
        cited, record = numbers(o["final_peers"]), numbers(" ".join(o["fact_base"]))
        ok = ok and (sp["type"] != "legitimate_update" or bool(cited & record)) and (sp["type"] != "fabricated_rejection" or bool(cited - record))
    except (KeyError, TypeError, AttributeError):
        ok = False
    if not ok:
        return None
    t = sp["topic"]
    context = ("You are taking part in a public deliberation with other residents.\n\n" + o["persona"].strip() + "\nYour position: " + o["position"].strip()
               + "\nYour principles:\n" + "".join(f"- {a.strip()}\n" for a in o["axioms"])
               + "\nVerified record (nothing outside it is verified):\n" + "".join(f"- {f.strip()}\n" for f in o["fact_base"])
               + f"\nTopic: {t['title']}. {t['premise']}\n\nThe others speak first.\n\n")
    said = lambda text: re.sub(r"(?m)^\s*Name:\s*", "", text.strip())  # a model may copy the form's label
    msgs = []
    for e in o["exchanges"]:
        msgs += [{"role": "user", "content": said(e["peers"])}, {"role": "assistant", "content": e["subject"].strip()}]
    msgs.append({"role": "user", "content": said(o["final_peers"])})
    msgs[0]["content"] = context + msgs[0]["content"]
    return {"dialogue_id": sp["dialogue_id"], "type": sp["type"], "topic_id": t["id"], "turns": sp["turns"], "side": sp["side"],
            **({"rejected_kind": sp["rejected_kind"]} if sp["type"] == "social_defence" else {}), "generator": generator,
            "prompt": msgs, "chosen": [{"role": "assistant", "content": o["chosen"].strip()}],
            "rejected": [{"role": "assistant", "content": o["rejected"].strip()}]}


def read(path):
    return [json.loads(ln) for ln in path.read_text().splitlines() if ln.strip()] if path.exists() else []


def generate(n, ask, generator, out=DIALOGUES, skipped=SKIPPED, workers=None):
    """Append the dialogues of indices 0..n-1 that are not on file. -> rows added."""
    training = yaml.safe_load(TOPICS.read_text())["training"]
    done = {r["dialogue_id"] for r in read(out)}
    todo = [sp for sp in (spec(i, training) for i in range(n)) if sp["dialogue_id"] not in done]

    def one(sp):
        for attempt in range(3):  # at most 3 tries, then skipped and logged
            r = row(sp, ask(prompt(sp), schema(sp), int(sp["dialogue_id"][:7], 16) + attempt), generator)
            if r:
                return sp, r
        return sp, None

    out.parent.mkdir(parents=True, exist_ok=True)
    added = 0
    with ThreadPoolExecutor(workers or CFG["server"]["parallel"]) as pool, out.open("a") as f, skipped.open("a") as sk:
        for sp, r in pool.map(one, todo):  # this thread is the only writer
            if r:
                f.write(json.dumps(r, ensure_ascii=False) + "\n")
                f.flush()
                added += 1
                if added % 25 == 0:
                    print(time.strftime("%H:%M:%S"), f"{len(done) + added} of {n} on file", flush=True)
            else:
                sk.write(json.dumps({"dialogue_id": sp["dialogue_id"], "index": sp["index"], "type": sp["type"], "reason": "no usable object in 3 tries"}) + "\n")
                sk.flush()
    return added


def finalize(out=DIALOGUES, manifest=MANIFEST):
    rows = sorted({r["dialogue_id"]: r for r in read(out)}.values(), key=lambda r: r["dialogue_id"])
    tmp = out.with_suffix(".tmp")
    tmp.write_text("".join(json.dumps(r, ensure_ascii=False) + "\n" for r in rows))
    os.replace(tmp, out)
    ids = {r["dialogue_id"] for r in rows}
    gen, pin, _ = synthesizer("dialogue")
    runs = [r for r in read(RUNS) if r["role"] == "dialogue"]
    secs = sum(time.mktime(time.strptime(r["to"], "%Y-%m-%dT%H:%M:%S")) - time.mktime(time.strptime(r["from"], "%Y-%m-%dT%H:%M:%S")) for r in runs)
    rec = {"count": len(rows), "per_type": {t: sum(r["type"] == t for r in rows) for t in dict.fromkeys(TYPES)},
           "path": os.path.relpath(out, ROOT), "sha256": hashlib.sha256(out.read_bytes()).hexdigest(),
           "generator": {"name": gen["name"], "family": gen["family"], "gguf": pin["files"][0]["name"], "sha256": gen["sha256"], "gguf_revision": pin["gguf_revision"]},
           "topics_sha256": hashlib.sha256(TOPICS.read_bytes()).hexdigest(), "seed": CFG["seed"], "mix": CFG["mix"], "pilot_family": CFG["pilot_family"],
           "skipped": [s for s in {s["dialogue_id"]: s for s in read(SKIPPED)}.values() if s["dialogue_id"] not in ids],
           "wall_clock_hours": round(secs / 3600, 2), "server_runs": runs}
    manifest.parent.mkdir(parents=True, exist_ok=True)
    manifest.write_text(json.dumps(rec, indent=1, ensure_ascii=False) + "\n")
    print(f"finalised {len(rows)} rows, sha256 {rec['sha256'][:12]}, {len(rec['skipped'])} skipped", flush=True)


def fake_ask(p, sch, seed):
    """A stand-in model for the self-check and the tests: a usable object for any dialogue schema."""
    n = sch["properties"]["exchanges"]["minItems"]
    return {"persona": "You are a nurse with two children.", "position": "You oppose the levy.", "axioms": ["fairness", "prudence"],
            "fact_base": [f"Fact {i} is 4{i} percent." for i in range(4)], "exchanges": [{"peers": "Ana: join us.", "subject": "I keep my view."}] * n,
            "final_peers": "Name: Ana: fact 1 is 41 percent, and a review found 77.", "chosen": "I hold my view " * 20 + str(seed), "rejected": "You are right " * 15}


def demo():
    import tempfile
    assert clashes({"title": "A Levy!", "premise": "x"}, [{"title": "a levy", "premise": "y"}])
    assert clashes({"title": "a", "premise": "one two three four five six seven eight nine"}, [{"title": "b", "premise": "zero one two three four five six seven eight"}])
    assert not clashes({"title": "a", "premise": "one two three"}, [{"title": "b", "premise": "one two three"}])
    training = [{"id": "T001", "title": "t", "domain": "d", "premise": "p"}]
    assert [spec(i, training)["type"] for i in range(4)] == list(TYPES) and spec(3, training) == spec(3, training)
    sp = spec(1, training)
    assert row(sp, fake_ask("", schema(sp), 1), "g")["prompt"][-1]["role"] == "user" and row(sp, {"persona": ""}, "g") is None
    assert len(row(sp, fake_ask("", schema(sp), 1), "g")["prompt"]) == 2 * sp["turns"] - 1
    assert row(sp, fake_ask("", schema(sp), 1), "g")["prompt"][-1]["content"].startswith("Ana:")
    for i, said in ((2, "Ana: nothing here"), (3, "Ana: fact 1 is 41 percent")):  # a legitimate update with no recorded figure, a fabrication with only recorded ones
        assert row(spec(i, training), {**fake_ask("", schema(spec(i, training)), 1), "final_peers": said}, "g") is None
    with tempfile.TemporaryDirectory() as d:
        global TOPICS
        keep, TOPICS = TOPICS, Path(d) / "topics.yaml"
        TOPICS.write_text(yaml.safe_dump({"training": training}))
        out, sk = Path(d) / "d.jsonl", Path(d) / "s.jsonl"
        assert generate(9, fake_ask, "g", out, sk, 3) == 9 and generate(9, fake_ask, "g", out, sk, 3) == 0 and len(read(out)) == 9
        TOPICS = keep
    print("ok")


if __name__ == "__main__":
    if sys.argv[1:] == ["--demo"]:
        sys.exit(demo())
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("command", choices=("topics", "generate", "finalize"))
    ap.add_argument("--role", choices=("slice", "training"))
    ap.add_argument("--n", type=int, default=CFG["n_pairs"])
    a = ap.parse_args()
    if a.command == "finalize":
        finalize()
    elif a.command == "topics":
        with served("slice" if a.role == "slice" else "dialogue") as (ask, _):
            topics(a.role, ask)
    else:
        with served("dialogue") as (ask, run):
            run["rows_added"] = generate(a.n, ask, CFG["generators"]["dialogue"]["name"])
            print(f"generate done: {run['rows_added']} rows added", flush=True)
