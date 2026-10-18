#!/usr/bin/env python3
"""Kaja: reversible records, entropy, and directional binary observations.
REP/DER/DEM/NEG only; no cosmological or ontological GEN.
"""
from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import comb, log2, isclose

def entropy(d):
    return -sum(float(v)*log2(float(v)) for v in d.values() if v)

def project(d, positions):
    out={}
    for x,v in d.items():
        k=tuple(x[i] for i in positions)
        out[k]=out.get(k,F(0))+v
    return out

def mutual(d,a,b):
    return entropy(project(d,a))+entropy(project(d,b))-entropy(project(d,a+b))

def hb(p):
    p=float(p)
    return -p*log2(p)-(1-p)*log2(1-p) if 0<p<1 else 0

def word_dist(word,n,sign):
    L=len(word)
    ct=Counter(tuple(word[(i+j*sign)%L] for j in range(n)) for i in range(L))
    return {x:F(v,L) for x,v in ct.items()}

def tv(a,b):
    return sum(abs(a.get(x,F(0))-b.get(x,F(0))) for x in a.keys()|b.keys())/2

def main():
    # Reversible 64-cycle. Same macroentropy increase in both directions
    states=[i^(i>>1) for i in range(64)]
    assert len(set(states))==64
    assert all((states[i]^states[(i+1)%64]).bit_count()==1 for i in range(64))
    S=lambda a:log2(comb(6,a.bit_count()))
    assert isclose(sum(S(states[(i+1)%64])-S(states[i]) for i in range(64)),0,abs_tol=1e-11)
    assert isclose(S(states[1]),S(states[-1])) and isclose(S(states[1]),log2(6))
    # Reversible CNOT readout: prepared register vs. noisy register
    for p in [F(0),F(1,10),F(1,4),F(1,2)]:
        start={(x,m):F(1,2)*(p if m else 1-p) for x in (0,1) for m in (0,1)}
        end={(x,m^x):prob for (x,m),prob in start.items()}
        assert isclose(entropy(start),entropy(end),abs_tol=1e-12)
        assert isclose(mutual(end,(0,),(1,)),1-hb(p),abs_tol=1e-12)
    # Redundant clean copies give just 1 bit about the original event
    for n in range(1,6):
        d={(x,)+(x,)*n:F(1,2) for x in (0,1)}
        assert isclose(mutual(d,(0,),tuple(range(1,n+1))),1)
    # A register may predict a later correlated outcome, not a randomized one
    for q in [F(0),F(1,10),F(1,2)]:
        d={(x,x,x^flip):F(1,2)*(q if flip else 1-q) for x in (0,1) for flip in (0,1)}
        assert isclose(mutual(d,(1,),(2,)),1-hb(q),abs_tol=1e-12)
    # A deterministic, invertible phase cycle looks directional only at order >=4
    w=tuple(map(int,'001011'))
    distances=[tv(word_dist(w,k,+1),word_dist(w,k,-1)) for k in range(1,7)]
    assert distances==[F(0),F(0),F(0),F(2,3),F(1),F(1)]
    # All stationary binary cyclic words are reversal-symmetric through order 3
    for n in range(1,11):
        for word in product((0,1),repeat=n):
            assert all(tv(word_dist(word,k,+1),word_dist(word,k,-1))==0 for k in (1,2,3))
    # F(s)=s+1 is reversible as RFR=F^-1, but its scalar readout is not R-even
    FWD=lambda s:(s+1)%6
    REV=lambda s:(-s)%6
    assert all(REV(FWD(REV(s)))==(s-1)%6 for s in range(6))
    assert not any(all(w[s]==w[(k-s)%6] for s in range(6)) for k in range(6))
    print('PASS: 64-state reversible cycle; copying and noisy memory;')
    print(' redundant records, conditional prediction, 2046 stationary binary words;')
    print(' word-reversal TV for 001011, lengths 1-6:',[str(x) for x in distances])
if __name__=='__main__': main()
