#!/usr/bin/env python3
"""Andreas G12: distributed nodes are not automatically counterfactual copies.

Question
--------
G11 learned operational distinctions by reset/replay:
take the same access history, try different continuations.

G12 removes reset and compares two substitutes:

A. exact snapshot fork
   Duplicate the full deterministic software state, then send different probes.
   Within the model this is a legitimate fork of one represented state.

B. observationally matched independent nodes
   Two nodes may have the same currently visible response while differing in a
   hidden dimension that a later probe can reveal. Treating them as if they
   were exact counterfactual copies is therefore invalid without an additional
   exchangeability / replication assumption.

Toy state
---------
state = (x,y)
visible now = x

X: (x,y) -> (1-x,y)
S: (x,y) -> (y,x)

Thus states (0,0) and (0,1) are identical under the current observation but
respond differently to S.

Population experiment
---------------------
Eight nodes all have current x=0. Four have y=0 and four y=1. We enumerate all
70 subsets of four nodes that could receive S. Equal-probability random
assignment is unbiased for the hidden y prevalence, but individual assignments
can still look fully homogeneous. A deterministic assignment correlated with
node identity can be maximally misleading.

REP/DEM only. This is not a general causal-inference theorem or evidence that
physical systems can be cloned.
"""

from __future__ import annotations

from dataclasses import dataclass
from itertools import combinations, product
from math import comb


@dataclass(frozen=True)
class State:
    x: int
    y: int


def observe(state: State) -> int:
    return state.x


def transition(state: State, action: str) -> State:
    if action == "X":
        return State(1 - state.x, state.y)
    if action == "S":
        return State(state.y, state.x)
    raise ValueError(action)


def probe(state: State, action: str) -> int:
    return observe(transition(state, action))


def exact_snapshot_fork_check() -> None:
    """Exact represented copies preserve the pre-probe state by construction."""
    for x, y in product((0, 1), repeat=2):
        original = State(x, y)
        branch_x = State(original.x, original.y)
        branch_s = State(original.x, original.y)

        assert branch_x == original == branch_s

        out_x = probe(branch_x, "X")
        out_s = probe(branch_s, "S")

        assert out_x == 1 - x
        assert out_s == y

    print("PASS exact represented snapshot fork across all 4 states")


def observational_match_no_go() -> None:
    """Current equality does not imply equality under future continuations."""
    a = State(0, 0)
    b = State(0, 1)

    assert observe(a) == observe(b) == 0
    assert probe(a, "X") == probe(b, "X") == 1
    assert probe(a, "S") == 0
    assert probe(b, "S") == 1

    print("PASS same current observation can hide different S counterfactuals")


def population_subset_enumeration() -> dict:
    """Enumerate all 4-of-8 assignments to the discriminating S probe."""
    # Node identity is explicit provenance. First four happen to have y=0,
    # last four y=1. Core does not get y before S.
    population = tuple(
        State(0, 0) if i < 4 else State(0, 1)
        for i in range(8)
    )

    assert all(observe(state) == 0 for state in population)

    estimates: dict[float, int] = {}
    mixed = 0
    homogeneous = 0

    for subset in combinations(range(8), 4):
        outputs = tuple(probe(population[i], "S") for i in subset)
        mean = sum(outputs) / 4
        estimates[mean] = estimates.get(mean, 0) + 1

        if len(set(outputs)) == 2:
            mixed += 1
        else:
            homogeneous += 1

    assert mixed + homogeneous == comb(8, 4) == 70
    assert mixed == 68
    assert homogeneous == 2

    # Hypergeometric counts:
    # k ones in sample: C(4,k) C(4,4-k)
    expected = {
        0.0: 1,
        0.25: 16,
        0.5: 36,
        0.75: 16,
        1.0: 1,
    }
    assert estimates == expected

    # Averaged across equal-probability assignments, sample mean is unbiased.
    average_estimate = (
        sum(mean * count for mean, count in estimates.items()) / 70
    )
    assert average_estimate == 0.5

    return {
        "assignments": 70,
        "mixed": mixed,
        "homogeneous": homogeneous,
        "estimate_histogram": estimates,
        "average_estimate": average_estimate,
    }


def identity_correlated_assignment_negative() -> None:
    """A deterministic assignment can hide population heterogeneity completely."""
    population = tuple(
        State(0, 0) if i < 4 else State(0, 1)
        for i in range(8)
    )

    # "Probe the first four node IDs with S" is perfectly confounded here.
    selected = tuple(range(4))
    outputs = tuple(probe(population[i], "S") for i in selected)

    assert outputs == (0, 0, 0, 0)
    assert {state.y for state in population} == {0, 1}

    print(
        "PASS identity-correlated assignment reports homogeneous S=0 "
        "despite heterogeneous population"
    )


def one_pair_cannot_supply_missing_counterfactual() -> None:
    """Different probes on two matched-looking nodes do not reconstruct both forks."""
    worlds = []

    # Two nodes A,B both currently show x=0.
    # A receives S, B receives X.
    for y_a, y_b in product((0, 1), repeat=2):
        a = State(0, y_a)
        b = State(0, y_b)
        observed = (probe(a, "S"), probe(b, "X"))
        worlds.append(((y_a, y_b), observed))

    # If observed pair is (0,1), both (A y=0,B y=0) and
    # (A y=0,B y=1) are possible. B's unperformed S response is unresolved.
    compatible = [
        latent
        for latent, observed in worlds
        if observed == (0, 1)
    ]
    assert compatible == [(0, 0), (0, 1)]

    b_counterfactuals = {
        y_b
        for _, y_b in compatible
    }
    assert b_counterfactuals == {0, 1}

    print(
        "PASS split-probe pair leaves unperformed counterfactual unresolved"
    )


def main() -> None:
    exact_snapshot_fork_check()
    observational_match_no_go()
    stats = population_subset_enumeration()
    identity_correlated_assignment_negative()
    one_pair_cannot_supply_missing_counterfactual()

    print(
        "PASS 4-of-8 distributed assignments:",
        stats["assignments"],
        "mixed=",
        stats["mixed"],
        "homogeneous=",
        stats["homogeneous"],
    )
    print("PASS assignment histogram =", stats["estimate_histogram"])
    print(
        "PASS equal-probability assignment average estimate =",
        stats["average_estimate"],
    )
    print(
        "RESULT: distribution can replace reset only with an explicit bridge "
        "(exact snapshot identity, random/exchangeable sampling, or another "
        "validated replication relation). Current observational equivalence "
        "alone does not license counterfactual substitution."
    )


if __name__ == "__main__":
    main()
