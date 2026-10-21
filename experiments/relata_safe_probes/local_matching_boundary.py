#!/usr/bin/env python3
"""Conditional GTRCM local matching and source-alignment model.

Reproduces exact random greedy matching probabilities, four-cycle spectral
source alignment, finite-cap resource viability, and stochastic link renewal.
No ontological GEN or empirical physical validation. Standard library only.
"""
import itertools
import math
from collections import Counter
from fractions import Fraction
from functools import lru_cache


def greedy_cycle(n, order):
    occupied, selected = set(), []
    for u in order:
        v = (u + 1) % n
        if u not in occupied and v not in occupied:
            selected.append(u)
            occupied.update((u, v))
    return frozenset(selected)


@lru_cache(None)
def perfect_path(n):
    if n == 0:
        return Fraction(1)
    if n % 2:
        return Fraction(0)
    return sum((perfect_path(i - 1) * perfect_path(n - i - 1)
                for i in range(1, n)), Fraction(0)) / (n - 1)


def exhaustive_matching():
    for n, expected in [(4, Fraction(1)), (6, Fraction(2, 3)),
                        (8, Fraction(7, 15))]:
        outcome = Counter(greedy_cycle(n, order)
                          for order in itertools.permutations(range(n)))
        perfect = Fraction(
            sum(v for matching, v in outcome.items()
                if len(matching) == n // 2), math.factorial(n))
        assert perfect == perfect_path(n - 2) == expected
        print("cycle", n, "perfect probability", str(perfect),
              "distinct final matchings", len(outcome))
    for n in range(4, 22, 2):
        print("cycle", n, "recurrence", str(perfect_path(n-2)))


def edge_weights(style, k=0.5, eps=0.05):
    edges = [(0, 1), (1, 2), (2, 3), (3, 0)]
    if style == "uniform":
        return {e: (k + eps) / 2 for e in edges}
    strong = {0, 2} if style == "good" else {1, 3}
    return {edge: k if i in strong else eps
            for i, edge in enumerate(edges)}


def source_eigenvalue(weights, g):
    mean = sum(g)/4
    v = [x - mean for x in g]
    Lv = [0.] * 4
    for (i, j), w in weights.items():
        Lv[i] += w*(v[i]-v[j])
        Lv[j] += w*(v[j]-v[i])
    eigen = sum(a*b for a, b in zip(v, Lv)) / sum(x*x for x in v)
    assert max(abs(z - eigen*x) for z, x in zip(Lv, v)) < 1e-12
    return eigen


def resource_unbounded(t, K, r0=.2, a=.2, b=.3):
    D, S = b-a, a+b
    flux = -math.expm1(-2*K*t)
    return (r0+D*t/2-S/(4*K)*flux,
            r0+D*t/2+S/(4*K)*flux)


def bisect(f, lo, hi):
    assert f(lo)*f(hi) <= 0
    sign = f(lo)
    for _ in range(80):
        mid = (lo+hi)/2
        if sign*f(mid) <= 0:
            hi = mid
        else:
            lo, sign = mid, f(mid)
    return (lo+hi)/2


def viability():
    a, b, k, eps, r0, rmin, cap = .2, .3, .5, .05, .2, .05, .5
    results = {}
    for style in ["good", "uniform", "bad"]:
        weights = edge_weights(style, k, eps)
        assert abs(sum(weights.values()) - 2*(k+eps)) < 1e-12
        eigen = source_eigenvalue(weights, [-a, b, b, -a])
        K = eigen/2
        D, S = b-a, a+b
        tmin = math.log(S/D)/(2*K)
        lowest_free = r0-(a/2-D/4*math.log(S/D))/K
        tcap = bisect(lambda t: resource_unbounded(t, K)[1] - cap,
                      0, 100)
        rdcap, _ = resource_unbounded(tcap, K)
        if rdcap <= rmin:
            failure = bisect(lambda t: resource_unbounded(t, K)[0] - rmin,
                             0, tcap)
        else:
            failure = None
        print(style, "K", K, "forcing eigenvalue", eigen,
              "chi", S*S/eigen, "free min", lowest_free,
              "t_free_min", tmin, "cap time", tcap,
              "deficit at cap", rdcap, "failure before cap", failure)
        results[style] = (eigen, failure)
        if style == "good":
            assert tmin < tcap and lowest_free > rmin
            # At supplier cap, deficit increases toward cap-a/K.
            assert rdcap < cap-a/K and cap-a/K > rmin
            assert b-K*(cap-rdcap) > 0
        else:
            assert failure is not None
    assert results["good"][0] == 1 and results["good"][1] is None
    assert abs(results["uniform"][0]-.55) < 1e-12
    assert 1.08 < results["uniform"][1] < 1.09
    assert abs(results["bad"][0]-.1) < 1e-12
    assert .78 < results["bad"][1] < .8


def stochastic_boundary():
    ratio = Fraction(10)
    normal = 1+4*ratio+2*ratio**2
    pi = (Fraction(1, normal), 4*ratio/normal, 2*ratio**2/normal)
    assert pi == (Fraction(1,241), Fraction(40,241),
                  Fraction(200,241))
    # lambda=.5, mu=.05. No-bond sojourn duration is Exp(4lambda).
    p_long = math.exp(-4*.5*3)
    # With r<=B=.5, rmin=.05, a=.2, eps=.05:
    # dr_deficit <= -a+2eps*B = -.15 in zero-bond state.
    assert abs(-.2+2*.05*.5+.15) < 1e-12
    assert abs(p_long-math.exp(-6)) < 1e-14
    print("stationary pi0/pi1/pi2", [str(v) for v in pi])
    print("probability per no-bond visit of duration >= 3", p_long)


def gradient_sensitive_choice():
    tau, eps, a, b = .1, .05, .2, .3
    dR = (a+b)/(2*eps)*(-math.expm1(-2*eps*tau))
    rate_good, rate_bad = 1+60*dR, 1
    p_good = rate_good/(rate_good+rate_bad)
    assert .7993 < p_good < .7995
    print("scout reserve gradient", dR,
          "conditional good orientation chance", p_good)
    # Does NOT claim probability of physical survival before binding!


if __name__ == "__main__":
    exhaustive_matching()
    viability()
    stochastic_boundary()
    gradient_sensitive_choice()
    a, b, k, eps, r0, rmin = .2, .3, .5, .05, .2, .05
    gap = b - a
    C = a/2 - gap/4 * math.log((a+b)/gap)
    assert C > 0 and C/k <= r0-rmin < 2*C/(k+eps)
    print("selective-only viable buffer interval:", C/k, 2*C/(k+eps))
    print("All finite checks passed (not empirical physics validation).")
