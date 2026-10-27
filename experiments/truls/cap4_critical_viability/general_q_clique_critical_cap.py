#!/usr/bin/env python3
"""General q-clique copy-birth: critical K=2q and constructive immortal two-front.
Credits Vilde Rolf for original q=2 copy-birth grammar; q-general is a chosen REP.
Every q is an inserted arity, not a claim that GTRCM generates dimensionality.
"""
import random
def cliques(G,q,K):
    active={i for i,n in enumerate(G) if len(n)<K}
    result=[]
    def search(prefix,remaining):
        if len(prefix)==q:
            result.append(tuple(prefix));return
        for v in sorted(remaining):
            search(prefix+[v],{w for w in remaining if w>v and w in G[v]})
    for i in sorted(active):
        search([i],{v for v in G[i] if v>i and v in active})
    return result
def initial(q):
    return [set(range(q+1))-{i} for i in range(q+1)]
def add(G,clique):
    new=len(G);G.append(set(clique))
    for v in clique:G[v].add(new)
def witness(q):
    G=initial(q);window=list(range(q))
    before=[]
    for _ in range(q+1):
        E=cliques(G,q,2*q)
        assert tuple(window) in E
        before.append(len(E))
        new=len(G);add(G,window)
        window=window[1:]+[new]
    return G,before
def cert(G,q):
    C=cliques(G,q,2*q)
    assert len(C)==2 and set(C[0]).isdisjoint(C[1]),(q,len(G),C)
    for e in C:assert sorted(len(G[v]) for v in e)==list(range(q,2*q))
    return C
def verify(q,depth):
    G,counts=witness(q)
    assert counts==[q+1+q*j for j in range(q)]+[q+1]
    cert(G,q)
    now=[G]
    for _ in range(depth):
        following=[]
        for graph in now:
            for c in cert(graph,q):
                next_G=[set(x) for x in graph]
                add(next_G,c);cert(next_G,q)
                following.append(next_G)
        now=following
    print('PASS witness',q,'K',2*q,'births',q+1,'fronts',2,'rounds',depth,'histories',len(now),'M-before',counts)
def sample(q,seed,maxn=120):
    G=initial(q);K=2*q;R=random.Random(seed)
    while len(G)<maxn:
        n=len(G)
        assert sum(K-len(nb) for nb in G)==q*(q+1)
        assert sum(len(nb) for nb in G)==2*q*n-q*(q+1)
        assert sum(len(nb)<K for nb in G)<=q*(q+1)
        C=cliques(G,q,K)
        if not C:return False
        add(G,R.choice(C))
    return True
if __name__=='__main__':
    for q in range(2,9):verify(q,8 if q<=5 else 4)
    for q in (2,3,4):
        hits=sum(sample(q,seed) for seed in range(200))
        print('SAMPLING q',q,'K',2*q,'alive@120',hits,'of',200)
    print('PASS q-clique arity/capacity bounds and constructive two-front renewal')
