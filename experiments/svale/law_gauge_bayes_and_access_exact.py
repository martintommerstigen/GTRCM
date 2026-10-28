#!/usr/bin/env python3
"""Independent audit: complete hidden-bath relabeling orbits, finite observation
Bayes success, and asymptotic law-identity bounds for 2 and 3 bath bits.

GTRCM status REP/DER/NEG only; this is known finite group + statistics.
"""
from itertools import product,permutations,combinations
from collections import Counter
from math import comb, log2, factorial
from fractions import Fraction
B=list(product((0,1),repeat=2))
def f(m,i):return (m>>i)&1
def apply_perm(m,p):
    return sum(f(m,i)<<p[i] for i in range(4))
def gate(m,s):
    r,i,w=s
    rn=r^f(m,i)^w
    return (rn,i,w^rn)
def permute(s,p):
    r,i,w=s
    return (r,p[i],w)
P=list(permutations(range(4)))
assert len(P)==24
C={}
for m in range(16):
    orbit={apply_perm(m,p) for p in P}
    assert all(x.bit_count()==m.bit_count() for x in orbit)
    assert len(orbit)==comb(4,m.bit_count())
    for p in P:
        n=apply_perm(m,p)
        for s in product((0,1),range(4),(0,1)):
            assert permute(gate(m,s),p)==gate(n,permute(s,p))
    C.setdefault(m.bit_count(),set()).update(orbit)
assert sorted((k,len(v)) for k,v in C.items())==[(k,comb(4,k)) for k in range(5)]
assert {frozenset(v) for v in C.values()}=={frozenset(apply_perm(m,p) for p in P) for m in range(16)}
print("PASS 16*24*16=6144 physical-state gauge-conjugation checks")
print("PASS label-gauge orbits",[(k,len(v)) for k,v in C.items()])
# With a fresh uniform hidden bath, all sequence distributions depend only
# on the number of truth-table entries that flip. For n samples, optimal Bayes
# exact success for 16 equally prior masks:
#   (1/16) sum_{j=0}^n C(n,j) max_{k=0..4} (k/4)^j (1-k/4)^(n-j).
# No passive n can exceed 5/16; limit is 5/16.
def success(n):
    tot=Fraction(0)
    for j in range(n+1):
        best=max(Fraction(k,4)**j * Fraction(4-k,4)**(n-j)
                 for k in range(5))
        tot+=comb(n,j)*best
    return tot/16
vals=[success(n) for n in range(21)]
assert vals[0]==Fraction(1,16)
assert all(vals[j]<=vals[j+1] for j in range(20))
assert all(v<=Fraction(5,16) for v in vals)
for j in (0,1,2,4,8,16,20):
    print("N passive contacts",j,"best law-identification probability",vals[j],float(vals[j]))
print("ASYMPTOTIC MAX 5/16; no amount of same passive data breaks the 5 gauge-orbit classes")
# 1, 2, 3 bath-bit truth-table size N=2**m; distinct law count 2**N,
# uniform hidden bath leads only N+1 observational classes. Conditional
# Shannon entropy of fine law label given infinitely many passive observations
# = N - H(Binomial(N, 1/2)).
for m in range(1,5):
    N=1<<m
    h=-sum((comb(N,k)/2**N)*log2(comb(N,k)/2**N) for k in range(N+1))
    print("m hidden bath bits",m,"fine laws",2**N,
          "passive classes",N+1,"H fine law",N,
          "H visible",round(h,9),"unresolved",round(N-h,9),
          "best asymptotic passive success",f"{N+1}/{2**N}")
# Three active preps + EXACT observed passive rate distinguish each mask,
# but three active preps + FINITE passive never guarantee zero-error
# for two masks with missing index 3 and truth weights 1 vs 2.
for missing in range(4):
    others=[i for i in range(4) if i!=missing]
    one=1<<others[0]
    two=one|(1<<missing)
    assert all(f(one,i)==f(two,i) for i in others)
    # Each masked law assigns positive probability to every possible
    # passive binary length-n sequence, for ALL finite n.
    for n in range(0,9):
        p1=Fraction(one.bit_count(),4)
        p2=Fraction(two.bit_count(),4)
        assert all((p1**j)*(1-p1)**(n-j)>0 and
                   (p2**j)*(1-p2)**(n-j)>0 for j in range(n+1))
print("PASS 4 omitted setting choices * 9 finite transcript lengths: physical finite passive data not zero-error")
print("CONCLUSION: mathematical label differences are gauge for a restricted access repertoire, but can become operative under an actual independently calibrated bath-preparation channel.")
