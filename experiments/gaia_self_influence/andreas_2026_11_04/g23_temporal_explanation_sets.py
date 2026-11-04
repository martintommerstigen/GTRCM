#!/usr/bin/env python3
"""Andreas G23: temporal explanation sets, not only worst-case topology rights.

G22 derived worst-case guarantees for temporal continuity under an assumed
audit-error budget t:

    zero-drift certification for all-zero reports iff lambda > t
    arbitrary-drift recovery for every possible case iff lambda > 2t

Those are topology-wide guarantees.

G23 instead asks the instance-specific question for the actually observed
temporal report vector r:

    Q_t(r) = { q in C(G) : HammingDistance(r,q) <= t }

where q is a physically valid pair-relation change (a cut-space vector).

The explanation set has four operational states:

    CONTRADICTION
        Q_t(r) is empty: the assumed budget/model cannot explain the report.

    ZERO_ONLY
        Q_t(r) = {0}: relational baseline invariance is uniquely supported
        under the stated budget, even if some observed audit bits are nonzero.

    UNIQUE_NONZERO
        exactly one nonzero q survives: a specific relational drift is uniquely
        decoded under the stated budget.

    AMBIGUOUS
        multiple q survive: Core must preserve them all.

This is finite list decoding over the temporal cut code. It refines G22:
worst-case topology tells what is guaranteed for every r; explanation sets tell
what this particular r licenses.

REP/DER/DEM/NEG only. Uniqueness remains conditional on the error budget and
binary temporal model.
"""

from __future__ import annotations

from collections import Counter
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
    values: set[int] = set()
    for subset in range(1 << n):
        q = 0
        for i, (u, v) in enumerate(edges):
            if ((subset >> u) & 1) ^ ((subset >> v) & 1):
                q |= 1 << i
        values.add(q)
    return tuple(sorted(values))


def lambda_from_cuts(cuts: tuple[int, ...]) -> int:
    return min(q.bit_count() for q in cuts if q)


def explanation_set(
    cuts: tuple[int, ...],
    observed: int,
    budget: int,
) -> tuple[int, ...]:
    return tuple(
        q
        for q in cuts
        if (observed ^ q).bit_count() <= budget
    )


def classify(explanations: tuple[int, ...]) -> str:
    if not explanations:
        return "CONTRADICTION"
    if explanations == (0,):
        return "ZERO_ONLY"
    if len(explanations) == 1:
        return "UNIQUE_NONZERO"
    return "AMBIGUOUS"


def named_k4_family_checks() -> dict:
    p4 = ((0, 1), (1, 2), (2, 3))
    c4 = ((0, 1), (1, 2), (2, 3), (0, 3))
    k4 = all_edges(4)

    expected = {
        ("P4", 1): {
            "CONTRADICTION": 0,
            "ZERO_ONLY": 0,
            "UNIQUE_NONZERO": 0,
            "AMBIGUOUS": 8,
        },
        ("P4", 2): {
            "CONTRADICTION": 0,
            "ZERO_ONLY": 0,
            "UNIQUE_NONZERO": 0,
            "AMBIGUOUS": 8,
        },
        ("C4", 1): {
            "CONTRADICTION": 0,
            "ZERO_ONLY": 1,
            "UNIQUE_NONZERO": 7,
            "AMBIGUOUS": 8,
        },
        ("C4", 2): {
            "CONTRADICTION": 0,
            "ZERO_ONLY": 0,
            "UNIQUE_NONZERO": 0,
            "AMBIGUOUS": 16,
        },
        ("K4", 1): {
            "CONTRADICTION": 8,
            "ZERO_ONLY": 7,
            "UNIQUE_NONZERO": 49,
            "AMBIGUOUS": 0,
        },
        ("K4", 2): {
            "CONTRADICTION": 0,
            "ZERO_ONLY": 1,
            "UNIQUE_NONZERO": 7,
            "AMBIGUOUS": 56,
        },
    }

    out = {}
    for name, edges in (("P4", p4), ("C4", c4), ("K4", k4)):
        cuts = cut_space(4, edges)
        lam = lambda_from_cuts(cuts)

        for budget in (1, 2):
            counts: Counter[str] = Counter()
            examples: dict[str, tuple[int, tuple[int, ...]]] = {}

            for observed in range(1 << len(edges)):
                explanations = explanation_set(cuts, observed, budget)
                state = classify(explanations)
                counts[state] += 1
                examples.setdefault(state, (observed, explanations))

            result = {
                "lambda": lam,
                **{key: counts[key] for key in (
                    "CONTRADICTION",
                    "ZERO_ONLY",
                    "UNIQUE_NONZERO",
                    "AMBIGUOUS",
                )},
            }
            assert {
                k: result[k]
                for k in (
                    "CONTRADICTION",
                    "ZERO_ONLY",
                    "UNIQUE_NONZERO",
                    "AMBIGUOUS",
                )
            } == expected[(name, budget)]

            out[(name, budget)] = {
                "counts": result,
                "examples": examples,
            }

    # Critical G23 fact: K4+t1 can certify zero drift even with one observed 1.
    k4cuts = cut_space(4, k4)
    one_bad_observed = 1  # one temporal audit bit is 1
    assert explanation_set(k4cuts, one_bad_observed, 1) == (0,)
    assert classify(explanation_set(k4cuts, one_bad_observed, 1)) == "ZERO_ONLY"

    # Same kind of one-bit report on C4 is ambiguous between zero drift + one
    # audit error and nonzero physical drift + one audit error.
    c4cuts = cut_space(4, c4)
    c4_one_bit = explanation_set(c4cuts, 1, 1)
    assert len(c4_one_bit) == 4
    assert 0 in c4_one_bit
    assert classify(c4_one_bit) == "AMBIGUOUS"

    return out


