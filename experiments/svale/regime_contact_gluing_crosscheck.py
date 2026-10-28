#!/usr/bin/env python3
"""Crosscheck of Iben's pre-existing pairwise-but-not-global result.

Three chosen two-channel relational measurement contexts AB, BC, CA.
Each fair-bit, perfectly anticorrelated context is separately consistent;
their shared one-channel probabilities agree; no context-independent
three-bit global joint exists. This is known contextuality mathematics.
It does NOT show observed QM nor derive GTRCM probability law.
"""
from itertools import product
from fractions import Fraction
from collections import Counter
bits=list(product((0,1),repeat=3))
pair_contexts=((0,1),(1,2),(2,0))
def anti(a,b):return a!=b
accepted={c:tuple(s for s in bits if anti(s[c[0]],s[c[1]]))
          for c in pair_contexts}
all_constraints=[s for s in bits if all(anti(s[i],s[j]) for i,j in pair_contexts)]
assert len(all_constraints)==0
# Local distributions as exact rational pairs, no outside unknown global state.
pair_probs={c:{(0,1):Fraction(1,2),(1,0):Fraction(1,2)}
            for c in pair_contexts}
for v in range(3):
    probs=[]
    for c,P in pair_probs.items():
        if v in c:
            pos=c.index(v)
            probs.append(sum(w for pair,w in P.items() if pair[pos]==1))
    assert probs==[Fraction(1,2)]*2
print("PAIRWISE overlap compatibility PASS on each of 3 one-channel overlaps")
print("PAIRWISE local feasible anti-correlated assignments",len(accepted[(0,1)]))
print("GLOBAL compatible three-channel assignments",len(all_constraints),"PASS NEG")
# By contrast 3 equalities A=B, B=C, C=A are simultaneously realisable.
equal=[s for s in bits if all(s[i]==s[j] for i,j in pair_contexts)]
assert equal==[(0,0,0),(1,1,1)]
print("GLOBAL compatible equality assignments",equal)
print("RESULT: joint availability is a physical and probabilistic additional condition, not semantic permission")
print("CREDIT: Iben's earlier regime bridge; standard contextuality, not Svale original proof")
