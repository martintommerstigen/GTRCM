#!/usr/bin/env python3
"""Tuva, 2026-10-23: deterministic/stochastic symmetries and Z2 cycle laws.
Tests are REP/DER/DEM/NEG, not fundamental GEN physics.
"""
from itertools import product,combinations
from collections import Counter
from fractions import Fraction as Q
B=(0,1)
PAIR=list(product(B,repeat=2))
THREE=list(product(B,repeat=3))

def pair_sym(z,s,g):
    a,b=z
    if s:a,b=b,a
    if g:a,b=a^1,b^1
    return a,b

def test_pair():
    actions=list(product(B,repeat=2))
    stabilizers={z:{g for g in actions if pair_sym(z,*g)==z} for z in PAIR}
    assert stabilizers[(0,0)]==stabilizers[(1,1)]=={(0,0),(1,0)}
    assert stabilizers[(0,1)]==stabilizers[(1,0)]=={(0,0),(1,1)}
    count=0
    for values in product(PAIR,repeat=4):
        f=dict(zip(PAIR,values))
        if all(f[pair_sym(z,*g)]==pair_sym(f[z],*g)
               for z in PAIR for g in actions):
            count+=1
            assert all(stabilizers[z]<=stabilizers[f[z]] for z in PAIR)
            assert all((z[0]^z[1])==(f[z][0]^f[z][1]) for z in PAIR)
    assert count==4
    for p in (Q(0),Q(1,5),Q(1,2),Q(1)):
        K={x:{y:(1-p)*int(x==y)+p/Q(4) for y in PAIR} for x in PAIR}
        for x,y,g in product(PAIR,PAIR,actions):
            assert K[pair_sym(x,*g)][pair_sym(y,*g)]==K[x][y]
        for x in PAIR:
            contrast=sum(prob*(-1)**(y[0]^y[1]) for y,prob in K[x].items())
            assert contrast==(1-p)*(-1)**(x[0]^x[1])
    return count

def gauge(z,u,v):
    a,b,phi=z
    return a^u,b^v,phi^u^v

def test_pair_with_link():
    actions=list(product(B,repeat=2))
    assert all(sum(gauge(z,*g)==z for g in actions)==1 for z in THREE)
    count=Counter()
    for out0,out1 in product(THREE,repeat=2):
        f={}
        for rep,out in (((0,0,0),out0),((0,0,1),out1)):
            for g in actions:
                z=gauge(rep,*g)
                assert z not in f
                f[z]=gauge(out,*g)
        assert all(f[gauge(z,*g)]==gauge(f[z],*g)
                   for z in THREE for g in actions)
        preserve=all((z[0]^z[1]^z[2])==(f[z][0]^f[z][1]^f[z][2])
                     for z in THREE)
        bijective=len(set(f.values()))==8
        count[preserve,bijective]+=1
    assert sum(count.values())==64
    assert sum(v for (p,b),v in count.items() if p)==16
    assert sum(v for (p,b),v in count.items() if b)==32
    return count

def connected(n,edges):
    seen={0}
    while True:
        nxt=seen|{v for u,v in edges if u in seen}|{u for u,v in edges if v in seen}
        if nxt==seen:return len(seen)==n
        seen=nxt

def delta(u,edges):return tuple(u[a]^u[b] for a,b in edges)
def parity(x,y):return sum(a*b for a,b in zip(x,y))%2

def cycles(n,edges):
    ans=[]
    for c in product(B,repeat=len(edges)):
        degree=[0]*n
        for v,(a,b) in zip(c,edges):
            if v:degree[a]^=1;degree[b]^=1
        if not any(degree):ans.append(c)
    return ans

def test_graph(label,n,edges):
    assert connected(n,edges)
    m=len(edges)
    all_phi=list(product(B,repeat=m))
    gauges={delta(u,edges) for u in product(B,repeat=n)}
    cs=cycles(n,edges)
    assert len(gauges)==2**(n-1) and len(cs)==2**(m-n+1)
    # Holonomies all conserved if and only if delta-phi is a cut.
    for change in all_phi:
        assert all(parity(change,c)==0 for c in cs)==(change in gauges)
    pure_orbits={tuple(parity(phi,c) for c in cs) for phi in all_phi}
    matter_orbits={tuple(phi[i]^delta(a,edges)[i] for i in range(m))
                   for a in product(B,repeat=n) for phi in all_phi}
    assert len(pure_orbits)==2**(m-n+1)
    assert len(matter_orbits)==2**m
    for i in range(m):
        edgeflip=tuple(int(i==j) for j in range(m))
        bridge=not connected(n,edges[:i]+edges[i+1:])
        assert any(parity(edgeflip,c) for c in cs)==(not bridge)
    return label,n,m,len(pure_orbits),len(matter_orbits)

def main():
    print('Two signals',test_pair())
    print('With link',test_pair_with_link())
    examples=[('chain',4,[(0,1),(1,2),(2,3)]),
              ('triangle',3,[(0,1),(1,2),(0,2)]),
              ('square',4,[(0,1),(1,2),(2,3),(0,3)]),
              ('square+diagonal',4,[(0,1),(1,2),(2,3),(0,3),(0,2)]),
              ('two_triangles',5,[(0,1),(1,2),(0,2),(2,3),(3,4),(2,4)])]
    for e in examples:print('Gauge orbits:',test_graph(*e))
    p=Q(1,10)
    for n in range(10):
        one=sum(p**sum(x)*(1-p)**(3-sum(x))*(-1)**sum(x)
                for x in product(B,repeat=3))
        assert one**n==(1-2*p)**(3*n)
    print('PASS')
if __name__=='__main__':main()
