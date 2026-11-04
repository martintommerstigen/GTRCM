#!/usr/bin/env python3
"""Andreas G21: temporal continuity as an audited Z2 synchronization graph.

Context
-------
G20 showed that repeated snapshots constrain an error budget only when one
claims that the valid relation baseline is "the same" across epochs.

G21 makes that temporal identity claim operational.

Let node i have a binary hidden orientation z_i^(0) at epoch 0 and z_i^(1)
at epoch 1. Define node drift

    d_i = z_i^(0) XOR z_i^(1).

The valid pair relation at epoch t is

    c_ij^(t) = z_i^(t) XOR z_j^(t).

Therefore the pair-relation change across epochs is

    c_ij^(0) XOR c_ij^(1) = d_i XOR d_j.

A temporal continuity audit on pair ij is thus a Z2 relative measurement of
node drifts.

Key consequences
----------------
1. A zero-report temporal audit graph licenses full relational baseline
   invariance iff the audit graph is connected.

2. On a connected graph, any consistent temporal report vector determines all
   node drifts up to one global complement, hence determines the change of
   every pair relation, including unaudited pairs.

3. On a graph with c connected components, every consistent report vector has
   exactly 2^c drift assignments. Modulo the global complement, there are
   2^(c-1) distinct full relational-drift patterns left.

4. One bad temporal audit on a tree is NOT detectable: it is perfectly
   consistent with a real physical drift partition.

5. A bridgeless graph detects any one bad temporal audit; a 3-edge-connected
   graph can localize any one bad temporal audit only under explicit budget 1,
   reusing the G14/G18 coding bound.

6. Global drift d_i=1 for every node changes every hidden node orientation but
   leaves every pair relation unchanged. "Same relational baseline" is not the
   same claim as "same hidden node state."

REP/DER/DEM/NEG only. This is a finite binary continuity model, not a claim
about physical clocks or universal identity.
"""

from __future__ import annotations

from itertools import combinations


Edge = tuple[int, int]


def all_edges(n: int) -> tuple[Edge, ...]:
    return tuple(combinations(range(n), 2))


def normalized_edges(edges) -> tuple[Edge, ...]:
    return tuple(sorted((min(a, b), max(a, b)) for a, b in edges))


def components(n: int, edges: tuple[Edge, ...]) -> tuple[tuple[int, ...], ...]:
    adjacency = [[] for _ in range(n)]
    for u, v in edges:
        adjacency[u].append(v)
        adjacency[v].append(u)

    unseen = set(range(n))
    out: list[tuple[int, ...]] = []
    while unseen:
        root = min(unseen)
        stack = [root]
        unseen.remove(root)
        comp = [root]
        while stack:
            u = stack.pop()
            for v in adjacency[u]:
                if v in unseen:
                    unseen.remove(v)
                    comp.append(v)
                    stack.append(v)
        out.append(tuple(sorted(comp)))
    return tuple(sorted(out))


def component_count(n: int, edges: tuple[Edge, ...]) -> int:
    return len(components(n, edges))


def connected(n: int, edges: tuple[Edge, ...]) -> bool:
    return component_count(n, edges) == 1


def edge_connectivity(n: int, edges: tuple[Edge, ...]) -> int:
    if not connected(n, edges):
        return 0
    full = (1 << n) - 1
    best = len(edges)
    for subset in range(1, full):
        cut = 0
        for u, v in edges:
            if ((subset >> u) & 1) ^ ((subset >> v) & 1):
                cut += 1
        best = min(best, cut)
    return best


def report_from_drift(
    edges: tuple[Edge, ...],
    drift: int,
) -> int:
    report = 0
    for i, (u, v) in enumerate(edges):
        if ((drift >> u) & 1) ^ ((drift >> v) & 1):
            report |= 1 << i
    return report


def compatible_drifts(
    n: int,
    edges: tuple[Edge, ...],
    report: int,
) -> tuple[int, ...]:
    return tuple(
        drift
        for drift in range(1 << n)
        if report_from_drift(edges, drift) == report
    )


def full_relation_change(
    n: int,
    drift: int,
) -> int:
    return report_from_drift(all_edges(n), drift)


def distinct_full_relation_changes(
    n: int,
    drifts: tuple[int, ...],
) -> tuple[int, ...]:
    return tuple(sorted({full_relation_change(n, d) for d in drifts}))


def infer_full_change_if_connected(
    n: int,
    edges: tuple[Edge, ...],
    report: int,
) -> int | None:
    drifts = compatible_drifts(n, edges, report)
    if not drifts:
        return None
    full = distinct_full_relation_changes(n, drifts)
    if len(full) == 1:
        return full[0]
    return None


