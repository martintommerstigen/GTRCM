#!/usr/bin/env python3
"""Eik R18 — exact event-depth causal cone and a ballistic difference front.

Conditional R14 gate on an n-node path with one mediator bit per edge.

Two worlds are prepared identically except for node 0.  The SAME event word
is applied to both.  Because each edge event touches only its endpoints and
its own mediator, a difference cannot reach a node before a causally
connected chain of edge events reaches that node.

For the ordered path word
    e0,e1,...,e_(n-2),
exhaustive checks for n=2..7 show:
    after k events, no node j>k can differ.

The bound is sharp.  With all node bits initially 0, all mediators initially
1, and the alternative world having node0=1, the difference moves exactly
one node per event:
    node0 -> node1 -> ... -> node(n-1)
while already-crossed mediator bits retain a trail.

No physical seconds, metric distance or universal c are assumed.

Status: conditional DER / exhaustive DEM / OPEN.
"""

from __future__ import annotations

from itertools import product
import json


def gate(a: int, b: int, m: int) -> tuple[int, int, int]:
    d = a ^ b
    return a ^ (m & d), b ^ (m & d), m ^ d


def act(
    state: tuple[int, ...],
    edge_index: int,
    n_nodes: int,
) -> tuple[int, ...]:
    s = list(state)
    u, v = edge_index, edge_index + 1
    mi = n_nodes + edge_index
    s[u], s[v], s[mi] = gate(s[u], s[v], s[mi])
    return tuple(s)


def difference_support(
    a: tuple[int, ...],
    b: tuple[int, ...],
) -> list[int]:
    return [i for i, (x, y) in enumerate(zip(a, b)) if x != y]


def node_difference_support(
    a: tuple[int, ...],
    b: tuple[int, ...],
    n_nodes: int,
) -> list[int]:
    return [
        i for i in range(n_nodes)
        if a[i] != b[i]
    ]


def exhaustive_cone_check(n_nodes: int) -> dict:
    n_edges = n_nodes - 1
    total_bits = n_nodes + n_edges
    word = tuple(range(n_edges))

    # Worlds differ only at node 0.
    # Everything else is exhaustively enumerated.
    rest_count = total_bits - 1

    possible_nodes_by_depth = [set() for _ in range(n_edges + 1)]
    checked_pairs = 0

    for rest in product((0, 1), repeat=rest_count):
        base = (0,) + rest
        alt = (1,) + rest
        checked_pairs += 1

        possible_nodes_by_depth[0].update(
            node_difference_support(base, alt, n_nodes)
        )

        a, b = base, alt
        for depth, edge_index in enumerate(word, start=1):
            a = act(a, edge_index, n_nodes)
            b = act(b, edge_index, n_nodes)

            node_support = node_difference_support(a, b, n_nodes)
            possible_nodes_by_depth[depth].update(node_support)

            # No node beyond graph/event depth can differ.
            assert all(j <= depth for j in node_support)

    # Sharp ballistic preparation.
    base = (0,) * n_nodes + (1,) * n_edges
    alt = (1,) + (0,) * (n_nodes - 1) + (1,) * n_edges

    ballistic = [{
        "depth": 0,
        "base": list(base),
        "alternative": list(alt),
        "node_difference_support": [0],
        "full_difference_support": difference_support(base, alt),
    }]

    a, b = base, alt
    for depth, edge_index in enumerate(word, start=1):
        a = act(a, edge_index, n_nodes)
        b = act(b, edge_index, n_nodes)

        nodes = node_difference_support(a, b, n_nodes)
        assert nodes == [depth]

        # In the base world all mediators remain 1.
        # In the alternative, crossed mediators become 0.
        for e in range(n_edges):
            expected_alt_m = 0 if e < depth else 1
            assert a[n_nodes + e] == 1
            assert b[n_nodes + e] == expected_alt_m

        ballistic.append({
            "depth": depth,
            "base": list(a),
            "alternative": list(b),
            "node_difference_support": nodes,
            "full_difference_support": difference_support(a, b),
        })

    # Global node parity remains different by exactly one bit.
    assert sum(base[:n_nodes]) % 2 == 0
    assert sum(alt[:n_nodes]) % 2 == 1
    assert sum(a[:n_nodes]) % 2 == 0
    assert sum(b[:n_nodes]) % 2 == 1

    return {
        "n_nodes": n_nodes,
        "n_edges": n_edges,
        "checked_initial_pairs": checked_pairs,
        "event_word": list(word),
        "possible_differing_nodes_by_depth": [
            sorted(x) for x in possible_nodes_by_depth
        ],
        "ballistic_witness": ballistic,
        "cone_bound_sharp": True,
    }


def verify() -> dict:
    audits = [exhaustive_cone_check(n) for n in range(2, 8)]

    result = {
        "status": "PASS",
        "path_audits": audits,
        "general_locality_statement": (
            "For a fixed shared event history, a local difference can affect "
            "only variables inside the union of event supports causally linked "
            "to its current support. On a path traversed edge-by-edge from the "
            "source, node j cannot become different before at least j linked "
            "edge events."
        ),
        "sharp_front": (
            "There exists an exact preparation in which the node difference "
            "moves one graph edge per causally linked event while crossed "
            "mediators retain a physical trail."
        ),
        "not_generated": [
            "metric length per edge",
            "physical duration per event",
            "a universal numerical speed c",
            "Lorentz invariance",
            "event-selection probabilities",
        ],
    }

    print(json.dumps(result, indent=2, sort_keys=True))
    return result


if __name__ == "__main__":
    verify()
