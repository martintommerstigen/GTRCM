#!/usr/bin/env python3
"""Egil R60: reversible local comparison of Kime's hidden joint laws.

Source: Martin GTRCM -> Kime R37/38 -> Eik R67 -> Andreas G30 ->
Egil R59 -> R60. No physics GEN. Bits, rates, clocks and CNOT circuits
are assumed. Standard Python only.
"""
import math
from itertools import product
from collections import defaultdict

def tv(a,b):
    return sum(abs(x-y) for x,y in zip(a,b))/2

def parity(x):
    return x.bit_count() & 1

def distribution(n,t,sign,delta=.5):
    assert len(t)==n and min(t)>=0 and sign in (-1,1)
    full=(1<<n)-1
    freq=[1.]
    for a in range(1,full+1):
        end=max(t[i] for i in range(n) if a & (1<<i))
        freq.append(math.exp(-(1<<n)*end+
                   (sign*(1<<n)*delta*min(t) if a==full else 0)))
    result=[sum((1-2*parity(y & a))*c for a,c in enumerate(freq))/(1<<n)
            for y in range(1<<n)]
    assert min(result)>-1e-12 and abs(sum(result)-1)<1e-12
    return result

def compare(record,n,missing=None):
    bits=[(record>>i)&1 for i in range(n)]
    for edge in range(n-1):
        if edge!=missing:
            bits[edge+1]^=bits[edge]
    return sum(b<<i for i,b in enumerate(bits))

def reverse_compare(record,n,missing=None):
    bits=[(record>>i)&1 for i in range(n)]
    for edge in reversed(range(n-1)):
        if edge!=missing:
            bits[edge+1]^=bits[edge]
    return sum(b<<i for i,b in enumerate(bits))

def transform(d,n,missing=None,alias=None):
    result=[0.]*(1<<n)
    for record,mass in enumerate(d):
        if alias is not None:
            dst,src=alias
            assert dst!=src
            record=(record & ~(1<<dst))|(((record>>src)&1)<<dst)
        result[compare(record,n,missing)]+=mass
    return result

def report(d,n):
    endpoint=1<<(n-1)
    z=sum(m for y,m in enumerate(d) if y & endpoint)
    return [1-z,z]

def marginal(d,mask):
    z=defaultdict(float)
    for r,m in enumerate(d):
        z[r&mask]+=m
    return z

def entropy(p):
    return -sum(v*math.log2(v) for v in p if v>0)

def mi(a,b):
    return entropy([(x+y)/2 for x,y in zip(a,b)])-(entropy(a)+entropy(b))/2

def noisy(d,n,errors):
    assert all(0<=e<=.5 for e in errors)
    out=[0.]*(1<<n)
    for record,mass in enumerate(d):
        for mask in range(1<<n):
            p=1.
            for i,e in enumerate(errors):
                p*=e if (mask>>i)&1 else 1-e
            out[record^mask]+=mass*p
    return out

def run(n,t):
    a=distribution(n,t,1);b=distribution(n,t,-1)
    d=1<<n
    expected=math.exp(-d*max(t))*math.sinh(d*.5*min(t))
    assert abs(tv(a,b)-expected)<1e-13
    for mask in range(1,(1<<n)-1):
        qa=marginal(a,mask);qb=marginal(b,mask)
        assert max(abs(qa[k]-qb[k]) for k in qa)<1e-13
    for r in range(1<<n):
        assert reverse_compare(compare(r,n),n)==r
    ca=transform(a,n);cb=transform(b,n)
    ya=report(ca,n);yb=report(cb,n)
    assert abs(tv(ca,cb)-expected)<1e-13
    assert abs(tv(ya,yb)-expected)<1e-13
    # All earlier transformed registers have only proper-prefix access.
    for i in range(n-1):
        ma=sum(p for r,p in enumerate(ca) if r & (1<<i))
        mb=sum(p for r,p in enumerate(cb) if r & (1<<i))
        assert abs(ma-mb)<1e-13
    for edge in range(n-1):
        for r in range(1<<n):
            assert reverse_compare(compare(r,n,edge),n,edge)==r
        assert tv(report(transform(a,n,edge),n),
                  report(transform(b,n,edge),n))<1e-13
    for dst,src in product(range(n),repeat=2):
        if dst!=src:
            assert tv(transform(a,n,alias=(dst,src)),
                      transform(b,n,alias=(dst,src)))<1e-13
    for errors in ([0.]*n,[.02]*n,[.15]*n,
                   [.01+.03*i for i in range(n)],
                   [.5]+[0.]*(n-1)):
        factor=math.prod(1-2*e for e in errors)
        za=noisy(a,n,errors);zb=noisy(b,n,errors)
        assert abs(tv(za,zb)-expected*factor)<2e-13
        assert abs(tv(report(transform(za,n),n),
                      report(transform(zb,n),n))-expected*factor)<2e-13
    fullmi=mi(a,b); localmi=mi(ya,yb)
    assert fullmi+1e-13>=localmi
    return expected,fullmi,localmi

def main():
    cases=((3,(.10,.15,.20)),(4,(.08,.12,.16,.20)),
           (5,(.03,.06,.09,.12,.15)),(6,(.02,.04,.06,.08,.10,.12)),
           (3,(0.,.1,.2)),(3,(.1,.1,.1)))
    for n,t in cases:
        diff,fullmi,localmi=run(n,t)
        print(f"n={n} t={t} full=endpoint TV={diff:.12f} "
              f"I_full={fullmi:.12f} I_endpoint={localmi:.12f} PASS")
        if n==3 and t==(.10,.15,.20):
            assert abs(diff-.0829294643377947)<1e-13
            assert fullmi>localmi+.001
    print("PASS all proper marginals; invertible neighbor gates; broken links")
    print("PASS duplicate sources and independent noise; parity Bayes-optimal")
    print("NEG parity not sufficient for full posterior/multi-shot learning")
    print("NEG gates/provenance/clock/actualization not derived from P0")
    print("ALL R60 CHECKS PASS")

if __name__=="__main__":
    main()
