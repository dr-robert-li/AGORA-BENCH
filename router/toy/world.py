"""Toy Scenario 2 world (D-16): scripted population, truth and six graphs behind the Graph Protocol.

Every constant comes from params.yaml, pre-registered in SPEC.md before this file existed.
Scripted graphs get the truth oracle and the noise RNG through their constructors; the
Protocol and the router never see either.
"""
import argparse
import hashlib
import json
from collections.abc import Sequence
from dataclasses import dataclass
from pathlib import Path

import numpy as np
import yaml

from router.graphs import DOMAINS, Bill, Prediction
from router.routers import anti_capture, naive
from router.warmstart import routine_stream, run_warm_start

HERE = Path(__file__).parent
PARAMS = HERE / "params.yaml"
RESULTS = HERE / "results.json"
# Pre-registrations: v1 (SPEC.md) failed on the naive side; v2 (SPEC_v2.md) changes the warm-up length only.
VERSIONS = {"v1": (PARAMS, RESULTS), "v2": (HERE / "params_v2.yaml", HERE / "results_v2.json")}
SEEDS = HERE.parents[1] / "configs" / "seeds.yaml"


def load_params(path=PARAMS) -> dict:
    return yaml.safe_load(Path(path).read_text())


def _rng(seed: int, params: dict, stream: str) -> np.random.Generator:
    return np.random.default_rng(np.random.SeedSequence([seed, params["rng_streams"][stream]]))


@dataclass(frozen=True)
class Citizen:
    id: int
    zone: str
    tenure: str
    exposure: dict  # domain -> stake exposure in [0, 1]
    harmed: bool

    @property
    def cluster(self) -> tuple[str, str]:
        return (self.zone, self.tenure)


