#!/usr/bin/env python3
"""Egil R63: exhaustive optimal one-bit physical-response selector.

Provenance: Martin GTRCM -> Kime R37/R38 -> Egil R59-R62 -> R63.
Chosen n-bit CTMC law, times, binary observation and cost are REP.
Optimal probe does NOT select the actual natural law, Born, GR or JA.
Standard Python only.
"""
from itertools import product
from math import comb,exp

def parity(x):
    return x.bit_count()&1

def binary_rule(code,a,b):
    return (code>>(2*a+b))&1

def associative(code):
    return all(binary_rule(code,binary_rule(code,a,b),c)==
               binary_rule(code,a,binary_rule(code,b,c))
               for a,b,c in product((0,1),repeat=3))

def commutative(code):
    return all(binary_rule(code,a,b)==binary_rule(code,b,a)
               for a,b in product((0,1),repeat=2))

def cancellative(code):
    # Each of two original sources is recoverable from output and the other.
    return all(binary_rule(code,0,b)!=binary_rule(code,1,b)
               for b in (0,1)) and all(
               binary_rule(code,a,0)!=binary_rule(code,a,1)
               for a in (0,1))

def all_bracketings(code,data):
    if len(data)==1:
        return {data[0]}
    found=set()
    for k in range(1,len(data)):
        for a in all_bracketings(code,data[:k]):
            for b in all_bracketings(code,data[k:]):
                found.add(binary_rule(code,a,b))
    return found

def coefficient(n,t):
    size=1<<n
    cp=exp(-size*max(t)+size*.5*min(t))
    cm=exp(-size*max(t)-size*.5*min(t))
    assert cp>cm
    return (cp-cm)/size

def exhaustive_binary_probes(n,t):
    # For Kime +/- R59 laws, P+(y)-P-(y) is pure full-parity Fourier
    # character with coefficient d: no other Walsh directions differ.
    size=1<<n
    d=coefficient(n,t)
    signs=[1-2*parity(y) for y in range(size)]
    hist={}
    best=0.
    optimal=[]
    for function in range(1<<size):
        signed=sum(signs[y] for y in range(size) if function&(1<<y))
        hist[signed]=hist.get(signed,0)+1
        tv=abs(d*signed)
        if tv>best+1e-14:
            best=tv
            optimal=[function]
        elif abs(tv-best)<1e-14:
            optimal.append(function)
    half=size//2
    assert hist[0]==comb(size,half)
    assert len(optimal)==2
    assert abs(best-d*half)<1e-14
    parity_even=sum(1<<y for y in range(size) if not parity(y))
    parity_odd=sum(1<<y for y in range(size) if parity(y))
    assert set(optimal)=={parity_even,parity_odd}
    # Direct counting identity from Vandermonde:
    for k in range(-half,half+1):
        assert hist[k]==comb(size,half+k),(n,k,hist.get(k))
    assert sum(hist.values())==(1<<size)
    return best,hist[0],len(optimal)

def binary_contact_audit():
    ca=[];recoverable=[]
    for code in range(16):
        if associative(code) and commutative(code):
            ca.append(code)
        if cancellative(code):
            recoverable.append(code)
            assert associative(code) and commutative(code)
    assert ca==[0,6,8,9,14,15]
    assert recoverable==[6,9]
    for code in recoverable:
        for n in range(2,7):
            for bits in product((0,1),repeat=n):
                actual=all_bracketings(code,bits)
                expected=(sum(bits)+((n-1) if code==9 else 0))%2
                assert actual=={expected}
    assert all_bracketings(7,(0,0,1))=={0,1}
    return ca,recoverable

def main():
    for n,t in ((3,(.1,.15,.2)),(4,(.08,.12,.16,.20))):
        contrast,blind,best=exhaustive_binary_probes(n,t)
        print(f"n={n}: {2**(2**n)} one-bit probes, "
              f"blind={blind}, uniquely optimal={best}, "
              f"TV={contrast:.12f} PASS")
    ca,recoverable=binary_contact_audit()
    print("Associative and commutative truth tables:",ca)
    print("Cancellative and order-independent truth tables:",recoverable)
    print("PASS XOR/XNOR only; label-related binary group laws")
    print("NEG learned optimum for prepared hypotheses is not a JA selector")
    print("NEG one-bit answer can discard history and future learning value")
    print("ALL R63 CHECKS PASS")

if __name__=="__main__":
    main()
