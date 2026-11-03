#!/usr/bin/env python3
"""Eik R16 — network dynamics of the conditional R14 oriented difference gate.

Local gate on edge (u,v) with edge mediator m_e:

    d = x_u XOR x_v
    x_u' = x_u XOR (m_e AND d)
    x_v' = x_v XOR (m_e AND d)
    m_e' = m_e XOR d

Each local gate is reversible.  A graph-level history is a composition of
physically selected edge events; NO global scheduler is derived here.

Exact findings:
- global XOR parity of all node bits is conserved on any graph, because a
  gate flips zero or two node bits;
- on tested connected triangle/path/ring systems, this node parity is the
  only nontrivial linear GF(2) invariant of the full reachability orbits;
- all-uniform node configurations are frozen for every edge-mediator
  configuration;
- events on disjoint edges commute identically;
- events sharing a node need not commute;
- the adjacent-edge braid/Yang-Baxter relation is not an identity.

This gives local order-sensitive reversible dynamics and an emergent Z2
charge, but it does not select which edge event happens next.

Status: conditional REP / DER / exhaustive DEM / OPEN.
"""

from __future__ import annotations

from collections import Counter, deque
from itertools import product
import json


def local_gate(a: int, b: int, m: int) -> tuple[int, int, int]:
    d = a ^ b
    return a ^ (m & d), b ^ (m & d), m ^ d


def act_edge(
    state: tuple[int, ...],
    n_nodes: int,
    edges: tuple[tuple[int, int], ...],
    edge_index: int,
) -> tuple[int, ...]:
    s = list(state)
    u, v = edges[edge_index]
    mi = n_nodes + edge_index
    s[u], s[v], s[mi] = local_gate(s[u], s[v], s[mi])
    return tuple(s)


def node_parity(state: tuple[int, ...], n_nodes: int) -> int:
    p = 0
    for bit in state[:n_nodes]:
        p ^= bit
    return p


def reachable_orbits(
    n_nodes: int,
    edges: tuple[tuple[int, int], ...],
) -> list[set[tuple[int, ...]]]:
    total_bits = n_nodes + len(edges)
    all_states = set(product((0, 1), repeat=total_bits))
    orbits = []

    while all_states:
        root = next(iter(all_states))
        seen = {root}
        queue = deque([root])

        while queue:
            s = queue.popleft()
            for edge_index in range(len(edges)):
                t = act_edge(s, n_nodes, edges, edge_index)
                if t not in seen:
                    seen.add(t)
                    queue.append(t)

        all_states -= seen
        orbits.append(seen)

    return orbits


def linear_gf2_invariants(
    n_nodes: int,
    edges: tuple[tuple[int, int], ...],
    orbits: list[set[tuple[int, ...]]],
) -> list[list[int]]:
    total_bits = n_nodes + len(edges)
    invariants = []

    for mask in range(1, 1 << total_bits):
        indices = [i for i in range(total_bits) if (mask >> i) & 1]
        good = True
        for orbit in orbits:
            values = {
                sum(state[i] for i in indices) % 2
                for state in orbit
            }
            if len(values) != 1:
                good = False
                break
        if good:
            invariants.append(indices)

    return invariants


def graph_audit(n_nodes: int, edges: tuple[tuple[int, int], ...]) -> dict:
    orbits = reachable_orbits(n_nodes, edges)
    sizes = Counter(len(orbit) for orbit in orbits)

    assert all(
        len({node_parity(s, n_nodes) for s in orbit}) == 1
        for orbit in orbits
    )

    invariants = linear_gf2_invariants(n_nodes, edges, orbits)

    # For the connected graphs used below, the only linear invariant is
    # XOR of all node bits.
    assert invariants == [list(range(n_nodes))]

    # Every state with uniform node bits is fixed by every edge event.
    uniform_fixed = []
    total_mediators = len(edges)
    for node_value in (0, 1):
        for mediator_values in product((0, 1), repeat=total_mediators):
            state = (node_value,) * n_nodes + mediator_values
            assert all(
                act_edge(state, n_nodes, edges, e) == state
                for e in range(len(edges))
            )
            uniform_fixed.append(state)

    assert len(uniform_fixed) == 2 ** (len(edges) + 1)

    return {
        "n_nodes": n_nodes,
        "edges": [list(e) for e in edges],
        "state_count": 2 ** (n_nodes + len(edges)),
        "orbit_count": len(orbits),
        "orbit_size_histogram": {
            str(k): v for k, v in sorted(sizes.items())
        },
        "only_linear_gf2_invariant": list(range(n_nodes)),
        "interpretation_of_linear_invariant": "XOR parity of all node bits",
        "uniform_fixed_state_count": len(uniform_fixed),
    }


