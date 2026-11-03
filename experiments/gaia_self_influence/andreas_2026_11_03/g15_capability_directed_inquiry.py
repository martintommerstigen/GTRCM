#!/usr/bin/env python3
"""Andreas G15: capability-directed pair-audit inquiry.

Builds on G14.

The Core is given only an audit graph, not hidden node truth. It chooses new
pair-audit edges to reach an explicit structural capability:

    TRANSFER   : connected graph
    DETECT     : edge connectivity >= 2
    LOCALIZE   : edge connectivity >= 3

For n<=5 this script uses exact combinational search over missing edges and
returns a minimum-cardinality upgrade plan. That is deliberately small and
transparent, not a scalable production optimizer.

Skin refusal is represented by forbidding an edge. The planner must recompute
a new minimum plan under the reduced action repertoire; no synthetic audit is
inserted.

REP/DEM only.
"""

from __future__ import annotations

from itertools import combinations


Edge = tuple[int, int]
TRANSFER = 1
DETECT = 2
LOCALIZE = 3


def all_edges(n: int) -> tuple[Edge, ...]:
    return tuple(combinations(range(n), 2))


def normalized(edges) -> tuple[Edge, ...]:
    return tuple(sorted((min(a, b), max(a, b)) for a, b in edges))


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


def cut_size(n: int, edges: tuple[Edge, ...], mask: int) -> int:
    count = 0
    for u, v in edges:
        if ((mask >> u) & 1) ^ ((mask >> v) & 1):
            count += 1
    return count


def edge_connectivity(n: int, edges: tuple[Edge, ...]) -> int:
    if n < 2 or not connected(n, edges):
        return 0
    full = (1 << n) - 1
    best = len(edges)
    for mask in range(1, full):
        best = min(best, cut_size(n, edges, mask))
    return best


def capability_level(n: int, edges: tuple[Edge, ...]) -> int:
    lam = edge_connectivity(n, edges)
    if lam >= 3:
        return LOCALIZE
    if lam >= 2:
        return DETECT
    if lam >= 1:
        return TRANSFER
    return 0


def capability_name(level: int) -> str:
    return {
        0: "NONE",
        TRANSFER: "TRANSFER",
        DETECT: "DETECT",
        LOCALIZE: "LOCALIZE",
    }[level]


def target_possible(n: int, target: int) -> bool:
    complete = all_edges(n)
    return capability_level(n, complete) >= target


def minimal_upgrade_plan(
    n: int,
    edges: tuple[Edge, ...],
    target: int,
    *,
    forbidden: frozenset[Edge] = frozenset(),
) -> tuple[Edge, ...] | None:
    """Return lexicographically first minimum-cardinality allowed plan."""
    edges = normalized(edges)
    present = set(edges)

    if capability_level(n, edges) >= target:
        return ()

    if not target_possible(n, target):
        return None

    candidates = tuple(
        e
        for e in all_edges(n)
        if e not in present and e not in forbidden
    )

    for k in range(1, len(candidates) + 1):
        for addition in combinations(candidates, k):
            upgraded = normalized(edges + addition)
            if capability_level(n, upgraded) >= target:
                # Since k increases monotonically, this is cardinality-minimal.
                return tuple(addition)

    return None


def verify_plan_minimal(
    n: int,
    edges: tuple[Edge, ...],
    target: int,
    plan: tuple[Edge, ...] | None,
    forbidden: frozenset[Edge] = frozenset(),
) -> None:
    if plan is None:
        # No allowed completion may reach target.
        present = set(edges)
        candidates = [
            e for e in all_edges(n)
            if e not in present and e not in forbidden
        ]
        for k in range(len(candidates) + 1):
            for addition in combinations(candidates, k):
                assert capability_level(n, normalized(edges + addition)) < target
        return

    upgraded = normalized(edges + plan)
    assert capability_level(n, upgraded) >= target

    # Every smaller allowed addition set must fail.
    present = set(edges)
    candidates = [
        e for e in all_edges(n)
        if e not in present and e not in forbidden
    ]
    for k in range(len(plan)):
        for addition in combinations(candidates, k):
            assert capability_level(n, normalized(edges + addition)) < target


