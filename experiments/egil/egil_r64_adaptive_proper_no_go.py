#!/usr/bin/env python3
"""Egil R64: adaptive local inquiry cannot distinguish a pure joint-law contrast
without event-linked cross-source comparison.

Provenance: Martin GTRCM -> Kime R37/R38 -> Eik R67/Andreas G30/Alda ->
Egil R59-R63 -> R64. This is a finite REPRESENTED CTMC, not nature's law.

The no-go assumes fresh independent world preparations per trial, non-invasive
proper-subsystem queries and no hidden shared event key. Same-run joining opens
an additional physically permitted comparison. Python standard library.
"""
from itertools import product
from collections import defaultdict
from math import exp, log2, isclose

N = 3
TIMES = (0.10, 0.15, 0.20)
PROPER = tuple(range(1, (1 << N) - 1))
FULL = (1 << N) - 1

def parity(bits):
    return bits.bit_count() % 2

def prob(sign):
    """Walsh inversion of the staggered-record distribution from R59."""
    moments = [1.0]
    for mask in range(1, FULL + 1):
        latest = max(t for i,t in enumerate(TIMES) if mask & (1 << i))
        correction = sign * (1 << N) * 0.5 * min(TIMES) if mask == FULL else 0.0
        moments.append(exp(-(1 << N) * latest + correction))
    p = tuple(sum((-1 if parity(y & mask) else 1) * c
                  for mask,c in enumerate(moments)) / (1 << N)
              for y in range(1 << N))
    assert min(p) >= 0 and abs(sum(p) - 1) < 1e-12
    return p

def marginal(p,mask):
    out = defaultdict(float)
    for x,q in enumerate(p):
        out[x & mask] += q
    return dict(out)

def tv(p,q):
    if isinstance(p,dict):
        return 0.5 * sum(abs(p.get(v,0)-q.get(v,0)) for v in set(p)|set(q))
    return 0.5 * sum(abs(x-y) for x,y in zip(p,q))

def two_round_exhaustive(pplus,pminus):
    """Every deterministic 2-round action tree, proper subsets, fresh samples.

    First action S has 2^|S| outcomes. Second action is ANY deterministic
    function of the first outcome: 6 choices at each branch.
    This covers 3*6^2+3*6^4 = 3996 policies for n=3.
    """
    ml = {sgn: {mask: marginal(p,mask) for mask in PROPER}
          for sgn,p in ((1,pplus),(-1,pminus))}
    tested = 0
    worst = 0.0
    for first in PROPER:
        values = tuple(sorted(ml[1][first]))
        assert values == tuple(sorted(ml[-1][first]))
        for mapping in product(PROPER, repeat=len(values)):
            policy = dict(zip(values,mapping))
            trajectories = []
            for sign in (1,-1):
                history = {}
                for first_result in values:
                    second = policy[first_result]
                    for second_result, mass2 in ml[sign][second].items():
                        key = (first,first_result,second,second_result)
                        history[key] = ml[sign][first][first_result] * mass2
                assert abs(sum(history.values())-1) < 1e-12
                trajectories.append(history)
            worst=max(worst,tv(*trajectories))
            tested+=1
    assert tested==3996,tested
    assert worst<1e-12,worst
    return tested,worst

def split_join(p, left_mask=0b011):
    right_mask = FULL ^ left_mask
    assert left_mask and right_mask and not left_mask & right_mask
    left = marginal(p,left_mask)
    right = marginal(p,right_mask)
    independent = tuple(left[y & left_mask]*right[y & right_mask]
                        for y in range(1 << N))
    assert abs(sum(independent)-1)<1e-12
    return independent

def joined(p,mispaired,eta):
    """A fraction eta truly shares same event; remaining groups mismatched."""
    return tuple(eta*a+(1-eta)*b for a,b in zip(p,mispaired))

def divergence_bits(p,q):
    return sum(a*log2(a/b) for a,b in zip(p,q) if a)

def mutual_information_equal_prior(a,b):
    middle=[(x+y)/2 for x,y in zip(a,b)]
    return (divergence_bits(a,middle)+divergence_bits(b,middle))/2

def main():
    plus,minus=prob(1),prob(-1)
    original=tv(plus,minus)
    assert abs(original-0.0829294643377947)<1e-13
    for mask in PROPER:
        assert tv(marginal(plus,mask),marginal(minus,mask))<1e-13
    print("All 6 proper-subset one-shot source laws identical PASS")
    count,worst=two_round_exhaustive(plus,minus)
    print(f"ALL {count} deterministic two-round adaptive policies "
          f"with fresh trials: TV <= {worst:.3g} PASS")
    qa,qb=split_join(plus),split_join(minus)
    assert tv(qa,qb)<1e-12
    assert all(abs(x-y)<1e-12 for x,y in zip(qa,qb))
    print("Independent-event / false pair joins cannot learn sigma PASS")
    for eta in (0,.1,.25,.5,.75,1):
        a,b=joined(plus,qa,eta),joined(minus,qb,eta)
        actual=tv(a,b)
        expected=eta*original
        assert abs(actual-expected)<1e-13,(eta,actual,expected)
        info=mutual_information_equal_prior(a,b)
        if eta==0: assert abs(info)<1e-13
        else: assert info>0
        print(f"  correct event-join fraction eta={eta:<4}: "
              f"TV={actual:.12f}, I(sigma;record)={info:.12f} bits")
    # Matched joins recover the whole original law distinction; each side
    # alone still has zero information.
    assert abs(mutual_information_equal_prior(plus,minus)-
               0.006714090660)<1e-10
    for mask in (0b011,0b100):
        a,b=marginal(plus,mask),marginal(minus,mask)
        assert tv(a,b)<1e-12
    print("NO-GO: adaptivity on independent proper-only sources cannot "
          "create a difference absent from every local response channel.")
    print("CONSTRUCTIVE: physically same-event provenance plus a new "
          "comparator makes the n-way distinction accessible.")
    print("LIMIT: rates, event identity, clock, joint measurement and "
          "fresh-prep assumption are NOT generated from GTRCM P0.")
    print("ALL R64 CHECKS PASS")

if __name__=="__main__":
    main()
