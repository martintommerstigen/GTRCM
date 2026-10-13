#!/usr/bin/env python3
"""Passive versus intervention-sensitive histories (REP/DER, not GTRCM GEN).
Finite, deterministic structural models; Python standard library only.
"""
from itertools import product

def evaluate(history: int, model: str, intervention=None):
    """Assignments in represented order history -> b -> c.
    intervention is None, ('b', 0/1), or ('a', 0/1).
    """
    assert history in (0, 1)
    assert model in ("cancellation", "inert")
    a = history
    if intervention and intervention[0] == "a":
        a = intervention[1]
    b = a
    if intervention and intervention[0] == "b":
        b = intervention[1]
    c = (a ^ b) if model == "cancellation" else 0
    return a, b, c

def coupled(history: int, spark: int, model: str):
    """Same-type local signal s perturbs b; assumes s is physically accessible."""
    a = history
    b = a ^ spark
    c = (a ^ b) if model == "cancellation" else 0
    return a, spark, b, c

def audit():
    for h in (0, 1):
        assert evaluate(h, "cancellation") == evaluate(h, "inert")
        for forced in (0, 1):
            assert evaluate(h, "cancellation", ("a", forced)) == evaluate(
                h, "inert", ("a", forced)
            )
    observed = [evaluate(h, "cancellation") for h in (0, 1)]
    assert all(evaluate(h, "cancellation", ("a", 0))[2] == 0
               and evaluate(h, "cancellation", ("a", 1))[2] == 0
               for h in (0, 1))

    intervention_rows = []
    for h, forced_b in product((0, 1), repeat=2):
        y_cancel = evaluate(h, "cancellation", ("b", forced_b))[2]
        y_inert = evaluate(h, "inert", ("b", forced_b))[2]
        intervention_rows.append((h, forced_b, y_cancel, y_inert))
        assert y_cancel == (h ^ forced_b)
        assert y_inert == 0
    distinguish = [row for row in intervention_rows if row[2] != row[3]]
    assert len(distinguish) == 2

    print("Passive (a,b,c), both models:", observed)
    print("do(a): models identical for all 4 preparations")
    print("do(b) columns: history forced_b cancellation inert")
    for row in intervention_rows:
        print(*row)
    print("Distinguishable under do(b):", len(distinguish), "/ 4")
    print("Total history effect on c: 0 under do(a) in cancellation model")
    print("Controlled effect of b on c: 1-bit XOR flip for fixed a")
    for h, s in product((0, 1), repeat=2):
        active = coupled(h, s, "cancellation")
        inert = coupled(h, s, "inert")
        assert (active == inert) == (s == 0)
        assert active[3] == s and inert[3] == 0
    print("Coupled signal s: 0 -> same outputs; 1 -> different outputs, both histories")

if __name__ == "__main__":
    audit()
