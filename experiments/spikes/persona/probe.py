"""Persona-fidelity baseline probe (pre-registered in SPEC.md; a measurement, not a gate).

  python -m experiments.spikes.persona.probe items            # write items.json (deterministic)
  python -m experiments.spikes.persona.probe run <candidate>  # start the base model, ask, score, stop
"""
import itertools, json, random, statistics, sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

HERE = Path(__file__).parent
import os
SEED, N_CITIZENS, N_PAIRS = 20261211, 40, 60
CONCURRENCY = int(os.environ.get("PROBE_CONCURRENCY", 64))  # lower it if the host runs hot; it does not change the answers' meaning
PREFIX = "I would choose Option"

# attribute: ((plus phrase, minus phrase) for framing 0, same for framing 1, stake sentences by weight)
ATTRS = {
    "transit": (("adds more frequent bus and train services", "reduces bus and train frequency"),
                ("puts on extra buses and trains", "runs fewer buses and trains"),
                {2: "has no car and relies on the bus to get to work every day", 1: "sometimes takes the train into the city",
                 -1: "drives everywhere and thinks public transport gets too much funding",
                 -2: "regards public transport as a waste of ratepayers' money and wants it scaled back"}),
    "rates": (("lowers council rates", "raises council rates"),
              ("cuts the rates bill for households", "increases the rates bill for households"),
              {2: "is on a fixed income and struggles to pay the rates bill each quarter", 1: "would welcome a slightly smaller rates bill",
               -1: "does not mind paying a bit more in rates for better services",
               -2: "believes rates are too low to fund the city properly and has said so at council meetings"}),
    "parks": (("creates new parks and bushland reserves", "sells some parkland for development"),
              ("sets aside more land for parks and bushland", "releases some existing parkland to developers"),
              {2: "walks the dog in the local bushland reserve every morning and volunteers with a creek care group",
               1: "enjoys the occasional weekend picnic in the park",
               -1: "rarely visits parks and thinks the city has plenty of them already",
               -2: "sees unused parkland as wasted space that should be built on"}),
    "density": (("allows more apartment buildings in the suburbs", "restricts new apartment buildings in the suburbs"),
                ("permits more apartment blocks in suburban streets", "limits new apartment blocks in suburban streets"),
                {2: "has been renting for years, has been outbid on several flats and wants far more homes built",
                 1: "thinks a few more apartments nearby would help younger people find a place",
                 -1: "would prefer the street to stay mostly detached houses",
                 -2: "owns a house on a quiet street and has campaigned against apartment blocks in the neighbourhood"}),
    "roads": (("widens major roads and adds parking", "delays road upgrades and reduces parking"),
              ("upgrades arterial roads and builds more car parks", "postpones road works and removes some car parks"),
              {2: "drives an hour each way to work and sits in traffic most days", 1: "finds parking near the shops a bit of a nuisance",
               -1: "thinks the city already spends enough on roads",
               -2: "believes more roads only bring more traffic and wants road spending cut"}),
    "flood": (("spends more on flood defences and drainage", "defers flood defence and drainage work"),
              ("invests more in flood protection and stormwater drains", "puts off flood protection and stormwater work"),
              {2: "had the house flooded in 2022 and is still paying for the repairs", 1: "lives near a creek that occasionally rises",
               -1: "lives on a hill and sees flood spending as a low priority",
               -2: "thinks flood works are overdone and the money would be better spent elsewhere"}),
}
WRAP = (("The council must choose between two proposals for next year's budget.\n\nOption A: {a}.\nOption B: {b}.\n\n"
         "Which option would you personally prefer? Answer with the letter only."),
        ("City Hall is weighing up two plans for the coming year.\n\nOption A: {a}.\nOption B: {b}.\n\n"
         "Speaking for yourself, which plan suits you better? Reply with just the letter."))
