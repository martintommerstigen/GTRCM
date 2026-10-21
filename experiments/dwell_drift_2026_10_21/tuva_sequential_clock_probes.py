#!/usr/bin/env python3
"""Tuva Rolf / GTRCM: sequential clock probes and two-loop covariance.

Status: REP / DER / DEM / NEG; exact finite-model calculations.
No claim of physical clock measurement, gravity, or novel graph mathematics.
Python 3.10+ standard library only.
"""
from itertools import permutations
from math import exp, log, isclose, sqrt

EDGES = {"AB": (0, 1), "BC": (1, 2), "CA": (2, 0)}
BASE_Q = (0.0, log(2), log(6))


def measure(order, delta=(0.05,) * 3, edge_offset=None):
    """Read q_target-q_source+offset, THEN perturb target q."""
    if edge_offset is None:
        edge_offset = {edge: 0.0 for edge in EDGES}
    q = list(BASE_Q)
    readings = []
    for edge in order:
        source, target = EDGES[edge]
        readings.append(q[target] - q[source] + edge_offset[edge])
        q[target] += delta[target]
    return sum(readings), tuple(readings), tuple(q)


def order_label(order):
    # ABC denotes edge-order AB, BC, CA; not a clock itinerary.
    return "".join(edge[0] for edge in order)


def recover(records):
    """Recover constant loop bias and 3 target updates; test 2 restrictions."""
    h = records["ACB"] + records["BAC"] - records["ABC"]
    da = h - records["CBA"]
    db = h - records["ACB"]
    dc = h - records["BAC"]
    residual_1 = (
        records["BCA"] - records["CBA"] +
        records["ACB"] - records["ABC"]
    )
    residual_2 = (
        records["CAB"] - records["CBA"] +
        records["BAC"] - records["ABC"]
    )
    return h, (da, db, dc), (residual_1, residual_2)


def experiment(delta, edge_offset=None):
    readings = {
        order_label(order): measure(order, delta, edge_offset)[0]
        for order in permutations(EDGES)
    }
    return readings, recover(readings)


def loop_covariance():
    # Edges in order AB, BC, CD, DA, AC.
    cycles = ((1, 1, 0, 0, -1), (0, 0, 1, 1, 1))
    return tuple(
        tuple(sum(x * y for x, y in zip(a, b)) for b in cycles)
        for a in cycles
    )


def main():
    settings = (
        ("uniform-backaction", (.05, .05, .05), None),
        (
            "distinct-backaction-and-edge-bias",
            (.02, .04, .06),
            {"AB": .01, "BC": .02, "CA": -.01},
        ),
    )
    for label, deltas, offsets in settings:
        data, (h, recovered_deltas, checks) = experiment(deltas, offsets)
        expected_h = sum(offsets.values()) if offsets else 0.
        assert isclose(h, expected_h, abs_tol=2e-14)
        assert all(
            isclose(x, y, abs_tol=2e-14)
            for x, y in zip(recovered_deltas, deltas)
        )
        assert all(isclose(x, 0., abs_tol=2e-14) for x in checks)
        print(
            label, {k: round(v, 10) for k, v in data.items()},
            "recovered", h, recovered_deltas, "checks", checks,
        )
    data, _ = experiment((.05,) * 3)
    assert isclose(data["ABC"], -.10, abs_tol=1e-14)
    assert isclose(data["ACB"], -.05, abs_tol=1e-14)
    assert isclose(exp(data["ABC"]), .9048374180359595, rel_tol=1e-14)

    covariance_per_sigma_squared = loop_covariance()
    assert covariance_per_sigma_squared == ((3, -1), (-1, 3))
    correlation = -1 / sqrt(3 * 3)
    assert isclose(correlation, -1 / 3)
    print(
        "cycle covariance / sigma^2 =", covariance_per_sigma_squared,
        "shared-edge correlation =", correlation,
    )
    # For 6 independent protocols, h-hat weights:
    weights = (-1 / 3, 2 / 3, 2 / 3, -1 / 3, -1 / 3, 2 / 3)
    assert isclose(sum(weights), 1.)
    assert isclose(3 * sum(w * w for w in weights), 5.)
    print("six-protocol h estimator: standard deviation = sqrt(5)*sigma")
    print("PASS")


if __name__ == "__main__":
    main()