def global_guarantee_matches_g22() -> dict:
    """Verify G22's topology thresholds via actual explanation sets."""
    graph_count = 0
    budget_cases = 0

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

            graph_count += 1
            cuts = cut_space(n, edges)
            lam = lambda_from_cuts(cuts)

            for budget in (1, 2):
                budget_cases += 1

                # "Arbitrary recovery" means every report that is compatible
                # with the model has at most one true q.
                no_ambiguity = True
                for observed in range(1 << len(edges)):
                    explanations = explanation_set(cuts, observed, budget)
                    if len(explanations) > 1:
                        no_ambiguity = False
                        break
                assert no_ambiguity == (lam > 2 * budget)

                # Specific all-zero certificate from G22.
                zero_explanations = explanation_set(cuts, 0, budget)
                assert (zero_explanations == (0,)) == (lam > budget)

    assert graph_count == 771
    assert budget_cases == 1542

    return {
        "connected_graphs": graph_count,
        "graph_budget_cases": budget_cases,
    }


def k6_budget2_distribution() -> dict:
    edges = all_edges(6)
    cuts = cut_space(6, edges)
    assert lambda_from_cuts(cuts) == 5

    counts: Counter[str] = Counter()
    for observed in range(1 << len(edges)):
        counts[classify(explanation_set(cuts, observed, 2))] += 1

    # lambda=5 > 2*2, so no ambiguity anywhere.
    assert counts["AMBIGUOUS"] == 0

    # Each of 32 cut vectors has a Hamming ball radius 2 of size
    # 1 + C(15,1) + C(15,2) = 121, and these balls are disjoint.
    unique_total = 32 * (1 + 15 + 105)
    assert unique_total == 3872
    assert counts["ZERO_ONLY"] == 121
    assert counts["UNIQUE_NONZERO"] == 31 * 121
    assert counts["CONTRADICTION"] == (1 << 15) - unique_total

    return dict(counts)


def budget_relaxation_never_increases_certainty() -> dict:
    """Larger error budget can only add explanations, never remove them."""
    checked = 0
    strict_growth = 0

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

            cuts = cut_space(n, edges)
            for observed in range(1 << len(edges)):
                e1 = set(explanation_set(cuts, observed, 1))
                e2 = set(explanation_set(cuts, observed, 2))
                assert e1 <= e2
                checked += 1
                if e1 < e2:
                    strict_growth += 1

    return {
        "report_cases": checked,
        "strictly_more_explanations_at_budget2": strict_growth,
    }


def main() -> None:
    named = named_k4_family_checks()
    global_check = global_guarantee_matches_g22()
    k6 = k6_budget2_distribution()
    relaxation = budget_relaxation_never_increases_certainty()

    print("PASS named P4/C4/K4 explanation-state distributions")
    for key in sorted(named):
        print(" ", key, named[key]["counts"])

    print(
        "PASS K4 budget1 one-bit observed report => ZERO_ONLY, "
        "while C4 same form => AMBIGUOUS"
    )
    print("PASS G22 global thresholds recovered from explanation sets =", global_check)
    print("PASS K6 budget2 list-decoding distribution =", k6)
    print("PASS budget relaxation monotonicity =", relaxation)
    print(
        "RESULT: topology-wide capability and instance-specific evidence are "
        "different. Core should preserve the full temporal explanation set. "
        "A unique ZERO or DRIFT conclusion is legitimate only relative to the "
        "stated audit-error budget; increasing that budget can turn uniqueness "
        "back into ambiguity without changing any observation."
    )


if __name__ == "__main__":
    main()