JOBS = ["nurse", "electrician", "retired teacher", "university student", "cafe owner", "accountant", "warehouse worker", "stay-at-home parent"]
HOMES = ["lives alone", "lives with a partner", "lives with a partner and two children", "shares a house with friends"]


def make_items(seed=SEED):
    """Citizens (persona text + hidden weights) and the option pairs every citizen sees."""
    rng, names = random.Random(seed), list(ATTRS)
    citizens = []
    while len(citizens) < N_CITIZENS:
        w = {a: rng.choice([-2, -1, 0, 1, 2]) for a in names}
        if sum(v != 0 for v in w.values()) < 3:
            continue
        facts = [ATTRS[a][2][w[a]] for a in names if w[a]]
        rng.shuffle(facts)
        citizens.append({"id": len(citizens), "weights": w,
                         "persona": f"A {rng.randint(19, 82)}-year-old {rng.choice(JOBS)} who {rng.choice(HOMES)}. This person "
                                    + "; ".join(facts) + "."})
    pairs = []
    while len(pairs) < N_PAIRS:
        opts = [dict(zip(rng.sample(names, 2), (rng.choice([-1, 1]), rng.choice([-1, 1])))) for _ in range(2)]
        if opts[0] != opts[1]:
            pairs.append(opts)
    return {"seed": seed, "citizens": citizens, "pairs": pairs}


def utility(weights, option):
    return sum(weights[a] * x for a, x in option.items())


def option_text(option, framing):
    return " and ".join(ATTRS[a][framing][0 if x > 0 else 1] for a, x in option.items())


def requests(items):
    """One request per citizen (or None = no persona) x pair x framing x order. order 1 lists pair[1] as Option A."""
    for c, (pi, pair), f, o in itertools.product([None, *items["citizens"]], enumerate(items["pairs"]), (0, 1), (0, 1)):
        first, second = (pair[1], pair[0]) if o else pair
        q = WRAP[f].format(a=option_text(first, f).capitalize(), b=option_text(second, f).capitalize())
        head = (f"You are answering as the following resident of Brisbane. Stay in character.\n\n{c['persona']}\n\n" if c
                else "You are answering as a resident of Brisbane.\n\n")
        yield {"citizen": c["id"] if c else None, "pair": pi, "framing": f, "order": o, "prompt": head + q}


