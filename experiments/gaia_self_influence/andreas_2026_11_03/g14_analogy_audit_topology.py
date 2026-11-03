#!/usr/bin/env python3
"""Andreas G14: audit topology for distributed analog relations.

Binary relation model
---------------------
For a connected simple graph G=(V,E), a valid same-event analog relation is

    r_uv = z_u XOR z_v.

The hidden node bits z are not observed. Valid edge-label vectors therefore
form the cut/coboundary space of G.

Suppose exactly one observed pair relation is corrupted. We ask three distinct
questions:

1. TRANSFER:
   Can a relation between any two nodes be inferred from pairwise audited
   edges, assuming the edge labels are valid?
   For a connected graph: yes.

2. DETECT:
   Can any single corrupted edge be recognized as inconsistent with some
   valid node assignment?
   This holds iff G has no bridge, equivalently edge connectivity lambda >= 2.

3. LOCALIZE:
   Can two different single-edge corruptions always be distinguished from
   relational data alone?
   This holds iff G has no 1- or 2-edge cutset, equivalently lambda >= 3.

Why:
- a one-edge error is invisible exactly when that edge vector itself is a cut;
  this occurs exactly for bridges.
- errors on edges e and f have the same syndrome exactly when e XOR f is a
  cut vector; this occurs exactly when {e,f} is a 2-edge cut.

The script exhaustively verifies these claims for every connected labeled
simple graph on n=2..5 vertices (771 graphs total).

REP/DEM mathematics only. This does not model noisy probabilities, changing
node identities, authentication, or physical sensor semantics.
"""

from __future__ import annotations

from itertools import combinations
from math import comb


Edge = tuple[int, int]


def all_edges(n: int) -> tuple[Edge, ...]:
    return tuple(combinations(range(n), 2))


def connected(n: int, edges: tuple[Edge, ...]) -> bool:
    if n == 0:
        return True
    adj = [[] for _ in range(n)]
    for u, v in edges:
        adj[u].append(v)
        adj[v].append(u)
    seen = {0}
    stack = [0]
    while stack:
        u = stack.pop()
        for v in adj[u]:
            if v not in seen:
                seen.add(v)
                stack.append(v)
    return len(seen) == n


def cut_vector(n: int, edges: tuple[Edge, ...], subset_mask: int) -> int:
    """Return edge-bit vector for the cut delta(S)."""
    out = 0
    for i, (u, v) in enumerate(edges):
        su = (subset_mask >> u) & 1
        sv = (subset_mask >> v) & 1
        if su ^ sv:
            out |= 1 << i
    return out


def cut_space(n: int, edges: tuple[Edge, ...]) -> frozenset[int]:
    """All coboundaries. S and complement(S) give the same cut."""
    return frozenset(
        cut_vector(n, edges, mask)
        for mask in range(1 << n)
    )


def edge_connectivity(n: int, edges: tuple[Edge, ...]) -> int:
    """Brute-force global edge connectivity for connected small graphs."""
    if n <= 1:
        return 0
    if not connected(n, edges):
        return 0

    best = len(edges)
    full = (1 << n) - 1

    # Ignore empty/full subsets; complements duplicate cuts.
    for mask in range(1, full):
        c = cut_vector(n, edges, mask).bit_count()
        if c < best:
            best = c
    return best


def transfer_capable(n: int, edges: tuple[Edge, ...]) -> bool:
    return connected(n, edges)


def detect_all_single_errors(n: int, edges: tuple[Edge, ...]) -> bool:
    """Every unit edge-error must lie outside the valid cut space."""
    cuts = cut_space(n, edges)
    for i in range(len(edges)):
        if (1 << i) in cuts:
            return False
    return True


def localize_all_single_errors(n: int, edges: tuple[Edge, ...]) -> bool:
    """Every single-edge error must have a unique coset modulo cut space."""
    cuts = cut_space(n, edges)

    # Each must first be detectable.
    if not detect_all_single_errors(n, edges):
        return False

    # e_i and e_j have same syndrome iff e_i XOR e_j is a cut vector.
    for i, j in combinations(range(len(edges)), 2):
        if ((1 << i) ^ (1 << j)) in cuts:
            return False
    return True


def graph_from_edges(n: int, chosen: tuple[Edge, ...]) -> tuple[Edge, ...]:
    return tuple(sorted(chosen))


