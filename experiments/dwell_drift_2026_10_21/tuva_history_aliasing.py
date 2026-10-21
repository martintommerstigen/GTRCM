#!/usr/bin/env python3
"""GTRCM/Tuva Rolf: history-sensitive probes can mimic a static loop defect.

All six cycle sums coincide in two mechanisms, but edge-level probe
histories distinguish them. Python >=3.10, standard library only.
Status: REP / DER / DEM / NEG; not established physical gravity.
"""
from itertools import permutations
from math import log, isclose

EDGES = {"AB": (0, 1), "BC": (1, 2), "CA": (2, 0)}
INITIAL_Q = (0., log(2.), log(6.))


def run(order, delta=0.05, kappa=0.02, model="history"):
    q = list(INITIAL_Q)
    readings = {}
    for step, edge in enumerate(order):
        source, target = EDGES[edge]
        if model == "history":
            theta = 0.
            dose = delta + step * kappa
        elif model == "static":
            theta = kappa if edge == "AB" else 0.
            dose = delta + kappa
        else:
            raise ValueError(model)
        readings[edge] = q[target] - q[source] + theta
        q[target] += dose
    return sum(readings.values()), readings


def estimator(H):
    return H["ACB"] + H["BAC"] - H["ABC"]


def main():
    schedules = {
        "".join(edge[0] for edge in order): order
        for order in permutations(EDGES)
    }
    H_history = {
        label: run(order, model="history")[0]
        for label, order in schedules.items()
    }
    H_static = {
        label: run(order, model="static")[0]
        for label, order in schedules.items()
    }
    assert all(
        isclose(H_history[label], H_static[label], abs_tol=1e-13)
        for label in schedules
    )
    assert isclose(estimator(H_history), 0.02, abs_tol=1e-13)
    assert isclose(estimator(H_static), 0.02, abs_tol=1e-13)
    # CA is last in ABC and BAC; C was perturbed at steps 2 and 1
    # respectively in the history-sensitive model.
    delta_history = (
        run(schedules["ABC"], model="history")[1]["CA"]
        - run(schedules["BAC"], model="history")[1]["CA"]
    )
    delta_static = (
        run(schedules["ABC"], model="static")[1]["CA"]
        - run(schedules["BAC"], model="static")[1]["CA"]
    )
    assert isclose(delta_history, -0.02, abs_tol=1e-13)
    assert isclose(delta_static, 0., abs_tol=1e-13)

    # Both overidentifying identities also pass in both models:
    for values in (H_history, H_static):
        assert isclose(
            values["BCA"] - values["CBA"]
            + values["ACB"] - values["ABC"], 0., abs_tol=1e-13
        )
        assert isclose(
            values["CAB"] - values["CBA"]
            + values["BAC"] - values["ABC"], 0., abs_tol=1e-13
        )
    print("all six cycle sums:", {k: round(v, 10) for k,v in H_history.items()})
    print("inferred static loop offset in BOTH models:", estimator(H_history))
    print("CA edge contrast: history =", delta_history, "; static =", delta_static)
    print("PASS: cycle-sum aliasing and edge-trace discrimination")


if __name__ == "__main__":
    main()
