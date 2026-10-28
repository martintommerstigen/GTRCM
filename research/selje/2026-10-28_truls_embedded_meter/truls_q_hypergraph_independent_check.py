#!/usr/bin/env python3
"""Finite operational Markov quotient for q-clique copy-birth at K=2q.
Computes EXACT rational reachability of immortal twin-front under:
U: uniform rate per eligible q-clique;
P: equally weighted physically distinguishable free-port q-tuples.
The grammar and port assumptions are REP, not GTRCM-GEN.
Pure Python standard library; q up to 6 verified (q6 ~25s).
"""
from collections import deque,Counter
from fractions import Fraction
from functools import lru_cache
from itertools import combinations,permutations,product
import sys,time
q=int(sys.argv[1]) if len(sys.argv)>1 else 4
K=2*q
@lru_cache(None)
def canonical_raw(D,Edges):
    d=list(D);ed=tuple(Edges)
    used=sorted({v for e in ed for v in e})
    if not used:return ((),())
    ix={v:i for i,v in enumerate(used)}
    vals=[d[v] for v in used]
    E=tuple(sorted(tuple(sorted(ix[v] for v in e)) for e in ed))
    n=len(vals);m=len(E)
    incidence=[[] for _ in range(n)]
    for i,e in enumerate(E):
        for v in e:incidence[v].append(i)
    c=[sorted(set(vals)).index(v) for v in vals];h=[0]*m
    for _ in range(n+m+2):
        hsign=[tuple(sorted(c[v] for v in e)) for e in E]
        ranks_h=sorted(set(hsign));hh=[ranks_h.index(x) for x in hsign]
        vsign=[(vals[v],c[v],tuple(sorted(hh[j] for j in incidence[v]))) for v in range(n)]
        ranks_v=sorted(set(vsign));cc=[ranks_v.index(x) for x in vsign]
        if cc==c and hh==h:break
        c=cc;h=hh
    else:raise RuntimeError('WL color refinement failed')
    blocks=[[v for v in range(n) if c[v]==color] for color in sorted(set(c))]
    newblocks=[];offset=0
    for b in blocks:
        newblocks.append(list(range(offset,offset+len(b))));offset+=len(b)
    best=None
    for p in product(*(permutations(block) for block in blocks)):
        phi={old:new for b,nw in zip(p,newblocks) for old,new in zip(b,nw)}
        ee=tuple(sorted(tuple(sorted(phi[v] for v in e)) for e in E))
        if best is None or ee<best:best=ee
    return tuple(vals[block[0]] for block in blocks for _ in block),best
def canon(d,E):
    return canonical_raw(tuple(d),tuple(sorted(tuple(sorted(e)) for e in E)))
def child(S,e):
    deg,edges=S
    d=list(deg)
    for v in e:d[v]+=1
    new=len(d);d.append(q)
    saturated={v for v in e if d[v]>=K}
    E={x for x in edges if not set(x)&saturated}
    for skipped in e:
        parents=set(e)-{skipped}
        if not parents&saturated:E.add(tuple(sorted(parents|{new})))
    return canon(d,E)
def twin(S):
    d,E=S
    return len(E)==2 and set(E[0]).isdisjoint(E[1]) and all(
        sorted(d[v] for v in e)==list(range(q,2*q)) for e in E)
def main():
    start=canon([q]*(q+1),combinations(range(q+1),q))
    reached={start};Q=deque([start]);uniform={};ports={};t0=time.time()
    while Q:
        S=Q.popleft();T=Counter();P=Counter()
        for e in S[1]:
            N=child(S,e)
            T[N]+=1
            w=1
            for v in e:w*=K-S[0][v]
            P[N]+=w
            if N not in reached:reached.add(N);Q.append(N)
        uniform[S]=T;ports[S]=P
    def hitting(micro):
        stack=set();memo={}
        def recur(S):
            if not S[1]:return Fraction(0)
            if twin(S):return Fraction(1)
            if S in memo:return memo[S]
            if S in stack:raise AssertionError('nonterminal cycle')
            stack.add(S)
            chosen=micro[S];Z=sum(chosen.values())
            value=sum(Fraction(weight,Z)*recur(S2) for S2,weight in chosen.items())
            stack.remove(S);memo[S]=value
            return value
        return recur(start)
    u=hitting(uniform);p=hitting(ports)
    assert sum(not S[1] for S in reached)==1
    assert sum(twin(S) for S in reached)==1
    print('PASS',q,'K',K,'states',len(reached),'frozen',1,'twin',1,
          'uniform',str(u),float(u),'port',str(p),float(p),
          'seconds',round(time.time()-t0,4))
if __name__=='__main__':main()
