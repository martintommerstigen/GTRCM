#!/usr/bin/env python3
"""Andreas G22: temporal continuity certification has two different thresholds.

G21 made cross-epoch continuity explicit:

    observed temporal relation r = q XOR f

where

    q = delta(d)

is the true pair-relation change induced by node drift d, so q lies in the
graph cut/coboundary space C(G), and f is a corrupted temporal-audit vector.

Question
--------
How much temporal audit topology is needed for two different rights?

A. ZERO-DRIFT CERTIFICATION
   If the observed temporal report vector is all zero, when may Core conclude
   that the true relational baseline did not change, despite up to t bad audit
   edges?

B. ARBITRARY-DRIFT RECOVERY
   For an arbitrary observed temporal report, when may Core uniquely recover
   the true relation-change vector q despite up to t bad audit edges?

Results
-------
For connected G with minimum nonzero cut weight lambda(G):

    zero-drift certification under <=t audit errors
        iff lambda > t

    unique arbitrary-drift recovery under <=t audit errors
        iff lambda > 2t

The first condition is detection-like: a nonzero physical drift q could be
hidden as observed zero only if the error vector f=q, requiring at least
lambda bad audits.

The second is correction-like: two candidate true drift vectors q1,q2 can be
confused by error patterns of weight <=t iff q1 XOR q2 is a cut of weight
<=2t.

The script verifies the actual finite properties for every connected labeled
simple graph on n=2..6 vertices and t=1,2: 27,475 graphs.

REP/DER/DEM/NEG only. The audit-error budget remains an explicit model premise.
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
    values: set[int] = set()
    for subset in range(1 << n):
        vector = 0
        for i, (u, v) in enumerate(edges):
            if ((subset >> u) & 1) ^ ((subset >> v) & 1):
                vector |= 1 << i
        values.add(vector)
    return tuple(sorted(values))


def edge_connectivity_from_cuts(cuts: tuple[int, ...]) -> int:
    return min(codeword.bit_count() for codeword in cuts if codeword)


def errors_upto(edge_count: int, budget: int) -> tuple[int, ...]:
    out = [0]
    for weight in range(1, budget + 1):
        for positions in combinations(range(edge_count), weight):
            value = 0
            for i in positions:
                value |= 1 << i
            out.append(value)
    return tuple(out)


def actual_zero_drift_certificate(
    cuts: tuple[int, ...],
    edge_count: int,
    budget: int,
) -> bool:
    """Can observed r=0 only come from true q=0 under <=budget errors?"""
    errors = set(errors_upto(edge_count, budget))

    # observed zero means 0 = q XOR f, hence f=q.
    # Certification fails iff a nonzero valid physical drift q is itself an
    # allowed audit-error pattern.
    for q in cuts:
        if q != 0 and q in errors:
            return False
    return True


def canonical_coset(cuts: tuple[int, ...], value: int) -> int:
    return min(value ^ codeword for codeword in cuts)


def actual_unique_arbitrary_drift_recovery(
    cuts: tuple[int, ...],
    edge_count: int,
    budget: int,
) -> bool:
    """Check whether all <=budget error balls around cut codewords are disjoint."""
    errors = errors_upto(edge_count, budget)
    seen: dict[int, tuple[int, int]] = {}

    for q in cuts:
        for error in errors:
            observed = q ^ error
            if observed in seen:
                previous_q, _previous_error = seen[observed]
                if previous_q != q:
                    return False
            else:
                seen[observed] = (q, error)
    return True


def exhaustive_check() -> dict:
    counts: dict[int, int] = {}
    total = 0
    certification_checks = 0
    recovery_checks = 0

    for n in range(2, 7):
        universe = all_edges(n)
        count_n = 0

        for mask in range(1 << len(universe)):
            edges = tuple(
                universe[i]
                for i in range(len(universe))
                if (mask >> i) & 1
            )
            if not connected(n, edges):
                continue

            count_n += 1
            total += 1
            cuts = cut_space(n, edges)
            lam = edge_connectivity_from_cuts(cuts)

            for budget in (1, 2):
                actual_cert = actual_zero_drift_certificate(
                    cuts,
                    len(edges),
                    budget,
                )
                predicted_cert = lam > budget
                assert actual_cert == predicted_cert
                certification_checks += 1

                actual_recover = actual_unique_arbitrary_drift_recovery(
                    cuts,
                    len(edges),
                    budget,
                )
                predicted_recover = lam > 2 * budget
                assert actual_recover == predicted_recover
                recovery_checks += 1

        counts[n] = count_n

    assert counts == {
        2: 1,
        3: 4,
        4: 38,
        5: 728,
        6: 26704,
    }
    assert total == 27475

    return {
        "counts": counts,
        "graphs": total,
        "certification_checks": certification_checks,
        "recovery_checks": recovery_checks,
    }


def cut_vector(
    n: int,
    edges: tuple[Edge, ...],
    subset: tuple[int, ...],
) -> int:
    member = set(subset)
    value = 0
    for i, (u, v) in enumerate(edges):
        if (u in member) ^ (v in member):
            value |= 1 << i
    return value


def p4_hidden_drift_false_zero_witness() -> dict:
    """A tree cannot certify zero drift against even one bad continuity audit."""
    edges = ((0, 1), (1, 2), (2, 3))
    cuts = cut_space(4, edges)
    lam = edge_connectivity_from_cuts(cuts)
    assert lam == 1

    # True physical drift: flip component/node side {0} relative to the rest.
    q = cut_vector(4, edges, (0,))
    assert q.bit_count() == 1

    # One bad audit exactly cancels the physical drift.
    error = q
    observed = q ^ error
    assert observed == 0

    assert not actual_zero_drift_certificate(cuts, len(edges), 1)

    return {
        "lambda": lam,
        "true_relation_change": q,
        "audit_error": error,
        "observed": observed,
    }


def c4_certifies_zero_but_cannot_recover_arbitrary_drift_t1() -> dict:
    edges = ((0, 1), (1, 2), (2, 3), (0, 3))
    cuts = cut_space(4, edges)
    lam = edge_connectivity_from_cuts(cuts)
    assert lam == 2

    assert actual_zero_drift_certificate(cuts, len(edges), 1)
    assert not actual_unique_arbitrary_drift_recovery(cuts, len(edges), 1)

    return {
        "lambda": lam,
        "certifies_zero_under_t1": True,
        "recovers_arbitrary_drift_under_t1": False,
    }


def k4_thresholds() -> dict:
    edges = all_edges(4)
    cuts = cut_space(4, edges)
    lam = edge_connectivity_from_cuts(cuts)
    assert lam == 3

    # t=1: 3>1 and 3>2
    assert actual_zero_drift_certificate(cuts, len(edges), 1)
    assert actual_unique_arbitrary_drift_recovery(cuts, len(edges), 1)

    # t=2: 3>2 but 3 !>4
    assert actual_zero_drift_certificate(cuts, len(edges), 2)
    assert not actual_unique_arbitrary_drift_recovery(cuts, len(edges), 2)

    return {
        "lambda": lam,
        "t1_zero_certificate": True,
        "t1_arbitrary_recovery": True,
        "t2_zero_certificate": True,
        "t2_arbitrary_recovery": False,
    }


def k6_thresholds() -> dict:
    edges = all_edges(6)
    cuts = cut_space(6, edges)
    lam = edge_connectivity_from_cuts(cuts)
    assert lam == 5

    # t=2: 5>2 and 5>4
    assert actual_zero_drift_certificate(cuts, len(edges), 2)
    assert actual_unique_arbitrary_drift_recovery(cuts, len(edges), 2)

    return {
        "lambda": lam,
        "t2_zero_certificate": True,
        "t2_arbitrary_recovery": True,
    }


def false_zero_witness_for_every_insufficient_graph() -> dict:
    """Construct the minimum-cut cancellation witness whenever lambda<=t."""
    checked = 0
    witnessed = 0

    for n in range(2, 7):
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
            lam = edge_connectivity_from_cuts(cuts)
            minimum_cuts = [
                q for q in cuts if q != 0 and q.bit_count() == lam
            ]
            assert minimum_cuts

            for budget in (1, 2):
                checked += 1
                if lam <= budget:
                    q = minimum_cuts[0]
                    error = q
                    assert error.bit_count() <= budget
                    assert q ^ error == 0
                    assert not actual_zero_drift_certificate(
                        cuts,
                        len(edges),
                        budget,
                    )
                    witnessed += 1

    return {
        "graph_budget_cases": checked,
        "explicit_false_zero_witnesses": witnessed,
    }


def main() -> None:
    stats = exhaustive_check()
    p4 = p4_hidden_drift_false_zero_witness()
    c4 = c4_certifies_zero_but_cannot_recover_arbitrary_drift_t1()
    k4 = k4_thresholds()
    k6 = k6_thresholds()
    witness_stats = false_zero_witness_for_every_insufficient_graph()

    print("PASS connected labeled graphs n=2..6 =", stats["graphs"])
    print("PASS counts by n =", stats["counts"])
    print(
        "PASS zero-drift certification checks =",
        stats["certification_checks"],
        ": iff lambda > t for t=1,2",
    )
    print(
        "PASS arbitrary-drift recovery checks =",
        stats["recovery_checks"],
        ": iff lambda > 2t for t=1,2",
    )
    print("PASS P4 false-zero continuity witness =", p4)
    print("PASS C4 separates certification from recovery =", c4)
    print("PASS K4 thresholds =", k4)
    print("PASS K6 thresholds =", k6)
    print("PASS explicit insufficient-topology witnesses =", witness_stats)
    print(
        "RESULT: temporal continuity has at least two different inferential "
        "rights. To certify 'no relational drift' against <=t bad continuity "
        "audits requires lambda>t. To reconstruct arbitrary drift under the "
        "same error budget requires lambda>2t. RustWorld must state which "
        "right it is claiming rather than calling both 'continuity'."
    )


if __name__ == "__main__":
    main()