def remove_edges(
    edges: tuple[Edge, ...],
    removed_indices: set[int],
) -> tuple[Edge, ...]:
    return tuple(edge for i, edge in enumerate(edges) if i not in removed_indices)


def can_detect_any_one_bad_audit(n: int, edges: tuple[Edge, ...]) -> bool:
    if not connected(n, edges):
        return False
    for i in range(len(edges)):
        if not connected(n, remove_edges(edges, {i})):
            return False
    return True


def can_localize_any_one_bad_audit(n: int, edges: tuple[Edge, ...]) -> bool:
    if not can_detect_any_one_bad_audit(n, edges):
        return False
    for i, j in combinations(range(len(edges)), 2):
        if not connected(n, remove_edges(edges, {i, j})):
            return False
    return True


def single_bad_audit_localizer(
    n: int,
    edges: tuple[Edge, ...],
    observed_report: int,
) -> int | None:
    """Return edge index only under the explicit <=1 bad-audit model."""
    if not can_localize_any_one_bad_audit(n, edges):
        return None

    if compatible_drifts(n, edges, observed_report):
        return None

    candidates = []
    for i in range(len(edges)):
        repaired = observed_report ^ (1 << i)
        if compatible_drifts(n, edges, repaired):
            candidates.append(i)

    if len(candidates) == 1:
        return candidates[0]
    return None


def exhaustive_graph_report_check() -> dict:
    graph_counts: dict[int, int] = {}
    connected_counts: dict[int, int] = {}
    graph_total = 0
    report_total = 0
    consistent_total = 0

    for n in range(2, 6):
        universe = all_edges(n)
        g_count = 0
        c_count = 0

        for graph_mask in range(1 << len(universe)):
            edges = tuple(
                universe[i]
                for i in range(len(universe))
                if (graph_mask >> i) & 1
            )
            g_count += 1
            graph_total += 1
            c = component_count(n, edges)
            if c == 1:
                c_count += 1

            valid_reports = {
                report_from_drift(edges, drift)
                for drift in range(1 << n)
            }
            assert len(valid_reports) == 2 ** (n - c)

            per_consistent_solution_counts = []
            for report in range(1 << len(edges)):
                report_total += 1
                drifts = compatible_drifts(n, edges, report)
                if drifts:
                    consistent_total += 1
                    per_consistent_solution_counts.append(len(drifts))
                    assert len(drifts) == 2**c

                    full_changes = distinct_full_relation_changes(n, drifts)
                    assert len(full_changes) == 2 ** (c - 1)

                    inferred = infer_full_change_if_connected(n, edges, report)
                    if c == 1:
                        assert inferred is not None
                    else:
                        assert inferred is None

            assert len(per_consistent_solution_counts) == 2 ** (n - c)

            # Zero temporal report licenses full relation invariance iff the
            # audit graph is connected.
            zero_drifts = compatible_drifts(n, edges, 0)
            zero_full_changes = distinct_full_relation_changes(n, zero_drifts)
            if c == 1:
                assert zero_full_changes == (0,)
            else:
                assert len(zero_full_changes) == 2 ** (c - 1)
                assert any(change != 0 for change in zero_full_changes)

        graph_counts[n] = g_count
        connected_counts[n] = c_count

    assert graph_counts == {2: 2, 3: 8, 4: 64, 5: 1024}
    assert connected_counts == {2: 1, 3: 4, 4: 38, 5: 728}
    assert graph_total == 1098
    # Sum over every graph and every binary report on its present edges:
    # sum_G 2^|E(G)| = 3^(n choose 2), summed n=2..5.
    assert report_total == 3**1 + 3**3 + 3**6 + 3**10 == 59808

    return {
        "graph_counts": graph_counts,
        "connected_counts": connected_counts,
        "graph_total": graph_total,
        "report_total": report_total,
        "consistent_total": consistent_total,
    }


