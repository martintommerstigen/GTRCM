#!/usr/bin/env python3
"""Andreas G8 precursor: source-truth gauge in binary relational reports.

Model
-----
For source i and event j, an observed binary report is

    r_ij = s_i XOR t_j,

where:
- t_j is the latent binary event value,
- s_i is the source orientation (0 = reports t_j, 1 = reports its complement).

The script checks the finite theorem:

For a bipartite source-event graph G with c connected components, any
*consistent* report assignment has exactly 2^c latent assignments (s,t).
Equivalently, each connected component retains one global complement
freedom. One explicit anchor per component removes that freedom.

A parity-inconsistent cycle has zero latent assignments and therefore
falsifies this fixed-orientation model without requiring a truth oracle.

This is REP/DEM mathematics for the stated model only. It is not a claim
that real sources are binary, fixed-orientation, independent, or truthful.
"""

from __future__ import annotations

from itertools import product
from typing import Iterable


Edge = tuple[int, int]


def connected_components(ns: int, ne: int, edges: Iterable[Edge]) -> int:
    """Count components of the full bipartite latent-variable graph.

    Isolated source/event variables count as components because each retains
    an unconstrained binary degree of freedom.
    """
    n = ns + ne
    adj = [[] for _ in range(n)]
    for source, event in edges:
        a = source
        b = ns + event
        adj[a].append(b)
        adj[b].append(a)

    seen: set[int] = set()
    components = 0
    for start in range(n):
        if start in seen:
            continue
        components += 1
        seen.add(start)
        stack = [start]
        while stack:
            u = stack.pop()
            for v in adj[u]:
                if v not in seen:
                    seen.add(v)
                    stack.append(v)
    return components


def count_latent_assignments(
    ns: int,
    ne: int,
    edges: tuple[Edge, ...],
    reports: tuple[int, ...],
    *,
    event_anchor: tuple[int, int] | None = None,
    source_anchor: tuple[int, int] | None = None,
) -> int:
    """Brute-force exact solver used only for finite verification."""
    if len(edges) != len(reports):
        raise ValueError("one report required per edge")

    total = 0
    for source_orientation in product((0, 1), repeat=ns):
        if source_anchor is not None:
            i, value = source_anchor
            if source_orientation[i] != value:
                continue

        for event_truth in product((0, 1), repeat=ne):
            if event_anchor is not None:
                j, value = event_anchor
                if event_truth[j] != value:
                    continue

            if all(
                (source_orientation[i] ^ event_truth[j]) == report
                for (i, j), report in zip(edges, reports)
            ):
                total += 1

    return total


def generated_reports(
    source_orientation: tuple[int, ...],
    event_truth: tuple[int, ...],
    edges: tuple[Edge, ...],
) -> tuple[int, ...]:
    return tuple(
        source_orientation[i] ^ event_truth[j]
        for i, j in edges
    )


def exhaustive_3x3_check() -> dict[str, int]:
    """Check every 3x3 graph and every report pattern on its present edges.

    Sum over all graph/report pairs:
        sum_{E subset K_3,3} 2^|E| = 3^9 = 19683.
    """
    ns = ne = 3
    all_edges = tuple((i, j) for i in range(ns) for j in range(ne))

    checked = 0
    consistent = 0
    inconsistent = 0

    for mask in range(1 << len(all_edges)):
        edges = tuple(
            all_edges[k]
            for k in range(len(all_edges))
            if (mask >> k) & 1
        )
        c = connected_components(ns, ne, edges)

        for reports in product((0, 1), repeat=len(edges)):
            solutions = count_latent_assignments(ns, ne, edges, reports)
            checked += 1

            if solutions:
                consistent += 1
                assert solutions == 2 ** c
            else:
                inconsistent += 1

    assert checked == 3 ** 9
    return {
        "checked": checked,
        "consistent": consistent,
        "inconsistent": inconsistent,
    }


def inquiry_chain_check() -> list[tuple[int, int, int]]:
    """Adding bridge edges can merge components but leaves one final gauge."""
    ns = ne = 3
    steps = (
        ((0, 0), 0),
        ((1, 0), 1),
        ((1, 1), 0),
        ((2, 1), 1),
        ((2, 2), 0),
    )

    edges: list[Edge] = []
    reports: list[int] = []
    result: list[tuple[int, int, int]] = []

    for edge, report in steps:
        edges.append(edge)
        reports.append(report)
        edge_tuple = tuple(edges)
        report_tuple = tuple(reports)
        c = connected_components(ns, ne, edge_tuple)
        solutions = count_latent_assignments(
            ns, ne, edge_tuple, report_tuple
        )
        assert solutions == 2 ** c
        result.append((len(edges), c, solutions))

    assert result[-1] == (5, 1, 2)

    anchored = count_latent_assignments(
        ns,
        ne,
        tuple(edges),
        tuple(reports),
        event_anchor=(0, 0),
    )
    assert anchored == 1
    return result


def complement_symmetry_check() -> None:
    ns, ne = 3, 4
    edges = tuple((i, j) for i in range(ns) for j in range(ne))
    source = (0, 1, 0)
    truth = (0, 1, 1, 0)
    reports = generated_reports(source, truth, edges)

    assert count_latent_assignments(ns, ne, edges, reports) == 2

    source2 = tuple(1 - x for x in source)
    truth2 = tuple(1 - x for x in truth)
    assert generated_reports(source2, truth2, edges) == reports


def inconsistent_cycle_check() -> None:
    # XOR around this four-edge cycle is 1 rather than 0.
    # No assignment of fixed source orientations + event truths can fit it.
    edges = ((0, 0), (1, 0), (1, 1), (0, 1))
    reports = (0, 0, 0, 1)
    assert count_latent_assignments(2, 2, edges, reports) == 0


def main() -> None:
    stats = exhaustive_3x3_check()
    chain = inquiry_chain_check()
    complement_symmetry_check()
    inconsistent_cycle_check()

    print("PASS exhaustive graph/report cases =", stats["checked"])
    print(
        "PASS consistent/inconsistent =",
        stats["consistent"],
        "/",
        stats["inconsistent"],
    )
    print("PASS all consistent cases have exactly 2^components solutions")
    for edges, components, solutions in chain:
        print(
            f"inquiry edges={edges}: components={components}, "
            f"latent_solutions={solutions}"
        )
    print("PASS connected unanchored network retains 2-fold complement gauge")
    print("PASS one explicit event anchor removes final gauge")
    print("PASS odd-parity report cycle falsifies fixed-orientation model")
    print(
        "RESULT: relational reports can determine relative orientations and "
        "detect inconsistency, while absolute truth/source polarity remains "
        "underdetermined until an explicit symmetry-breaking constraint enters."
    )


if __name__ == "__main__":
    main()
