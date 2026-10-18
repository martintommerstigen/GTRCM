#!/usr/bin/env python3
"""Kaja Rolf: P14. Compact independent reproduction; standard library only."""
from itertools import combinations
from math import comb
from collections import Counter
from fractions import Fraction

def components(n,edges):
    unseen=set(range(n)); result=[]
    while unseen:
        start=min(unseen); stack=[start]; unseen.remove(start); group={start}
        while stack:
            i=stack.pop()
            for a,b in edges:
                j=b if i==a else a if i==b else None
                if j in unseen:
                    unseen.remove(j);stack.append(j);group.add(j)
        result.append(group)
    return result

def rank(vectors):
    basis={}
    for v in vectors:
        while v:
            i=v.bit_length()-1
            if i not in basis: basis[i]=v;break
            v^=basis[i]
    return len(basis)

def orbits(n,edges,conditional=False,singles=()):
    seen=set(); groups=[]
    for start in range(1<<n):
        if start in seen:continue
        comp=set([start]);todo=[start];seen.add(start)
        while todo:
            x=todo.pop()
            for a,b in edges:
                if conditional and ((x>>a)&1)==((x>>b)&1):continue
                y=x^(1<<a)^(1<<b)
                if y not in seen:seen.add(y);comp.add(y);todo.append(y)
            for i in singles:
                y=x^(1<<i)
                if y not in seen:seen.add(y);comp.add(y);todo.append(y)
        groups.append(comp)
    return groups

def exact_graphs():
    counters={}
    for n in range(1,6):
        possible=list(combinations(range(n),2));counts=Counter()
        for mask in range(1<<len(possible)):
            edges=[e for i,e in enumerate(possible) if mask>>i&1]
            c=len(components(n,edges))
            r=rank([(1<<a)^(1<<b) for a,b in edges])
            o=orbits(n,edges)
            assert r==n-c
            assert len(o)==2**c
            assert all(len(s)==2**r for s in o)
            counts[c]+=1
        counters[n]=dict(sorted(counts.items()))
    return counters

def main():
    dist=exact_graphs()
    assert dist[5]=={1:728,2:230,3:55,4:10,5:1}
    edges=[(0,1),(1,2),(3,4),(4,5)]
    assert len(orbits(6,edges))==4
    assert len(orbits(6,edges+[(2,3)]))==2
    assert len(orbits(6,edges+[(0,2)]))==4
    assert len(orbits(6,edges,singles=[2]))==2
    assert len(orbits(6,edges,singles=[2,5]))==1
    swaps=orbits(6,edges,conditional=True)
    assert len(swaps)==16
    assert sorted(map(len,swaps))==sorted(comb(3,a)*comb(3,b) for a in range(4) for b in range(4))
    assert len(orbits(6,edges+[(2,3)],conditional=True))==7
    frozen=[x for x in range(64) if all(((x>>a)&1)==((x>>b)&1) for a,b in edges)]
    assert len(frozen)==4
    x=1; a=3; b=6
    assert (x^a)^b==(x^b)^a and x^a!=x^b
    # A local bit moved to a measured register changes the sample's parity;
    # the extended system's parity remains exactly conserved.
    sample, apparatus=1,0
    sample2,apparatus2=sample^1,apparatus^1
    assert (sample.bit_count()&1)!=(sample2.bit_count()&1)
    assert ((sample.bit_count()+apparatus)&1)==((sample2.bit_count()+apparatus2)&1)
    eps=Fraction(1,1000)
    for n in (0,1,10,100,1000):
        p=(1+(1-2*eps)**n)/2
        if n<=100:
            assert p==sum(comb(n,k)*eps**k*(1-eps)**(n-k) for k in range(0,n+1,2))
        print("events",n,"P_same",float(p))
    print("Graph distributions:",dist)
    print("PASS: rank, exact reachability, enabledness, boundaries and robustness")

if __name__=="__main__":main()