def named_temporal_bridge_checks() -> dict:
    p4 = ((0, 1), (1, 2), (2, 3))
    c4 = ((0, 1), (1, 2), (2, 3), (0, 3))
    k4 = all_edges(4)

    # True physical drift is zero. Corrupt exactly one temporal audit report.
    p4_bad_edge = 1  # BC
    p4_observed = 1 << p4_bad_edge
    p4_drifts = compatible_drifts(4, p4, p4_observed)

    # A tree has no cycle, so the bad audit is indistinguishable from a real
    # drift partition. Because the tree is connected, exactly two globally
    # complementary drift assignments fit.
    assert len(p4_drifts) == 2
    assert distinct_full_relation_changes(4, p4_drifts) != (0,)
    assert not can_detect_any_one_bad_audit(4, p4)

    # On C4 the same one-bit corruption violates cycle consistency.
    c4_observed = 1 << 1
    assert compatible_drifts(4, c4, c4_observed) == ()
    assert can_detect_any_one_bad_audit(4, c4)
    assert not can_localize_any_one_bad_audit(4, c4)
    assert single_bad_audit_localizer(4, c4, c4_observed) is None

    # K4 has enough redundancy to localize any one bad continuity audit under
    # the explicit budget-1 assumption.
    k4_bad_edge = 4
    k4_observed = 1 << k4_bad_edge
    assert compatible_drifts(4, k4, k4_observed) == ()
    assert can_detect_any_one_bad_audit(4, k4)
    assert can_localize_any_one_bad_audit(4, k4)
    assert single_bad_audit_localizer(4, k4, k4_observed) == k4_bad_edge

    return {
        "P4": {
            "edge_connectivity": edge_connectivity(4, p4),
            "bad_audit_still_consistent": True,
            "compatible_drift_assignments": p4_drifts,
            "inferred_full_changes": distinct_full_relation_changes(4, p4_drifts),
        },
        "C4": {
            "edge_connectivity": edge_connectivity(4, c4),
            "bad_audit_detected": True,
            "bad_audit_localized": False,
        },
        "K4": {
            "edge_connectivity": edge_connectivity(4, k4),
            "bad_audit_detected": True,
            "bad_audit_localized_under_budget1": k4[k4_bad_edge],
        },
    }


def global_flip_identity_check() -> None:
    n = 4
    edges = all_edges(n)

    no_drift = 0b0000
    every_node_flips = 0b1111

    assert no_drift != every_node_flips
    assert report_from_drift(edges, no_drift) == 0
    assert report_from_drift(edges, every_node_flips) == 0
    assert full_relation_change(n, no_drift) == 0
    assert full_relation_change(n, every_node_flips) == 0

    # Hidden node orientations can all change while every pair relation remains
    # identical. Relational continuity is therefore a quotient claim.
    assert compatible_drifts(n, edges, 0) == (0, 15)


def spanning_tree_reconstructs_full_relational_drift() -> None:
    """Noise-free connected audit tree predicts all pair changes."""
    tree = ((0, 1), (1, 2), (2, 3))
    full = all_edges(4)

    for drift in range(16):
        report = report_from_drift(tree, drift)
        predicted_full = infer_full_change_if_connected(4, tree, report)
        actual_full = report_from_drift(full, drift)
        assert predicted_full == actual_full


def topology_threshold_check() -> dict:
    checked = 0
    for n in range(2, 6):
        universe = all_edges(n)
        for mask in range(1 << len(universe)):
            edges = tuple(
                universe[i]
                for i in range(len(universe))
                if (mask >> i) & 1
            )
            if not connected(n, edges):
                continue

            lam = edge_connectivity(n, edges)
            assert can_detect_any_one_bad_audit(n, edges) == (lam >= 2)
            assert can_localize_any_one_bad_audit(n, edges) == (lam >= 3)
            checked += 1

    assert checked == 771
    return {"connected_graphs_checked": checked}


def main() -> None:
    exhaustive = exhaustive_graph_report_check()
    named = named_temporal_bridge_checks()
    global_flip_identity_check()
    spanning_tree_reconstructs_full_relational_drift()
    topology = topology_threshold_check()

    print("PASS all temporal audit graphs n=2..5 =", exhaustive["graph_total"])
    print("PASS all graph/report cases =", exhaustive["report_total"])
    print("PASS graph counts =", exhaustive["graph_counts"])
    print("PASS connected counts =", exhaustive["connected_counts"])
    print(
        "PASS every consistent report on c components has 2^c hidden drift assignments"
    )
    print(
        "PASS zero temporal reports imply full relational invariance iff audit graph is connected"
    )
    print(
        "PASS connected temporal graph determines full pair-relation change up to global node-flip gauge"
    )
    print("PASS noise-free spanning tree reconstructs every full K4 relational drift")
    print("PASS named temporal bridge controls =", named)
    print(
        "PASS temporal one-bad-audit thresholds over",
        topology["connected_graphs_checked"],
        "connected graphs: detect iff lambda>=2; localize under budget1 iff lambda>=3",
    )
    print(
        "RESULT: cross-epoch identity is itself an audited relational structure. "
        "A tree can establish a temporal bridge in the no-error model, but one "
        "bad continuity audit on that tree is indistinguishable from real drift. "
        "Temporal provenance therefore needs its own redundancy and error budget "
        "before it may justify combining evidence across epochs."
    )


if __name__ == "__main__":
    main()
