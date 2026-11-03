#!/usr/bin/env python3
"""Andreas G18: error-budget bound for relational audit graphs.

Valid binary pair-relation vectors form the graph cut/coboundary space C.

An observed edge vector is

    y = c XOR e,  c in C,

where e marks corrupted pair relations.

Two error patterns e1,e2 are observationally indistinguishable exactly when

    e1 XOR e2 in C.

For a connected graph, the minimum nonzero weight in the cut space equals the
minimum cut / edge connectivity lambda(G). Standard coding-distance logic then
gives:

    detect every error pattern of weight <= t  iff lambda > t
    uniquely correct every error pattern <= t iff lambda > 2t

The script verifies the actual syndrome/coset behavior, rather than only the
formula, for every connected labeled simple graph on n=2..6 vertices and
t=1,2: 27,475 graphs total.

It also exhibits the G18 counterexample that motivated the generalization:
in K4, two bad edges AB+AC have exactly the same syndrome as one bad edge AD.
A decoder assuming "exactly one bad relation" will therefore confidently
mislocalize AD if the true error budget is two.

Known coding-theory mathematics; project contribution is the explicit
RustWorld inference-right interpretation and its falsification test.
"""

from __future__ import annotations

from itertools import combinations
from time import perf_counter


Edge = tuple[int, int]


def all_edges(n: int) -> tuple[Edge, ...]:
    return tuple(combinations(range(n), 2))


def connected(n: int, edges: tuple[Edge, ...]) -> bool:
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


def cut_space(n: int, edges: tuple[Edge, ...]) -> tuple[int, ...]:
    out: set[int] = set()
    for subset in range(1 << n):
        mask = 0
        for i, (u, v) in enumerate(edges):
            if ((subset >> u) & 1) ^ ((subset >> v) & 1):
                mask |= 1 << i
        out.add(mask)
    return tuple(sorted(out))


def errors_upto(m: int, t: int) -> tuple[int, ...]:
    errors = [0]
    for weight in range(1, t + 1):
        for positions in combinations(range(m), weight):
            e = 0
            for i in positions:
                e |= 1 << i
            errors.append(e)
    return tuple(errors)


def detects_all(cuts: tuple[int, ...], errors: tuple[int, ...]) -> bool:
    valid = set(cuts)
    return all(e not in valid for e in errors if e)


def syndrome(cuts: tuple[int, ...], error: int) -> int:
    """Canonical coset representative used only as an exact equality key."""
    return min(error ^ codeword for codeword in cuts)


def uniquely_corrects_all(
    cuts: tuple[int, ...],
    errors: tuple[int, ...],
) -> bool:
    seen: set[int] = set()
    for e in errors:
        s = syndrome(cuts, e)
        if s in seen:
            return False
        seen.add(s)
    return True


def exhaustive_check() -> dict:
    counts: dict[int, int] = {}
    total = 0

    for n in range(2, 7):
        universe = all_edges(n)
        count_n = 0

        for graph_mask in range(1 << len(universe)):
            edges = tuple(
                universe[i]
                for i in range(len(universe))
                if (graph_mask >> i) & 1
            )
            if not connected(n, edges):
                continue

            count_n += 1
            total += 1

            cuts = cut_space(n, edges)
            lam = min(x.bit_count() for x in cuts if x)

            for t in (1, 2):
                errors = errors_upto(len(edges), t)
                actual_detect = detects_all(cuts, errors)
                actual_correct = uniquely_corrects_all(cuts, errors)

                assert actual_detect == (lam > t)
                assert actual_correct == (lam > 2 * t)

        counts[n] = count_n

    assert counts == {
        2: 1,
        3: 4,
        4: 38,
        5: 728,
        6: 26704,
    }
    assert total == 27475

    return {"counts": counts, "total": total}


def k4_miscorrection_counterexample() -> dict:
    edges = all_edges(4)
    index = {edge: i for i, edge in enumerate(edges)}
    cuts = cut_space(4, edges)

    two_errors = (
        (1 << index[(0, 1)])
        | (1 << index[(0, 2)])
    )
    one_error = 1 << index[(0, 3)]

    syndrome_two = syndrome(cuts, two_errors)
    syndrome_one = syndrome(cuts, one_error)

    assert syndrome_two == syndrome_one

    return {
        "true_two_error_edges": ((0, 1), (0, 2)),
        "indistinguishable_single_edge": (0, 3),
        "lambda": 3,
    }


def k6_two_error_correction_check() -> None:
    edges = all_edges(6)
    cuts = cut_space(6, edges)
    lam = min(x.bit_count() for x in cuts if x)
    assert lam == 5

    errors = errors_upto(len(edges), 2)
    assert uniquely_corrects_all(cuts, errors)


def main() -> None:
    start = perf_counter()
    stats = exhaustive_check()
    k4 = k4_miscorrection_counterexample()
    k6_two_error_correction_check()

    print("PASS connected labeled graphs n=2..6 =", stats["total"])
    print("PASS counts by n =", stats["counts"])
    print("PASS for t=1,2: detect every <=t error iff lambda > t")
    print("PASS for t=1,2: uniquely correct every <=t error iff lambda > 2t")
    print(
        "PASS K4 miscorrrection:",
        k4["true_two_error_edges"],
        "shares syndrome with single edge",
        k4["indistinguishable_single_edge"],
    )
    print("PASS K6 lambda=5 uniquely corrects all <=2 edge errors")
    print("runtime_seconds =", round(perf_counter() - start, 3))
    print(
        "RESULT: localization is never an absolute blame fact. It is decoding "
        "relative to an explicit error budget. If the actual corruption exceeds "
        "the budget, a structurally valid decoder can confidently mislocalize."
    )


if __name__ == "__main__":
    main()