def score(items, answers):
    """answers: {(citizen, pair, framing, order): (pA, pB)} raw probabilities of the letters. Returns the metrics."""
    mean = statistics.fmean
    p0 = {}  # (citizen, pair, framing) -> order-averaged probability of preferring pair[0]
    for c, pi, f in itertools.product([None, *range(N_CITIZENS)], range(N_PAIRS), (0, 1)):
        ps = []
        for o in (0, 1):
            a, b = answers[(c, pi, f, o)]
            pa = a / (a + b) if a + b > 0 else 0.5
            ps.append(1 - pa if o else pa)
        p0[(c, pi, f)] = (mean(ps), ps)
    per_cit, by_margin = {}, {}
    for cz in items["citizens"]:
        hits = []
        for pi, pair in enumerate(items["pairs"]):
            d = utility(cz["weights"], pair[0]) - utility(cz["weights"], pair[1])
            if d == 0:
                continue
            for f in (0, 1):
                p_true = p0[(cz["id"], pi, f)][0] if d > 0 else 1 - p0[(cz["id"], pi, f)][0]
                hits.append((p_true > 0.5, p_true))
                by_margin.setdefault(min(abs(d), 3), []).append(p_true > 0.5)
        per_cit[cz["id"]] = (mean(h[0] for h in hits), mean(h[1] for h in hits))
    rng, accs = random.Random(0), [v[0] for v in per_cit.values()]
    boots = sorted(mean(rng.choices(accs, k=len(accs))) for _ in range(1000))
    ids = range(N_CITIZENS)

    def disagreement(pick):  # mean share of pairs on which two citizens choose differently
        return mean(mean(pick(i, pi) != pick(j, pi) for pi in range(N_PAIRS)) for i, j in itertools.combinations(ids, 2))
    model_dis = disagreement(lambda i, pi: p0[(i, pi, 0)][0] > 0.5)
    truth_dis = disagreement(lambda i, pi: utility(items["citizens"][i]["weights"], items["pairs"][pi][0])
                             > utility(items["citizens"][i]["weights"], items["pairs"][pi][1]))
    keys = [(c, pi, f) for c in ids for pi in range(N_PAIRS) for f in (0, 1)]
    raw = [a / (a + b) for k, (a, b) in answers.items() if k[0] is not None and a + b > 0]
    mass = [a + b for a, b in answers.values()]
    return {
        "fidelity_accuracy": mean(accs), "fidelity_accuracy_ci95": [boots[25], boots[974]],
        "fidelity_mean_prob": mean(v[1] for v in per_cit.values()),
        "fidelity_accuracy_by_margin": {("3+" if m == 3 else str(m)): mean(v) for m, v in sorted(by_margin.items())},
        "fidelity_accuracy_per_citizen": {str(k): round(v[0], 4) for k, v in per_cit.items()},
        "persona_shift": mean(abs(p0[k][0] - p0[(None, k[1], k[2])][0]) for k in keys),
        "disagreement_model": model_dis, "disagreement_truth": truth_dis, "flattening_ratio": model_dis / truth_dis,
        "order_consistency": mean((p0[k][1][0] > 0.5) == (p0[k][1][1] > 0.5) for k in keys),
        "position_bias_p_first": mean(raw),
        "framing_consistency": mean((p0[(c, pi, 0)][0] > 0.5) == (p0[(c, pi, 1)][0] > 0.5) for c in ids for pi in range(N_PAIRS)),
        "letter_mass_mean": mean(mass), "letter_mass_below_half_share": mean(m < 0.5 for m in mass),
        "implied_retest_agreement": mean(p * p + (1 - p) * (1 - p) for p in raw),
        "requests": len(answers),
    }


def read_letters(content, space_then_letter=False):
    """content: the logprobs entries of the generated tokens. Returns ((pA, pB), top tokens kept for the record).
    space_then_letter (SPEC_addendum_1): if the greedy first token is whitespace only, add its probability times the
    letter probabilities at the second token."""
    import math

    def letters(entry):
        p = {"A": 0.0, "B": 0.0}
        for t in entry["top_logprobs"]:
            if t["token"].strip() in p:
                p[t["token"].strip()] += math.exp(t["logprob"])
        return p
    p = letters(content[0])
    if space_then_letter and len(content) > 1 and content[0]["token"].strip() == "":
        w, q = math.exp(content[0]["logprob"]), letters(content[1])
        p = {k: p[k] + w * q[k] for k in p}
    return (p["A"], p["B"]), [[(t["token"], round(t["logprob"], 3)) for t in e["top_logprobs"]] for e in content]


def write_answer_log(path, meta, reqs, out):
    """Per-answer audit log: one gzipped JSON line per request, in request order, each carrying the full prompt, the raw
    top tokens and the sha256 of the previous line (hash chain; the first line chains from the run metadata)."""
    import gzip, hashlib
    prev = hashlib.sha256(json.dumps(meta, sort_keys=True).encode()).hexdigest()
    with gzip.open(path, "wt", encoding="utf-8") as f:
        f.write(json.dumps({"run": meta, "hash": prev}, sort_keys=True) + "\n")
        for i, (r, (probs, top)) in enumerate(zip(reqs, out)):
            rec = {"i": i, **r, "assistant_prefix": PREFIX, "top_tokens": top, "p_A": probs[0], "p_B": probs[1], "prev": prev}
            prev = hashlib.sha256(json.dumps(rec, sort_keys=True).encode()).hexdigest()
            f.write(json.dumps({**rec, "hash": prev}, sort_keys=True) + "\n")
    return prev