def order_audit() -> dict:
    # State layout:
    # nodes 0,1,2,3; mediators m01=4, m12=5, m23=6.
    n_nodes = 4
    edges = ((0, 1), (1, 2), (2, 3))
    states = list(product((0, 1), repeat=7))

    # Disjoint edge events e01 and e23.
    disjoint_equal = 0
    for s in states:
        left = act_edge(act_edge(s, n_nodes, edges, 0), n_nodes, edges, 2)
        right = act_edge(act_edge(s, n_nodes, edges, 2), n_nodes, edges, 0)
        if left == right:
            disjoint_equal += 1
    assert disjoint_equal == len(states)

    # Adjacent events e01 and e12.
    adjacent_equal = 0
    adjacent_witness = None
    for s in states:
        left = act_edge(act_edge(s, n_nodes, edges, 0), n_nodes, edges, 1)
        right = act_edge(act_edge(s, n_nodes, edges, 1), n_nodes, edges, 0)
        if left == right:
            adjacent_equal += 1
        elif adjacent_witness is None:
            adjacent_witness = {
                "input": list(s),
                "e01_then_e12": list(left),
                "e12_then_e01": list(right),
            }

    assert adjacent_equal == 72
    assert adjacent_witness is not None

    # Braid/Yang-Baxter-like relation:
    # G01 G12 G01 ?= G12 G01 G12.
    braid_equal = 0
    braid_witness = None
    for s in states:
        left = act_edge(
            act_edge(
                act_edge(s, n_nodes, edges, 0),
                n_nodes, edges, 1
            ),
            n_nodes, edges, 0
        )
        right = act_edge(
            act_edge(
                act_edge(s, n_nodes, edges, 1),
                n_nodes, edges, 0
            ),
            n_nodes, edges, 1
        )
        if left == right:
            braid_equal += 1
        elif braid_witness is None:
            braid_witness = {
                "input": list(s),
                "G01_G12_G01": list(left),
                "G12_G01_G12": list(right),
            }

    assert braid_equal == 48
    assert braid_witness is not None

    return {
        "tested_states": len(states),
        "disjoint_edges_commute": f"{disjoint_equal}/{len(states)}",
        "adjacent_edges_commute": f"{adjacent_equal}/{len(states)}",
        "adjacent_noncommutation_witness": adjacent_witness,
        "braid_relation_holds": f"{braid_equal}/{len(states)}",
        "braid_failure_witness": braid_witness,
    }


def verify() -> dict:
    # Direct local reversibility check.
    for a, b, m in product((0, 1), repeat=3):
        x = (a, b, m)
        # R14 forward inverse is not the same gate.  Explicit inverse:
        aa, bb, mm = local_gate(*x)
        d = aa ^ bb
        recovered = (
            aa ^ ((1 ^ mm) & d),
            bb ^ ((1 ^ mm) & d),
            mm ^ d,
        )
        assert recovered == x

    graphs = [
        graph_audit(3, ((0, 1), (1, 2), (2, 0))),
        graph_audit(4, ((0, 1), (1, 2), (2, 3), (3, 0))),
        graph_audit(4, ((0, 1), (1, 2), (2, 3))),
    ]

    result = {
        "status": "PASS",
        "graphs": graphs,
        "order_audit": order_audit(),
        "general_exact_invariant": (
            "For any graph and any sequence of R14 edge events, the XOR of "
            "all node bits is conserved because each local event flips either "
            "zero or exactly two endpoint bits."
        ),
        "conditional_interpretation": (
            "The candidate produces local reversible order-sensitive dynamics "
            "with a global Z2 conservation law. Disjoint events commute while "
            "overlapping events can encode physically different order. This "
            "is compatible with time as ordered consequence, but a physical "
            "event-selection/order rule is still missing."
        ),
        "not_generated": [
            "which edge event occurs next",
            "a physical duration or universal clock",
            "a continuum spacetime",
            "quantum interference",
            "identification of Z2 parity with any observed charge",
        ],
    }

    print(json.dumps(result, indent=2, sort_keys=True))
    return result


if __name__ == "__main__":
    verify()
