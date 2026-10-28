#!/usr/bin/env python3
"""Exact eligible-edge cross-cut and internally competing signal/renewal race.
Conditional q-clique representation; not GTRCM physical GEN.
Original birth: Vilde; q-critical Truls; q-path + observer: Inger Lise.
"""
from fractions import Fraction
from math import factorial
from collections import deque
def graph(q,k):
    n=2*q+2+k
    G=[set() for _ in range(n)]
    for v in range(n):
        for u in range(max(0,v-q),v):
            G[v].add(u);G[u].add(v)
    return G
def inspect(q,k):
    G=graph(q,k);K=2*q; tip=q-1
    left=[v for v in range(q) if len(G[v])<K]
    right=[v for v in range(len(G)-q,len(G)) if len(G[v])<K]
    eligible=[(u,v) for u in left for v in right if v in G[u]]
    sender=[v for v in right if v in G[tip]]
    active={i for i in range(len(G)) if len(G[i])<K}
    seen={tip};todo=deque([tip])
    while todo:
        u=todo.popleft()
        for v in G[u]&active:
            if v not in seen:
                seen.add(v);todo.append(v)
    return len(sender),len(eligible),any(v in seen for v in right)
def contact(q,lam,nu):
    lam=Fraction(lam);nu=Fraction(nu);fail=Fraction(1)
    for m in range(q-2,0,-1):
        fail*=lam/(lam+nu*m)
    return 1-fail
def main():
    for q in range(2,15):
        for k in range(q+4):
            m,c,connected=inspect(q,k)
            h=max(0,q-k-2)
            assert m==h and c==h*(h+1)//2
            assert connected==(h>0)
        uniform=contact(q,1,1)
        ports=contact(q,factorial(q),1)
        shared=contact(q,factorial(q),factorial(q))
        assert shared==uniform
        assert uniform==1-Fraction(1,factorial(q-1))
        print("PASS q",q,"uniform",uniform,"port",ports,"shared",shared)
    print("PASS: q=2..14 exact eligible-cut, connectivity, signal race")
if __name__=="__main__":main()
