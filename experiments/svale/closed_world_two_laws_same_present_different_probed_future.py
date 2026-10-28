#!/usr/bin/env python3
"""Greg: two connected reversible micro-laws, same stationary present bit distribution,
different physically registered adjacent-event responses. Exact finite REP, not GEN.
"""
from itertools import permutations,product
from fractions import Fraction
N=8
h=lambda s:s&1
def cycle(F):
    s=0;seen=set()
    while s not in seen:
        seen.add(s);s=F[s]
    return len(seen)==N and s==0
def minimal_period(F):
    outcomes=[]
    s=0
    for k in range(N):
        outcomes.append(h(s));s=F[s]
    for p in (1,2,4,8):
        if all(outcomes[i]==outcomes[i%p] for i in range(N)):
            return p
    raise Exception("bad")
by_period={}
for F in permutations(range(8)):
    if cycle(F):
        by_period.setdefault(minimal_period(F),F)
assert set(by_period)=={2,4,8}
def run(F,s,r0,r1):
    # two physically represented CNOT measurement events interleaved with source transition
    r0 ^= h(s)
    s=F[s]
    r1 ^= h(s)
    return (s,r0,r1)
def undo(F,s,r0,r1):
    inv=[0]*8
    for i,j in enumerate(F):inv[j]=i
    r1 ^= h(s)
    s=inv[s]
    r0 ^= h(s)
    return s,r0,r1
def flip_fraction(F):
    return Fraction(sum(h(s)!=h(F[s]) for s in range(N)),N)
for period,F in sorted(by_period.items()):
    assert cycle(F)
    assert sum(h(s) for s in range(N))==4
    assert all(undo(F,*run(F,*t))==t for t in product(range(8),range(2),range(2)))
    assert all(run(F,s,0,0)[1]^run(F,s,0,0)[2] == (h(s)^h(F[s])) for s in range(8))
    print("PERIOD",period,"F",F,"single-time P(h=1)",Fraction(1,2),
          "two-contact P(record difference)",flip_fraction(F))
assert flip_fraction(by_period[2])==1
assert flip_fraction(by_period[8])<1
print("PASS 3 connected microsystems with reversible embedded meter, identical present one-bit marginals, different two-contact current records")
