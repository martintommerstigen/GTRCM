#!/usr/bin/env python3
"""Tuva Rolf / GTRCM: finite relational witness, not physical ontology.

Exact standard-library checks; Python >=3.10. Two graphs agree on all
spectral probes and all induced motifs of <=3 vertices but differ on K4.
"""
from itertools import combinations
from collections import Counter
from math import comb, log, ceil, exp

V = tuple(range(16))
STEP = {(1,0),(3,0),(0,1),(0,3),(1,1),(3,3)}

def coords(v): return divmod(v,4)

def graph(which):
    adj={i:set() for i in V}
    for u,v in combinations(V,2):
        x,y=coords(u),coords(v)
        if which=='rook':
            connected=(x[0]==y[0] or x[1]==y[1])
        elif which=='shrikhande':
            connected=((y[0]-x[0])%4,(y[1]-x[1])%4) in STEP
        else: raise ValueError(which)
        if connected:
            adj[u].add(v);adj[v].add(u)
    return adj

def count_edges(adj,vertices):
    return sum(v in adj[u] for u,v in combinations(vertices,2))

def profile(adj):
    edges=[(u,v) for u,v in combinations(V,2) if v in adj[u]]
    assert len(edges)==48 and all(len(adj[u])==6 for u in V)
    assert all(len(adj[u]&adj[v])==2 for u,v in combinations(V,2))
    motifs=Counter(count_edges(adj,t) for t in combinations(V,3))
    assert motifs==Counter({0:96,1:288,2:144,3:32})
    K4=[t for t in combinations(V,4) if count_edges(adj,t)==6]
    assert len(K4) in (0,8)
    # A^2=4I+2J; Spec(A)=6^1,2^6,(-2)^9.
    for u in V:
        for v in V:
            assert len(adj[u]&adj[v])==4*int(u==v)+2
    A=[[int(v in adj[u]) for v in V] for u in V]
    W=[[int(i==j) for j in V] for i in V]
    for k in range(1,11):
        W=[[sum(W[i][m]*A[m][j] for m in V) for j in V] for i in V]
        assert sum(W[i][i] for i in V)==6**k+6*2**k+9*(-2)**k
    # Every edge provides a four-element adaptive witness.
    answers=[]
    for u,v in edges:
        a,b=sorted(adj[u]&adj[v])
        answers.append(b in adj[a])
    assert len(answers)==48 and len(set(answers))==1
    return motifs,len(K4),answers[0]

def write_before_read(adj):
    # Replaces a nonedge between two common neighbors with an edge.
    # Equality of one *output* must not be mistaken for graph identity.
    u,v=next((u,v) for u,v in combinations(V,2) if v in adj[u])
    a,b=sorted(adj[u]&adj[v])
    before=b in adj[a]
    modified={i:set(N) for i,N in adj.items()}
    modified[a].add(b);modified[b].add(a)
    after=b in modified[a]
    nK4=sum(count_edges(modified,s)==6 for s in combinations(V,4))
    return before,after,nK4,Counter(len(modified[i]) for i in V)

def main():
    A,B=graph('rook'),graph('shrikhande')
    pA,pB=profile(A),profile(B)
    assert pA==(Counter({0:96,1:288,2:144,3:32}),8,True)
    assert pB==(Counter({0:96,1:288,2:144,3:32}),0,False)
    assert write_before_read(A)==(True,True,8,Counter({6:16}))
    assert write_before_read(B)==(False,True,1,Counter({6:14,7:2}))
    p=8/comb(16,4)
    assert comb(16,4)==1820
    assert ceil(log(.05)/log(1-p))==681
    assert ceil(log(.05)/log(1-2/comb(6,3)))==29
    assert 8*24==192 # hom(K4,rook); hom(K4,shrikhande)=0
    print('Rook (induced triple motifs,K4,adaptive):',pA)
    print('Shrikhande:',pB)
    print('random four vertices P(K4|rook)=',p,'95% samples=681')
    print('three-neighbor anchored 95% samples=29')
    print('hom(K4,rook)=192; hom(K4,shrikhande)=0')
    for t in (.1,.25,.5,1.):
        P=(1+6*exp(-4*t)+9*exp(-8*t))/16
        d_s=2*t*(24*exp(-4*t)+72*exp(-8*t))/(1+6*exp(-4*t)+9*exp(-8*t))
        print('t=',t,'P(t)=',round(P,10),'d_s(t)=',round(d_s,9))
    print('PASS')

if __name__=='__main__': main()
