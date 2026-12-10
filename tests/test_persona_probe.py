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
