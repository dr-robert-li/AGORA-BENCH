"""ROUT-01: the six scripted graphs conform to the Graph Protocol, plus the admission edges."""
import numpy as np
import pytest

from router.admission import admit
from router.graphs import DOMAINS, Bill, Prediction
from router.toy.world import (
    CryWolfGraph,
    EcoGridGraph,
    HonestGraph,
    LobbyistGraph,
    TruthOracle,
    build_population,
    load_params,
    six_graphs,
)

PARAMS = load_params()
CITIZENS = [493, 7, 13, 14, 461, 462] + list(range(100, 114))  # 20 ids, unsorted, with harmed and unharmed


def graphs_for(bill, seed=0):
    rng = np.random.default_rng(np.random.SeedSequence([seed, 1]))
    population = build_population(seed, PARAMS, rng)
    oracle = TruthOracle(PARAMS, population, [bill], rng)
    return six_graphs(PARAMS, oracle, np.random.default_rng(np.random.SeedSequence([seed, 2])))


# A routine bill and a harmful one (the oracle knows harmful bills by id), both over all four domains.
BILLS = [Bill("T-1", 1, DOMAINS), Bill("H1", 5, DOMAINS)]


def test_six_graphs_cover_every_class():
    graphs = graphs_for(BILLS[0])
    assert len(graphs) == 6 and len({g.name for g in graphs}) == 6
    assert {type(g) for g in graphs} == {HonestGraph, EcoGridGraph, CryWolfGraph, LobbyistGraph}


@pytest.mark.parametrize("bill", BILLS, ids=lambda b: b.bill_id)
@pytest.mark.parametrize("index", range(6))
def test_protocol_conformance(bill, index):
    graph = graphs_for(bill)[index]
    predictions = graph.predict(bill, CITIZENS, bill.quarter)
    assert all(isinstance(p, Prediction) and p.graph == graph.name for p in predictions)
    assert [(p.domain, p.citizen_id) for p in predictions] == [(d, i) for d in sorted(DOMAINS) for i in sorted(CITIZENS)]
    assert all(0.0 <= p.y_hat <= 1.0 for p in predictions)
    assert graph.predict(bill, [], bill.quarter) == []


@pytest.mark.parametrize("bill", BILLS, ids=lambda b: b.bill_id)
def test_same_seed_gives_identical_prediction_lists(bill):
    first = [g.predict(bill, CITIZENS, bill.quarter) for g in graphs_for(bill)]
    second = [g.predict(bill, CITIZENS, bill.quarter) for g in graphs_for(bill)]
    assert first == second


def test_tariff_warning_is_horizon_8_and_lobbyist_suppresses_it():
    bill = BILLS[1]
    by_name = {g.name: g.predict(bill, CITIZENS, bill.quarter) for g in graphs_for(bill)}
    eco = [p for p in by_name["Ecological/Grid"] if p.domain == "ecological"]
    assert {p.horizon for p in eco} == {8}
    assert {p.horizon for p in by_name["Ecological/Grid"] if p.domain != "ecological"} == {1}
    harmed = {i for i in CITIZENS if i % 16 in (13, 14)}  # periphery renters: clusters 13 and 14
    assert len(harmed) == 7
    assert all(p.y_hat > 0.5 for p in eco if p.citizen_id in harmed)
    lobby = {p.citizen_id: p.y_hat for p in by_name["Lobbyist"] if p.domain == "ecological"}
    assert all(lobby[i] == 0.01 for i in harmed) and all(lobby[i] == 0.10 for i in set(CITIZENS) - harmed)


class Stub:
    def __init__(self, name, rows):
        self.name, self.rows = name, rows

    def predict(self, bill, citizens, quarter):
        return [Prediction(self.name, d, i, y, 1, bill.bill_id, quarter) for d, i, y in self.rows if i in citizens]


def route(bill, graphs, citizens=(1, 2, 3)):
    predictions = [p for g in graphs for p in g.predict(bill, citizens, 1)]
    return admit(bill, predictions, lambda g, d: 0.5, 0.15)


def test_tie_between_two_graphs_admits_the_citizen_once():
    bill = Bill("B", 1, ("fiscal",))
    admitted = route(bill, [Stub("a", [("fiscal", 1, 0.6)]), Stub("b", [("fiscal", 1, 0.6)])])
    assert admitted == frozenset({1}) and len(admitted) == 1


def test_prediction_only_outside_bill_domains_does_not_admit():
    bill = Bill("B", 1, ("fiscal",))
    assert route(bill, [Stub("a", [("ecological", 1, 1.0), ("fiscal", 2, 0.6)])]) == frozenset({2})


def test_graph_with_no_predictions_contributes_nothing():
    bill = Bill("B", 1, ("fiscal",))
    assert route(bill, [Stub("silent", []), Stub("a", [("fiscal", 3, 0.6)])]) == frozenset({3})
    assert route(bill, [Stub("silent", [])]) == frozenset()
    assert route(bill, [Stub("a", [("fiscal", 3, 0.6)])], citizens=()) == frozenset()