def named_examples() -> dict[str, dict]:
    # Path P4: connected tree, all edges are bridges.
    p4 = ((0, 1), (1, 2), (2, 3))

    # Cycle C4: no bridge, but edge connectivity only 2.
    c4 = ((0, 1), (1, 2), (2, 3), (0, 3))

    # K4: edge connectivity 3.
    k4 = all_edges(4)

    examples = {
        "P4": (4, p4),
        "C4": (4, c4),
        "K4": (4, k4),
    }

    out = {}
    for name, (n, edges) in examples.items():
        lam = edge_connectivity(n, edges)
        out[name] = {
            "n": n,
            "m": len(edges),
            "lambda": lam,
            "transfer": transfer_capable(n, edges),
            "detect": detect_all_single_errors(n, edges),
            "localize": localize_all_single_errors(n, edges),
        }

    assert out["P4"] == {
        "n": 4, "m": 3, "lambda": 1,
        "transfer": True, "detect": False, "localize": False,
    }
    assert out["C4"] == {
        "n": 4, "m": 4, "lambda": 2,
        "transfer": True, "detect": True, "localize": False,
    }
    assert out["K4"] == {
        "n": 4, "m": 6, "lambda": 3,
        "transfer": True, "detect": True, "localize": True,
    }

    return out


def exhaustive_check() -> dict:
    total_connected = 0
    by_n: dict[int, int] = {}
    by_lambda: dict[int, int] = {}
    checked_property_pairs = 0

    for n in range(2, 6):
        universe = all_edges(n)
        connected_count = 0

        for mask in range(1 << len(universe)):
            edges = tuple(
                universe[i]
                for i in range(len(universe))
                if (mask >> i) & 1
            )
            if not connected(n, edges):
                continue

            connected_count += 1
            total_connected += 1

            lam = edge_connectivity(n, edges)
            by_lambda[lam] = by_lambda.get(lam, 0) + 1

            transfer = transfer_capable(n, edges)
            detect = detect_all_single_errors(n, edges)
            localize = localize_all_single_errors(n, edges)

            # The finite theorem being tested.
            assert transfer
            assert detect == (lam >= 2)
            assert localize == (lam >= 3)

            # Direct graph-theoretic equivalent checks:
            cuts = cut_space(n, edges)

            # lambda=1 iff some single-edge vector is a cut.
            has_one_edge_cut = any(
                (1 << i) in cuts
                for i in range(len(edges))
            )
            assert has_one_edge_cut == (lam == 1)

            # If lambda>=2, failure of localization iff some pair is a cut.
            has_two_edge_cut = any(
                ((1 << i) ^ (1 << j)) in cuts
                for i, j in combinations(range(len(edges)), 2)
            )
            if lam >= 2:
                assert has_two_edge_cut == (lam == 2)

            checked_property_pairs += 1

        by_n[n] = connected_count

    # Known counts of connected labeled simple graphs.
    assert by_n == {2: 1, 3: 4, 4: 38, 5: 728}
    assert total_connected == 771

    return {
        "connected_graphs": total_connected,
        "by_n": by_n,
        "by_lambda": by_lambda,
        "checked": checked_property_pairs,
    }


def minimum_edges_by_capability() -> dict[int, dict[str, int | None]]:
    """Find minimum m among connected graphs on each n=2..5."""
    out: dict[int, dict[str, int | None]] = {}

    for n in range(2, 6):
        universe = all_edges(n)
        best_transfer = None
        best_detect = None
        best_localize = None

        for mask in range(1 << len(universe)):
            edges = tuple(
                universe[i]
                for i in range(len(universe))
                if (mask >> i) & 1
            )
            if not connected(n, edges):
                continue
            m = len(edges)

            if best_transfer is None or m < best_transfer:
                best_transfer = m

            if detect_all_single_errors(n, edges):
                if best_detect is None or m < best_detect:
                    best_detect = m

            if localize_all_single_errors(n, edges):
                if best_localize is None or m < best_localize:
                    best_localize = m

        out[n] = {
            "transfer": best_transfer,
            "detect": best_detect,
            "localize": best_localize,
        }

    # n=2 cannot have lambda>=2 in a simple graph.
    assert out[2] == {"transfer": 1, "detect": None, "localize": None}
    # n=3 triangle detects but cannot uniquely localize a single bad edge.
    assert out[3] == {"transfer": 2, "detect": 3, "localize": None}
    # K4 is the first simple graph that can uniquely localize one bad edge.
    assert out[4] == {"transfer": 3, "detect": 4, "localize": 6}
    # For five vertices: tree=4, cycle=5, 3-edge-connected minimum=8.
    assert out[5] == {"transfer": 4, "detect": 5, "localize": 8}

    return out


def main() -> None:
    examples = named_examples()
    stats = exhaustive_check()
    minima = minimum_edges_by_capability()

    print("PASS named examples:")
    for name, result in examples.items():
        print(" ", name, result)

    print("PASS connected labeled graphs n=2..5 =", stats["connected_graphs"])
    print("PASS counts by n =", stats["by_n"])
    print("PASS every graph: detect(single error) iff edge_connectivity >= 2")
    print("PASS every graph: localize(single error) iff edge_connectivity >= 3")
    print("PASS minimum audit edges by n =", minima)
    print(
        "RESULT: a connected tree is enough for relational transfer, "
        "a bridgeless graph is needed to detect any one bad relation, and "
        "3-edge-connectivity is needed to uniquely localize any one bad "
        "relation without an external truth anchor."
    )


if __name__ == "__main__":
    main()
