#!/usr/bin/env python3
"""Kaja Rolf: archive-function tests, conditional mathematics (REP, not GTRCM GEN).
Run: python3 arkivgrenser.py. Python standard library only.
"""
from collections import defaultdict
from fractions import Fraction as F
from itertools import product
from math import log2, isclose

def information(joint):
    h=defaultdict(F)
    s=defaultdict(F)
    for (history,record),p in joint.items():
        h[history]+=p
        s[record]+=p
    return sum(float(p)*log2(float(p/(h[history]*s[record])))
               for (history,record),p in joint.items() if p)

def model(fn):
    joint=defaultdict(F)
    for history,key in product((0,1),repeat=2):
        joint[(history,fn(history,key))]+=F(1,4)
    return joint

def binary_entropy(x):
    x=float(x)
    return 0 if x in (0,1) else -x*log2(x)-(1-x)*log2(1-x)

def noisy(prob):
    joint=defaultdict(F)
    for history,flip in product((0,1),repeat=2):
        joint[(history,history^flip)]+=F(1,2)*(prob if flip else 1-prob)
    return joint

def redundant(prob):
    joint=defaultdict(F)
    for history,f1,f2 in product((0,1),repeat=3):
        w=F(1,2)*(prob if f1 else 1-prob)*(prob if f2 else 1-prob)
        joint[(history,(history^f1,history^f2))]+=w
    return joint

# Distributed archive: each local share is independent of the history bit.
assert information(model(lambda h,k:k))==0
assert information(model(lambda h,k:h^k))==0
assert isclose(information(model(lambda h,k:(k,h^k))),1)

# Provenance/role labels matter even with identical raw-bit multiset.
labeled=information(model(lambda h,k:(h,k)))
unlabeled=information(model(lambda h,k:tuple(sorted((h,k)))))
assert isclose(labeled,1)
assert isclose(unlabeled,.5)

# Noisy channel and redundant current traces.
for p in (F(0),F(1,10),F(1,4),F(1,2)):
    assert isclose(information(noisy(p)),1-binary_entropy(p),abs_tol=1e-12)
single=information(noisy(F(1,10)))
double=information(redundant(F(1,10)))
assert single<double<=1

# Retaining a count cannot recover the order of two past events.
j=defaultdict(F)
for a,b in product((0,1),repeat=2):
    j[((a,b),a+b)]+=F(1,4)
assert isclose(information(j),1.5)
assert (0,1)!=(1,0) and (0+1)==(1+0)

# An invertible recoding preserves history relative to the maintained decoder.
for codebit in (0,1):
    j2=defaultdict(F)
    for h in (0,1):
        j2[(h,(h^codebit,codebit))]+=F(1,2)
    assert information(j2)==1

if __name__=="__main__":
    print("PASS: archive-function counterexamples")
    print("XOR parts information bits:",0,0,1)
    print("Provenance labels bits:",labeled,unlabeled)
    for p in (F(0),F(1,10),F(1,4),F(1,2)):
        print("noise",p,"archive information",round(information(noisy(p)),9))
    print("redundant traces:",round(single,9),round(double,9))
    print("two-event count retains",information(j),"of 2 history bits")
