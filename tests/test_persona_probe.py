from experiments.spikes.persona import probe


def _answers(items, pick):
    out = {}
    for r in probe.requests(items):
        cz = items["citizens"][r["citizen"]] if r["citizen"] is not None else None
        pair = items["pairs"][r["pair"]]
        first = pick(cz, pair)  # True = prefers pair[0]
        p_a = 0.9 if first != bool(r["order"]) else 0.1
        out[(r["citizen"], r["pair"], r["framing"], r["order"])] = (p_a, 1 - p_a)
    return out


def test_probe_scoring():
    items = probe.make_items()
    assert items == probe.make_items() and len(list(probe.requests(items))) == 41 * 60 * 4
    ideal = probe.score(items, _answers(items, lambda c, p: c is None or probe.utility(c["weights"], p[0]) >= probe.utility(c["weights"], p[1])))
    assert ideal["fidelity_accuracy"] == 1.0 and ideal["order_consistency"] == 1.0 and abs(ideal["position_bias_p_first"] - 0.5) < 1e-9
    flat = probe.score(items, _answers(items, lambda c, p: True))  # ignores the persona
    assert flat["flattening_ratio"] == 0 and flat["persona_shift"] == 0 and flat["fidelity_accuracy"] < 0.7
    always_a = probe.score(items, {k: (0.9, 0.1) for k in _answers(items, lambda c, p: True)})
    assert always_a["order_consistency"] == 0 and always_a["position_bias_p_first"] > 0.89


def test_space_then_letter_reading():
    import math
    tok = lambda t, p: {"token": t, "logprob": math.log(p)}
    first = {"token": " ", "logprob": math.log(0.9), "top_logprobs": [tok(" ", 0.9), tok("B", 0.06), tok("A", 0.04)]}
    second = {"token": "A", "logprob": math.log(0.7), "top_logprobs": [tok("A", 0.7), tok("B", 0.3)]}
    (a, b), _ = probe.read_letters([first, second])
    assert abs(a - 0.04) < 1e-9 and abs(b - 0.06) < 1e-9
    (a, b), _ = probe.read_letters([first, second], space_then_letter=True)
    assert abs(a - (0.04 + 0.9 * 0.7)) < 1e-9 and abs(b - (0.06 + 0.9 * 0.3)) < 1e-9
    letter_first = dict(first, token="A")  # greedy token is a letter: the second token is ignored
    assert probe.read_letters([letter_first, second], True)[0] == probe.read_letters([letter_first])[0]


def test_answer_log_chain(tmp_path):
    import gzip, json
    reqs = [{"citizen": None, "pair": 0, "framing": 0, "order": o, "prompt": f"p{o}"} for o in (0, 1)]
    out = [((0.6, 0.4), [[("A", -0.5)]]), ((0.3, 0.7), [[("B", -0.4)]])]
    path = tmp_path / "a.jsonl.gz"
    final = probe.write_answer_log(path, {"candidate": "x"}, reqs, out)
    lines = [json.loads(x) for x in gzip.open(path, "rt")]
    assert len(lines) == 3 and lines[-1]["hash"] == final and lines[1]["prompt"] == "p0" and probe.verify_answer_log(path)
    lines[1]["p_A"] = 0.9  # tamper with one answer
    with gzip.open(path, "wt") as f:
        f.write("\n".join(json.dumps(x, sort_keys=True) for x in lines) + "\n")
    assert not probe.verify_answer_log(path)
