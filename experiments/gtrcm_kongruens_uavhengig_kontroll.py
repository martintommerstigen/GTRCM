#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""GTRCM: uavhengig kontroll av operativ kongruens i capped copy-birth-modellen.

Forskningsstatus: REP / matematisk DER / DEM / NEG, IKKE fysisk GEN.
Basert på, men uavhengig implementert fra:
- Vilde: experiments/vilde_marked_edge_congruence_and_cap.py
  vilde/helhetsutledning-kildeaudit-kausalitet-2026-10-25
- Eira: E12-serien, særlig B129/B130/B138/B143/B202
- Senere kilde-/kontrollnotat i privat forskningsbibliotek (25.10.2026).

Kjører med Python 3.10+ standardbibliotek. Ingen Github-filer skrives.
"""

from collections import Counter, defaultdict
from fractions import Fraction
from functools import lru_cache
from itertools import permutations
import math


def edges(*pairs):
    return frozenset(tuple(sorted((int(s[0]), int(s[1])))) for s in pairs)


START = edges("01", "02", "12")


def degrees(graph):
    d = Counter()
    for u, v in graph:
        d[u] += 1
        d[v] += 1
    return d


def admissible(graph, cap=5):
    d = degrees(graph)
    return sorted((u, v) for u, v in graph if d[u] < cap and d[v] < cap)


def born(graph, old_edge):
    n = max(max(pair) for pair in graph) + 1
    u, v = old_edge
    return frozenset(set(graph) | {(min(u, n), max(u, n)), (min(v, n), max(v, n))})


def neighbours(graph, k):
    out = set()
    for u, v in graph:
        if u == k:
            out.add(v)
        if v == k:
            out.add(u)
    return out


def h1(graph):
    d = degrees(graph)
    return len(graph), d[0], d[1], len(neighbours(graph, 0) & neighbours(graph, 1))


def h2(graph, cap=5):
    allowed = admissible(graph, cap)
    return (
        *h1(graph),
        len(allowed),
        sum(0 in x for x in allowed),
        sum(1 in x for x in allowed),
        int((0, 1) in allowed),
    )


def distribution(graph, projection=h2, cap=5, weight=None):
    choices = admissible(graph, cap)
    if not choices:
        return {"STOP": Fraction(1)}
    d = degrees(graph)
    weights = [Fraction(1) if weight is None else Fraction(weight(d[u], d[v]))
               for u, v in choices]
    denom = sum(weights)
    probs = defaultdict(Fraction)
    for pair, w in zip(choices, weights):
        probs[projection(born(graph, pair))] += w / denom
    return dict(probs)


def reachable(n, cap=5):
    states = {START}
    for _ in range(3, n):
        states = {born(g, e) for g in states for e in admissible(g, cap)}
    return states


def capacity_rule(graph, selected, cap):
    d = degrees(graph)
    u, v = selected
    eligible = admissible(graph, cap)
    tu, tv = int(d[u] == cap - 1), int(d[v] == cap - 1)
    Au = sum(u in ed for ed in eligible)
    Av = sum(v in ed for ed in eligible)
    return len(eligible) - tu*Au - tv*Av + tu*tv + 2 - tu - tv


def tv(p, q):
    return sum(abs(p.get(k, 0) - q.get(k, 0)) for k in set(p) | set(q)) / 2


def projected_after(graph, steps, projection):
    states = {graph: Fraction(1)}
    for _ in range(steps):
        new = defaultdict(Fraction)
        for state, mass in states.items():
            if state == "STOP":
                new[state] += mass
                continue
            opts = admissible(state)
            if not opts:
                new["STOP"] += mass
                continue
            for e in opts:
                new[born(state, e)] += mass / len(opts)
        states = dict(new)
    results = defaultdict(Fraction)
    for state, mass in states.items():
        results["STOP" if state == "STOP" else projection(state)] += mass
    return dict(results)


@lru_cache(None)
def rooted_maps(n):
    return [dict(enumerate((0, 1) + p)) for p in permutations(range(2, n))]


@lru_cache(None)
def canonical_rooted(graph):
    n = max(max(x) for x in graph) + 1
    return min(
        tuple(sorted(tuple(sorted((f[u], f[v]))) for u, v in graph))
        for f in rooted_maps(n)
    )


def signature_kernel_ok(groups, projection):
    return all(
        len({frozenset(distribution(g, projection).items()) for g in members}) == 1
        for members in groups.values()
    )


A5 = edges("01", "02", "03", "04", "12", "23", "24")
B5 = edges("01", "02", "03", "04", "12", "23", "34")
X6 = edges("01", "02", "04", "12", "13", "14", "15", "23", "45")
Y6 = edges("01", "02", "05", "12", "13", "14", "15", "23", "34")


def main():
    checks = {}
    for cap in range(3, 8):
        nchecked = 0
        for n in range(3, 8):
            for graph in reachable(n, cap):
                for edge in admissible(graph, cap):
                    assert capacity_rule(graph, edge, cap) == len(admissible(born(graph, edge), cap))
                    nchecked += 1
        checks[cap] = nchecked
    assert checks == {3: 3, 4: 198, 5: 3735, 6: 9306, 7: 11463}

    cls = []
    for n in range(3, 8):
        sample = reachable(n)
        h2_classes, rooted_classes = defaultdict(list), defaultdict(list)
        for g in sample:
            h2_classes[h2(g)].append(g)
            rooted_classes[canonical_rooted(g)].append(g)
        assert all(
            len({frozenset(distribution(g, h1).items()) for g in group}) == 1
            for group in h2_classes.values()
        )
        assert signature_kernel_ok(rooted_classes, canonical_rooted)
        bad_h2 = sum(
            len({frozenset(distribution(g, h2).items()) for g in group}) > 1
            for group in h2_classes.values()
        )
        cls.append((n, len(sample), len(h2_classes), bad_h2, len(rooted_classes)))

    assert cls == [
        (3, 1, 1, 0, 1),
        (4, 3, 3, 0, 3),
        (5, 15, 8, 2, 10),
        (6, 105, 25, 9, 39),
        (7, 588, 50, 24, 93),
    ]

    assert A5 in reachable(5) and B5 in reachable(5)
    assert h2(A5) == h2(B5) == (7, 4, 2, 1, 7, 4, 2, 1)
    assert distribution(A5, h1) == distribution(B5, h1)
    assert tv(distribution(A5), distribution(B5)) == Fraction(4, 7)
    assert tv(projected_after(A5, 2, h1), projected_after(B5, 2, h1)) == Fraction(13, 63)
    assert projected_after(A5, 2, h1).get("STOP", 0) == Fraction(1, 7)
    assert projected_after(B5, 2, h1).get("STOP", 0) == 0

    assert X6 in reachable(6) and Y6 in reachable(6)
    assert h2(X6) == h2(Y6) == (9, 3, 5, 2, 4, 2, 0, 0)
    assert distribution(X6) == distribution(Y6)
    assert tv(projected_after(X6, 2, h2), projected_after(Y6, 2, h2)) == Fraction(5, 12)
    assert tv(projected_after(X6, 3, h2), projected_after(Y6, 3, h2)) == Fraction(13, 24)
    assert tv(distribution(X6, weight=lambda a, b: a+b),
              distribution(Y6, weight=lambda a, b: a+b)) == Fraction(1, 22)
    assert tv(distribution(X6, weight=lambda a, b: a*b),
              distribution(Y6, weight=lambda a, b: a*b)) == Fraction(1, 10)

    eA = Counter(len(admissible(born(A5, e))) for e in admissible(A5))
    eB = Counter(len(admissible(born(B5, e))) for e in admissible(B5))
    assert eA == {0: 1, 4: 6}
    assert eB == {4: 4, 9: 3}
    assert sum(Fraction(k*v, sum(eA.values())) for k,v in eA.items()) == Fraction(24,7)
    assert sum(Fraction(k*v, sum(eB.values())) for k,v in eB.items()) == Fraction(43,7)

    print("PASS: all exact tests")
    print("capacity by cap:", checks, "total",sum(checks.values()))
    print("n, labelled, h2 classes, inconsistent h2 classes, rooted-isomorphism classes:")
    for row in cls: print(" ", row)
    print("A5/B5: h2 one-step TV", Fraction(4,7),
          "; h1 two-step with STOP TV", Fraction(13,63))
    print("X6/Y6: h2 first TV=0; two-step", Fraction(5,12),
          "; three-step",Fraction(13,24))
    print("X6/Y6 weighted first-step TV: sum",Fraction(1,22),"product",Fraction(1,10))
    print("A5/B5 next eligible count distributions:",dict(eA),dict(eB))
    print("Expected next eligible:",Fraction(24,7),Fraction(43,7))
    print("Optional exponential-race representation: for λΔ=1,")
    print("  P(second event within Δ | A5) =",
          sum(v/7*(1-math.exp(-k)) for k,v in eA.items()))
    print("  P(second event within Δ | B5) =",
          sum(v/7*(1-math.exp(-k)) for k,v in eB.items()))
    print("NOTE: local exponential clocks and λ are ASSUMED, not generated physical time.")


if __name__ == "__main__":
    main()
