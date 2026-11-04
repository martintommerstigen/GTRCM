#!/usr/bin/env python3
"""Kime R2b: Andreas AB6 independent audit + permutation-covariant law nonuniqueness.
Pure chosen four-bit asynchronous REP. No fundamental GTRCM physics derived.
"""
from fractions import Fraction
from itertools import product, permutations
from collections import Counter

N = 4
X = list(product((0,1), repeat=N))
def demand(rule, x, i):
    k = sum(x) - x[i]
    return (rule >> (4*x[i]+k)) & 1
def gamma(rule,x):
    return tuple(i for i in range(N) if demand(rule,x,i)!=x[i])
def fire(rule,x,i):
    assert i in gamma(rule,x)
    y=list(x); y[i]=demand(rule,x,i)
    return tuple(y)
def laws(rule,x):
    allowed=gamma(rule,x)
    if not allowed: return {},{}
    uniform={i:Fraction(1,len(allowed)) for i in allowed}
    weights={i:1+sum(x)-x[i] for i in allowed}
    tot=sum(weights.values())
    covariant={i:Fraction(weights[i],tot) for i in allowed}
    return uniform,covariant
def coarse_probability(rule,x,law):
    return sum((p for i,p in law.items() if sum(fire(rule,x,i))>sum(x)),Fraction(0))
def main():
    totals=Counter()
    witness=None
    for rule in range(256):
        for x in X:
            old=set(gamma(rule,x))
            if not old: continue
            uni, cov=laws(rule,x)
            totals['nonempty_current']+=1
            if uni!=cov:
                totals['different_micro_probs']+=1
                if witness is None:
                    witness=(rule,x,tuple(sorted(old)),uni,cov,coarse_probability(rule,x,uni),coarse_probability(rule,x,cov))
            if coarse_probability(rule,x,uni)!=coarse_probability(rule,x,cov):
                totals['different_coarse_probs']+=1
            for i in old:
                totals['allowed_events']+=1
                y=fire(rule,x,i)
                new=set(gamma(rule,y))
                if new!=old: totals['repertoire_changed']+=1
                if new-old: totals['opened_other_event']+=1
                for j in new-old:
                    z=fire(rule,y,j)
                    new2=set(gamma(rule,z))
                    if (new2-new) - {i,j}:
                        totals['three_role_cascade_candidates']+=1
    # Both laws are exactly permutation equivariant. Test all rules/states/S4.
    for rule in range(256):
        for x in X:
            a,b=laws(rule,x)
            for perm in permutations(range(N)):
                x2=tuple(x[perm[k]] for k in range(N))
                a2,b2=laws(rule,x2)
                assert a2=={perm.index(i):p for i,p in a.items()}
                assert b2=={perm.index(i):p for i,p in b.items()}
    assert totals['allowed_events']==8192
    assert totals['repertoire_changed']==6912
    assert totals['opened_other_event']==1792
    assert totals['different_coarse_probs']>0
    print("total",dict(totals))
    print("witness rule state available uniform covariant P(up) K1 K2:",witness)
    print("all 98304 rule/state/permutation equivariance checks: PASS")
if __name__=="__main__":main()
