#!/usr/bin/env python3
"""Andreas G19: error explanations are cosets, not absolute blame.

For a connected graph G with binary pair relations, valid relation vectors form
the cut/coboundary space C(G). Given an observed vector y, an error explanation
e is compatible iff

    y XOR e in C(G).

If e0 is one compatible explanation, then every compatible explanation is

    e0 XOR c,  c in C(G).

Therefore the complete explanation set is an affine coset of the cut space and
has exactly |C(G)| = 2^(|V|-1) members for every connected graph.

No amount of pair-relation redundancy, by itself, selects one absolute error
pattern. A decoder becomes unique only after an extra restriction such as a
maximum error weight, source attestation, temporal model, or other prior.

The script verifies cut-space cardinality for every connected labeled simple
graph on n=2..6 vertices (27,475 graphs), and prints the concrete K4 ambiguity
that caused the G18 correction.
"""

from __future__ import annotations

from itertools import combinations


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
        vector = 0
        for i, (u, v) in enumerate(edges):
            if ((subset >> u) & 1) ^ ((subset >> v) & 1):
                vector |= 1 << i
        out.add(vector)
    return tuple(sorted(out))


def compatible_explanations(
    cuts: tuple[int, ...],
    observed: int,
) -> tuple[int, ...]:
    valid = set(cuts)
    m = max((x.bit_length() for x in cuts), default=0)
    # The caller supplies edge count when full enumeration is needed; for the
    # concrete complete-graph checks below m equals the used edge width.
    return tuple(
        e
        for e in range(1 << m)
        if (observed ^ e) in valid
    )


def explanation_coset(
    cuts: tuple[int, ...],
    one_explanation: int,
) -> tuple[int, ...]:
    return tuple(sorted(one_explanation ^ c for c in cuts))


def errors_upto(m: int, budget: int) -> tuple[int, ...]:
    out = [0]
    for weight in range(1, budget + 1):
        for positions in combinations(range(m), weight):
            e = 0
            for i in positions:
                e |= 1 << i
            out.append(e)
    return tuple(out)


def compatible_upto_budget(
    cuts: tuple[int, ...],
    observed: int,
    m: int,
    budget: int,
) -> tuple[int, ...]:
    valid = set(cuts)
    return tuple(
        e
        for e in errors_upto(m, budget)
        if (observed ^ e) in valid
    )


def edge_names(mask: int, edges: tuple[Edge, ...]) -> tuple[Edge, ...]:
    return tuple(edge for i, edge in enumerate(edges) if (mask >> i) & 1)


def exhaustive_cardinality_check() -> dict:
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

            cuts = cut_space(n, edges)
            assert len(cuts) == 1 << (n - 1)

            # XOR by any fixed explanation is a bijection, so every syndrome
            # coset has the same cardinality. Check two representatives.
            for e0 in (0, (1 << len(edges)) - 1):
                coset = explanation_coset(cuts, e0)
                assert len(coset) == 1 << (n - 1)
                assert len(set(coset)) == len(coset)

            count_n += 1
            total += 1

        counts[n] = count_n

    assert counts == {2: 1, 3: 4, 4: 38, 5: 728, 6: 26704}
    assert total == 27475
    return {"counts": counts, "total": total}


def k4_examples() -> dict:
    edges = all_edges(4)
    index = {edge: i for i, edge in enumerate(edges)}
    cuts = cut_space(4, edges)

    # True test-harness error: AB + AC.
    observed_two = (
        (1 << index[(0, 1)])
        | (1 << index[(0, 2)])
    )
    all_two = explanation_coset(cuts, observed_two)
    assert len(all_two) == 8
    budget2_two = compatible_upto_budget(cuts, observed_two, len(edges), 2)
    assert len(budget2_two) == 3

    # A genuine single-error observation is also non-unique once budget 2
    # alternatives are admitted.
    observed_one = 1 << index[(2, 3)]
    budget1_one = compatible_upto_budget(cuts, observed_one, len(edges), 1)
    budget2_one = compatible_upto_budget(cuts, observed_one, len(edges), 2)
    assert len(budget1_one) == 1
    assert len(budget2_one) == 3

    return {
        "two_error_all": tuple(
            (e.bit_count(), edge_names(e, edges))
            for e in sorted(all_two, key=lambda x: (x.bit_count(), x))
        ),
        "two_error_budget2": tuple(
            edge_names(e, edges) for e in budget2_two
        ),
        "one_error_budget1_count": len(budget1_one),
        "one_error_budget2": tuple(
            edge_names(e, edges) for e in budget2_one
        ),
    }


def k6_budget2_unique_check() -> None:
    edges = all_edges(6)
    cuts = cut_space(6, edges)
    observed = 1 << 0
    compatible = compatible_upto_budget(cuts, observed, len(edges), 2)
    assert compatible == (observed,)

    # Absolute explanation is still not unique without a budget.
    assert len(explanation_coset(cuts, observed)) == 32


def main() -> None:
    stats = exhaustive_cardinality_check()
    k4 = k4_examples()
    k6_budget2_unique_check()

    print("PASS connected labeled graphs n=2..6 =", stats["total"])
    print("PASS counts by n =", stats["counts"])
    print("PASS every connected graph has 2^(n-1) error explanations per syndrome")
    print("K4 two-error syndrome: all explanations =", k4["two_error_all"])
    print("K4 two-error syndrome: <=2 explanations =", k4["two_error_budget2"])
    print(
        "PASS K4 genuine one-error case: budget1 count =",
        k4["one_error_budget1_count"],
        "budget2 alternatives =",
        k4["one_error_budget2"],
    )
    print("PASS K6: budget2 decoding unique, but 32 total unbounded explanations remain")
    print(
        "RESULT: absolute bad-edge identity is not identifiable from pair relations "
        "alone. A unique decoder output is always conditional on an extra error "
        "model or other asymmetry."
    )


if __name__ == "__main__":
    main()