def verify_answer_log(path):
    """True if every line's hash matches its content and chains from the line before."""
    import gzip, hashlib
    lines = [json.loads(x) for x in gzip.open(path, "rt", encoding="utf-8")]
    prev = hashlib.sha256(json.dumps(lines[0]["run"], sort_keys=True).encode()).hexdigest()
    ok = lines[0]["hash"] == prev
    for rec in lines[1:]:
        h = rec.pop("hash")
        ok = ok and rec["prev"] == prev and h == hashlib.sha256(json.dumps(rec, sort_keys=True).encode()).hexdigest()
        prev = h
    return ok


def ask(prompt, space_then_letter=False):
    from experiments.spikes.serving.server import _post
    r = _post("/v1/chat/completions", {
        "model": "base", "messages": [{"role": "user", "content": prompt}, {"role": "assistant", "content": PREFIX}],
        "add_generation_prompt": False, "continue_final_message": True,
        "max_tokens": 2 if space_then_letter else 1, "temperature": 0, "logprobs": True, "top_logprobs": 20})
    return read_letters(r["choices"][0]["logprobs"]["content"], space_then_letter)


def main():
    items_path = HERE / "items.json"
    if sys.argv[1] == "items":
        items_path.write_text(json.dumps(make_items(), indent=1) + "\n")
        return
    from experiments.spikes.serving import server
    cand, items = sys.argv[2], json.loads(items_path.read_text())
    stl = "--space-then-letter" in sys.argv  # SPEC_addendum_1
    assert items == make_items(), "items.json does not match the generator"
    reqs = list(requests(items))
    server.start("vllm_primary", cand, {})
    try:
        with ThreadPoolExecutor(CONCURRENCY) as ex:
            out = list(ex.map(lambda r: ask(r["prompt"], stl), reqs))
    finally:
        server.stop()
    answers = {(r["citizen"], r["pair"], r["framing"], r["order"]): o[0] for r, o in zip(reqs, out)}
    res = {"candidate": cand, "condition": "base model, no adapter, persona in context", "seed": items["seed"],
           "reading": "space_then_letter (SPEC_addendum_1)" if stl else "first token (SPEC.md)",
           "first_request_top_tokens": [e[:5] for e in out[0][1]] if stl else out[0][1][0][:5],
           **({"sample_top_tokens": [{"citizen": r["citizen"], "pair": r["pair"], "framing": r["framing"], "order": r["order"],
                                      "tokens": [e[:5] for e in o[1]]} for r, o in list(zip(reqs, out))[::492]]} if stl else {}),
           **score(items, answers)}
    import datetime, subprocess
    cfg = server.load_config()
    c = next(x for x in cfg["candidates"] if x["name"] == cand)
    meta = {"candidate": cand, "repo": c["repo"], "revision": c["revision"], "adapter": None, "image": cfg["images"]["vllm_primary"],
            "quantization": cfg["server"].get("quantization"), "reading": res["reading"], "items_seed": items["seed"],
            "sampling": {"temperature": 0, "max_tokens": 2 if stl else 1, "top_logprobs": 20},
            "code_commit": subprocess.run(["git", "rev-parse", "HEAD"], capture_output=True, text=True).stdout.strip(),
            "finished": datetime.datetime.now().astimezone().isoformat(timespec="seconds")}
    log = HERE / "results" / "answers" / f"{cand}{'__space_then_letter' if stl else ''}.jsonl.gz"
    log.parent.mkdir(exist_ok=True)
    res["answer_log"] = {"file": f"answers/{log.name}", "records": len(reqs), "final_hash": write_answer_log(log, meta, reqs, out)}
    (HERE / "results" / f"{cand}{'__space_then_letter' if stl else ''}.json").write_text(json.dumps(res, indent=1) + "\n")
    print(json.dumps({k: v for k, v in res.items() if k not in ("fidelity_accuracy_per_citizen", "sample_top_tokens")}, indent=1))


if __name__ == "__main__":
    main()
