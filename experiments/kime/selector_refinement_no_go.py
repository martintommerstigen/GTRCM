#!/usr/bin/env python3
"""Kime R65: no natural uniform JA selector under arbitrary coarse-graining.

Classical finite event-representation test, NOT a physics derivation:
For each nonempty finite labelled set X, permutation invariance forces
uniform probability u_X. If physically redundant fine labels can map
surjectively onto observationally real classes Y, a natural selector would
require pushforward f_* u_X = u_Y for ANY surjective f. This is impossible:
f:{0,1,2}->{A,A,B} gives (2/3,1/3) vs (1/2,1/2).
A prior measure mu_X satisfying f_*mu_X=mu_Y restores refinement
coherence, but mu_Y is an independent physical/math input.
Max entropy over raw labels is therefore NOT an ontological K law.
This is basic finite probability/category naturality math, applied to P1a,
not a new general no-go against all physically restricted symmetries.
"""
from itertools import product
from fractions import Fraction as F
from collections import Counter

def surjections(n,m):
    for labels in product(range(m),repeat=n):
        if set(labels)==set(range(m)):
            yield labels

def discrepancy(f,m):
    n=len(f)
    counts=Counter(f)
    coarse=tuple(F(counts[j],n) for j in range(m))
    naive=tuple(F(1,m) for _ in range(m))
    tv=sum(abs(coarse[j]-naive[j]) for j in range(m))/2
    return coarse,naive,tv

def main():
    checked=0
    failures=0
    examples=[]
    for n in range(2,8):
        for m in range(2,min(n,4)+1):
            for f in surjections(n,m):
                coarse,naive,tv=discrepancy(f,m)
                assert sum(coarse)==sum(naive)==1
                if tv:
                    failures+=1
                    if len(examples)<5:examples.append((n,m,f,coarse,naive,tv))
                checked+=1
    assert checked>1000
    assert failures>0
    print("surjective representation maps checked:",checked)
    print("uniform selector fails naturality on:",failures)
    for ex in examples:print("example:",ex)
    f=(0,0,1)
    assert discrepancy(f,2)==((F(2,3),F(1,3)),
                              (F(1,2),F(1,2)),F(1,6))
    for m in range(1,11):
        # m alternative labels for the SAME physical A, 1 label B.
        raw_A=F(m,m+1)
        assert raw_A!=F(1,2) if m!=1 else raw_A==F(1,2)
        # Reference probabilities push-forward with assigned physical
        # measure mu(A)=r. No new physical evidence from synonyms.
        for r in (F(1,3),F(1,2),F(3,4)):
            fine=(r/m,)*m+(1-r,)
            assert sum(fine)==1
            assert sum(fine[:-1])==r
            # KL(p||mu) minimized uniquely at p=mu by Gibbs inequality.
        print("synonymous A labels",m,"naive max-entropy P(A)",raw_A)
    print("PASS exact finite counterexample and coherent reference-weight fix")
    print("THEOREM (elementary): No uniform probability functor across all finite surjections.")
    print("LIMIT: physically permitted redescription surjections, fixed X and outcomes")
    print("are an explicit REP. No JA selector follows for actual nature.")
if __name__=='__main__':main()
