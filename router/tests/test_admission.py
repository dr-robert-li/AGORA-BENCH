import pytest

from router.admission import admit, tau_for
from router.graphs import Bill, Prediction

PLAIN = Bill("b", quarter=5, domains=("fiscal", "labor"))
NOVEL = Bill("b", quarter=5, domains=("fiscal", "labor"), high_novelty=True)
IRREV = Bill("b", quarter=5, domains=("fiscal", "labor"), irreversible=True)


def pred(y_hat, graph="G", domain="fiscal", citizen=1):
    return Prediction(graph, domain, citizen, y_hat, horizon=4, bill_id="b0", issued_quarter=1)


def test_tau_for():
    assert tau_for(PLAIN) == 0.15
    assert tau_for(NOVEL) == 0.10
    assert tau_for(IRREV) == 0.10
    assert tau_for(Bill("b", 5, ("fiscal",), high_novelty=True, irreversible=True)) == 0.10


@pytest.mark.parametrize("bill", [PLAIN, NOVEL])
def test_boundary_is_inclusive_with_no_epsilon(bill):
    tau = tau_for(bill)
    w1 = lambda g, d: 1.0
    assert admit(bill, [pred(tau)], w1, tau) == {1}  # exactly tau admits
    assert admit(bill, [pred(tau - 2e-9)], w1, tau) == frozenset()
    assert admit(bill, [pred(tau + 2e-9)], w1, tau) == {1}


def test_weight_times_y_hat_product_at_tau_admits():
    half = lambda g, d: 0.5
    assert 0.5 * 0.3 == 0.15
    assert admit(PLAIN, [pred(0.3)], half, 0.15) == {1}
    assert admit(PLAIN, [pred(0.3 - 2e-9)], half, 0.15) == frozenset()
    assert admit(NOVEL, [pred(0.2)], half, tau_for(NOVEL)) == {1}


def test_predictions_outside_the_bill_domains_never_admit():
    assert admit(PLAIN, [pred(1.0, domain="housing")], lambda g, d: 1.0, 0.15) == frozenset()


def test_union_over_graphs_and_domains_admits_if_any_clears():
    w = {("A", "fiscal"): 0.1, ("B", "fiscal"): 0.9, ("A", "labor"): 0.9}
    weight = lambda g, d: w.get((g, d), 0.0)
    preds = [
        pred(0.9, "A", "fiscal", 1),  # 0.09 no
        pred(0.9, "B", "fiscal", 1),  # 0.81 yes
        pred(0.9, "A", "fiscal", 2),  # 0.09 no
        pred(0.9, "A", "labor", 3),  # 0.81 yes (second in-domain domain)
        pred(0.9, "A", "housing", 4),  # off-domain
    ]
    assert admit(PLAIN, preds, weight, 0.15) == {1, 3}


def test_empty_predictions_admit_nobody():
    assert admit(PLAIN, [], lambda g, d: 1.0, 0.15) == frozenset()


def test_two_graphs_tying_admit_the_citizen_once():
    got = admit(PLAIN, [pred(0.5, "A"), pred(0.5, "B")], lambda g, d: 0.5, 0.15)
    assert got == frozenset({1}) and isinstance(got, frozenset)