def named_examples() -> dict:
    p4 = ((0, 1), (1, 2), (2, 3))
    c4 = ((0, 1), (1, 2), (2, 3), (0, 3))
    k4 = all_edges(4)

    assert capability_level(4, p4) == TRANSFER
    assert capability_level(4, c4) == DETECT
    assert capability_level(4, k4) == LOCALIZE

    p4_detect = minimal_upgrade_plan(4, p4, DETECT)
    assert p4_detect == ((0, 3),)

    p4_localize = minimal_upgrade_plan(4, p4, LOCALIZE)
    assert len(p4_localize or ()) == 3
    assert capability_level(4, normalized(p4 + p4_localize)) == LOCALIZE

    c4_localize = minimal_upgrade_plan(4, c4, LOCALIZE)
    assert len(c4_localize or ()) == 2

    assert minimal_upgrade_plan(4, k4, LOCALIZE) == ()

    # If Skin refuses the unique one-edge P4->DETECT shortcut (0,3),
    # the planner must not fabricate it. A two-edge alternative remains.
    refused = frozenset({(0, 3)})
    replanned = minimal_upgrade_plan(4, p4, DETECT, forbidden=refused)
    assert replanned is not None
    assert len(replanned) == 2
    assert (0, 3) not in replanned
    assert capability_level(4, normalized(p4 + replanned)) >= DETECT

    # Triangle can detect one bad edge but cannot ever uniquely localize it
    # in a simple three-node graph.
    triangle = all_edges(3)
    assert capability_level(3, triangle) == DETECT
    assert minimal_upgrade_plan(3, triangle, LOCALIZE) is None

    return {
        "P4_to_DETECT": p4_detect,
        "P4_to_LOCALIZE": p4_localize,
        "C4_to_LOCALIZE": c4_localize,
        "P4_DETECT_after_refusal": replanned,
    }


def exhaustive_planner_check() -> dict:
    checked_graph_targets = 0
    impossible = 0
    max_plan = {
        DETECT: 0,
        LOCALIZE: 0,
    }
    plan_histogram = {
        DETECT: {},
        LOCALIZE: {},
    }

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

            for target in (DETECT, LOCALIZE):
                plan = minimal_upgrade_plan(n, edges, target)
                verify_plan_minimal(n, edges, target, plan)
                checked_graph_targets += 1

                if plan is None:
                    impossible += 1
                    continue

                k = len(plan)
                max_plan[target] = max(max_plan[target], k)
                hist = plan_histogram[target]
                hist[k] = hist.get(k, 0) + 1

    assert checked_graph_targets == 771 * 2

    return {
        "checked_graph_targets": checked_graph_targets,
        "impossible": impossible,
        "max_plan": max_plan,
        "plan_histogram": plan_histogram,
    }


def refusal_replanning_check() -> dict:
    """Across small graphs, verify that one refused proposed edge is respected."""
    checked = 0
    became_impossible = 0
    more_expensive = 0
    same_cost_alternative = 0

    for n in range(3, 6):
        universe = all_edges(n)

        for mask in range(1 << len(universe)):
            edges = tuple(
                universe[i]
                for i in range(len(universe))
                if (mask >> i) & 1
            )
            if not connected(n, edges):
                continue

            for target in (DETECT, LOCALIZE):
                plan = minimal_upgrade_plan(n, edges, target)
                if not plan:
                    continue

                refused_edge = plan[0]
                new_plan = minimal_upgrade_plan(
                    n,
                    edges,
                    target,
                    forbidden=frozenset({refused_edge}),
                )
                verify_plan_minimal(
                    n,
                    edges,
                    target,
                    new_plan,
                    forbidden=frozenset({refused_edge}),
                )

                checked += 1
                if new_plan is None:
                    became_impossible += 1
                elif len(new_plan) > len(plan):
                    more_expensive += 1
                else:
                    assert len(new_plan) == len(plan)
                    same_cost_alternative += 1

                if new_plan is not None:
                    assert refused_edge not in new_plan

    return {
        "checked_refusals": checked,
        "became_impossible": became_impossible,
        "more_expensive": more_expensive,
        "same_cost_alternative": same_cost_alternative,
    }


def main() -> None:
    examples = named_examples()
    stats = exhaustive_planner_check()
    refusals = refusal_replanning_check()

    print("PASS named capability-directed plans =", examples)
    print(
        "PASS exact minimum planner over graph-target pairs =",
        stats["checked_graph_targets"],
    )
    print("PASS plan histogram DETECT =", stats["plan_histogram"][DETECT])
    print("PASS plan histogram LOCALIZE =", stats["plan_histogram"][LOCALIZE])
    print("PASS max plan sizes =", stats["max_plan"])
    print("PASS impossible target cases =", stats["impossible"])
    print("PASS refusal replans =", refusals)
    print(
        "RESULT: inquiry can be directed by the structural inferential right "
        "that is missing. Skin refusal changes the reachable topology and "
        "therefore the minimum plan; it never counts as a measurement."
    )


if __name__ == "__main__":
    main()