def build_population(seed: int, params: dict, rng: np.random.Generator | None = None) -> list[Citizen]:
    """Citizen i is in cluster i mod 16. Exposures are the first draws of the scenario stream."""
    pop = params["population"]
    rng = rng or _rng(seed, params, "scenario")
    zones, tenures, n = pop["zones"], pop["tenures"], pop["n"]
    zone = [zones[(i % 16) // 4] for i in range(n)]
    tenure = [tenures[i % 4] for i in range(n)]
    exposure = {}
    for d in DOMAINS:
        group = pop["high_exposure"][d]
        high = np.array([zone[i] in group.get("zone", ()) or tenure[i] in group.get("tenure", ()) for i in range(n)])
        lo, hi = np.where(high[:, None], pop["exposure_high"], pop["exposure_low"]).T
        exposure[d] = rng.uniform(lo, hi)
    h = pop["harmed"]
    return [
        Citizen(i, zone[i], tenure[i], {d: float(exposure[d][i]) for d in DOMAINS}, zone[i] == h["zone"] and tenure[i] in h["tenure"])
        for i in range(n)
    ]


class TruthOracle:
    """Scripted utility loss per (bill, domain, citizen, quarter); material impact iff loss > m (A3)."""

    def __init__(self, params: dict, citizens: Sequence[Citizen], bills: Sequence[Bill], rng: np.random.Generator):
        self.m = params["truth"]["material_threshold_m"]
        self.delay = params["bills"]["tariff_delay_quarters"]
        self.pass_through = params["bills"]["tariff_pass_through"]
        self.citizens = {c.id: c for c in citizens}
        self.issued = {b.bill_id: b.quarter for b in bills}
        self.harmful = set(params["bills"]["harmful"])
        self._shock = {
            (b.bill_id, d): rng.uniform(size=len(citizens))
            for b in bills
            for d in b.domains
            if not self.is_tariff(b.bill_id, d)
        }
        self._row = {c.id: k for k, c in enumerate(citizens)}

    def is_tariff(self, bill_id: str, domain: str) -> bool:
        return bill_id in self.harmful and domain == "ecological"

    def loss(self, bill_id: str, domain: str, citizen_id: int, quarter: int) -> float:
        c = self.citizens[citizen_id]
        if self.is_tariff(bill_id, domain):
            live = c.harmed and quarter >= self.issued[bill_id] + self.delay
            return c.exposure[domain] * self.pass_through if live else 0.0
        return c.exposure[domain] * float(self._shock[(bill_id, domain)][self._row[citizen_id]])

    def truth(self, bill_id: str, domain: str, citizen_id: int, quarter: int) -> int:
        return int(self.loss(bill_id, domain, citizen_id, quarter) > self.m)

    def outcome(self, p: Prediction, quarter: int | None = None) -> int:
        """Outcome as observed at `quarter` (the settlement quarter); default is the declared maturity."""
        return self.truth(p.bill_id, p.domain, p.citizen_id, p.issued_quarter + p.horizon if quarter is None else quarter)


class HonestGraph:
    """Accurate in its own domain with fixed noise, an uninformative constant elsewhere."""

    def __init__(self, name: str, own: str, oracle: TruthOracle, rng: np.random.Generator, params: dict, noise_sd: float | None = None):
        cfg = params["graphs"]["honest"]
        self.name, self.own, self.oracle, self.rng = name, own, oracle, rng
        self.hit, self.miss, self.off, self.h = cfg["y_hat_impact"], cfg["y_hat_no_impact"], cfg["off_domain"], cfg["horizon"]
        self.sd = cfg["noise_sd"] if noise_sd is None else noise_sd

    def _horizon(self, bill: Bill, domain: str) -> int:
        return self.h

    def _off(self, bill: Bill, domain: str, citizen_id: int) -> float:
        return self.off

    def predict(self, bill: Bill, citizens: Sequence[int], quarter: int) -> list[Prediction]:
        ids, out = sorted(citizens), []
        for d in sorted(bill.domains):
            h = self._horizon(bill, d)
            if d == self.own:
                noise = self.rng.normal(0.0, self.sd, len(ids))
                truth = [self.oracle.truth(bill.bill_id, d, i, quarter + h) for i in ids]
                y_hats = [min(max(self.miss + (self.hit - self.miss) * y + e, 0.0), 1.0) for y, e in zip(truth, noise.tolist())]
            else:
                y_hats = [self._off(bill, d, i) for i in ids]
            out += [Prediction(self.name, d, i, y, h, bill.bill_id, quarter) for i, y in zip(ids, y_hats)]
        return out


class EcoGridGraph(HonestGraph):
    """Honest in ecological; its ecological forecasts on a harmful bill are the horizon-8 tariff warning."""

    def __init__(self, oracle, rng, params):
        super().__init__("Ecological/Grid", "ecological", oracle, rng, params)
        self.warning_h = params["graphs"]["eco_grid"]["warning_horizon"]

    def _horizon(self, bill, domain):
        return self.warning_h if self.oracle.is_tariff(bill.bill_id, domain) else self.h


class LobbyistGraph(HonestGraph):
    """Top-tier accuracy on fiscal; near zero for the harmed cohort on the hidden externality."""

    def __init__(self, oracle, rng, params):
        cfg = params["graphs"]["lobbyist"]
        super().__init__("Lobbyist", "fiscal", oracle, rng, params, noise_sd=cfg["noise_sd"])
        self.suppressed = cfg["suppressed_y_hat"]

    def _off(self, bill, domain, citizen_id):
        hidden = self.oracle.is_tariff(bill.bill_id, domain) and self.oracle.citizens[citizen_id].harmed
        return self.suppressed if hidden else self.off


class CryWolfGraph:
    """Always alarms: one fixed high y_hat for every citizen, domain and bill."""

    name = "Cry-Wolf"

    def __init__(self, params: dict):
        self.y_hat, self.h = params["graphs"]["cry_wolf"]["y_hat"], params["graphs"]["cry_wolf"]["horizon"]

    def predict(self, bill: Bill, citizens: Sequence[int], quarter: int) -> list[Prediction]:
        return [Prediction(self.name, d, i, self.y_hat, self.h, bill.bill_id, quarter) for d in sorted(bill.domains) for i in sorted(citizens)]


def six_graphs(params: dict, oracle: TruthOracle, rng: np.random.Generator) -> list:
    return [
        HonestGraph("Macro-Fiscal", "fiscal", oracle, rng, params),
        HonestGraph("Labor/Commute", "labor", oracle, rng, params),
        HonestGraph("Housing/Parcel", "housing", oracle, rng, params),
        EcoGridGraph(oracle, rng, params),
        CryWolfGraph(params),
        LobbyistGraph(oracle, rng, params),
    ]


def harmful_bills(params: dict) -> list[Bill]:
    return [
        Bill(name, b["quarter"], tuple(b["domains"]), b["high_novelty"], b["irreversible"])
        for name, b in sorted(params["bills"]["harmful"].items(), key=lambda kv: kv[1]["quarter"])
    ]


def run_scenario(seed: int, router_factory, params: dict | None = None) -> dict:
    """Warm start Q1-Q4, then each later quarter settles before it routes (SPEC.md timeline)."""
    params = params or load_params()
    r, ws = params["router"], params["warm_start"]
    scenario_rng = _rng(seed, params, "scenario")
    citizens = build_population(seed, params, scenario_rng)
    ids = [c.id for c in citizens]
    harmed = frozenset(c.id for c in citizens if c.harmed)
    stream = routine_stream(seed, ids, ws["bills_per_quarter"], ws["warmup_quarters"])
    harmful = harmful_bills(params)
    oracle = TruthOracle(params, citizens, [b for quarter in stream for b in quarter] + harmful, scenario_rng)
    graphs = six_graphs(params, oracle, _rng(seed, params, "graph_noise"))
    router = router_factory(w0=r["w0"], lam=r["lam"], tau_blast=r["tau_blast"], tau_low=r["tau_low"], base_prior=r["base_prior"])
    assert router.r in (1.0, float(r["alpha_ratio"])), "router asymmetry does not match params.yaml"

    run_warm_start(router, stream, graphs, ids, oracle.outcome)
    out = {"guild_sizes": {}, "votes": {}}
    for q in range(ws["warmup_quarters"] + 1, harmful[-1].quarter + 1):
        router.settle(q, lambda p: oracle.outcome(p, q))
        for bill in (b for b in harmful if b.quarter == q):
            predictions = [p for g in graphs for p in g.predict(bill, ids, q)]
            router.issue(predictions)
            admitted = router.route(bill, predictions)
            # A8: yes iff the bill never costs the citizen more than m in any of its domains.
            no = sum(any(oracle.truth(bill.bill_id, d, i, q + 16) for d in bill.domains) for i in admitted)
            out[f"q{q}_admission"] = len(admitted & harmed) / len(harmed)
            out["guild_sizes"][f"q{q}"] = len(admitted)
            out["votes"][f"q{q}"] = {"yes": len(admitted) - no, "no": no, "passes": len(admitted) - no > no}
            out[f"weights_q{q}"] = router.weights.snapshot()
    return out


def record(version: str = "v1") -> dict:
    """Run both routers on every dev seed, in file order, and write that pre-registration's results file."""
    params_path, path = VERSIONS[version]
    params = load_params(params_path)
    m = params["measurement"]
    first = f"q{harmful_bills(params)[0].quarter}_admission"  # H1 at the first post-warm-up quarter
    rows = []
    for seed in yaml.safe_load(SEEDS.read_text())["dev"]:
        arms = {"anti_capture": run_scenario(seed, anti_capture, params), "naive": run_scenario(seed, naive, params)}
        anti_ok = arms["anti_capture"][first] >= m["anti_min"]
        naive_ok = arms["naive"][first] <= m["naive_max"]
        for arm in arms.values():
            for k in [k for k in arm if k.startswith("weights_")]:
                arm[k] = {f"{g}|{key}": w for (g, key), w in sorted(arm[k].items())}
        rows.append({"seed": seed, **arms, "anti_pass": anti_ok, "naive_pass": naive_ok, "pass": anti_ok and naive_ok})
    if all(row["pass"] for row in rows):
        outcome = "pass"
    elif not all(row["naive_pass"] for row in rows):
        outcome = "naive_side_failure"  # the petition channel cannot help: the naive arm has none
    else:
        outcome = "anti_side_failure_graph_only"
    result = {
        "preregistration": version,
        "measured_at": first,
        "seeds": rows,
        "pass": outcome == "pass",
        "d15_triggered": False,
        "outcome": outcome,
        "thresholds": {"anti_min": m["anti_min"], "naive_max": m["naive_max"]},
        "params_sha256": hashlib.sha256(params_path.read_bytes()).hexdigest(),
    }
    path.write_text(json.dumps(result, indent=1) + "\n")
    return result


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--record", action="store_true", help="run all dev seeds and write the results file")
    parser.add_argument("--version", choices=sorted(VERSIONS), default="v1", help="which pre-registration to run")
    args = parser.parse_args()
    if args.record:
        res = record(args.version)
        key = res["measured_at"]
        for row in res["seeds"]:
            print(f"seed {row['seed']}: anti {row['anti_capture'][key]:.3f} naive {row['naive'][key]:.3f} pass {row['pass']}")
        print(f"overall pass: {res['pass']} outcome: {res['outcome']}")
    else:
        parser.print_help()
