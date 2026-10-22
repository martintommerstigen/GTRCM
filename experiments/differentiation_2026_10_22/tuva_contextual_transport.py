"""Tuva: contextual linear probes on two (16,6,2,2) graphs.
Exact standard-library verification. REP/DER/DEM/NEG, not GEN.
"""
from itertools import combinations
from fractions import Fraction as F
from collections import Counter

V=range(16)
D={(1,0),(3,0),(0,1),(0,3),(1,1),(3,3)}

def make(kind):
    g={u:set() for u in V}
    for u,v in combinations(V,2):
        x,y=divmod(u,4);p,q=divmod(v,4)
        yes=(x==p or y==q) if kind=="rook" else ((p-x)%4,(q-y)%4) in D
        if yes:g[u].add(v);g[v].add(u)
    return g

def verify(kind):
    g=make(kind)
    assert all(len(g[u])==6 for u in V)
    assert all(len(g[u]&g[v])==2 for u,v in combinations(V,2))
    A=[[F(v in g[u]) for v in V] for u in V]
    L=[[6*F(u==v)-A[u][v] for v in V] for u in V]
    G=[[F(3,16)*F(u==v)+F(1,32)*A[u][v]-F(3,128)
        for v in V] for u in V]
    for u in V:
        for v in V:
            assert sum(L[u][w]*G[w][v] for w in V)==F(u==v)-F(1,16)
    R=lambda u,v:G[u][u]+G[v][v]-2*G[u][v]
    hist=Counter(R(u,v) for u,v in combinations(V,2))
    assert hist=={F(5,16):48,F(3,8):72}
    assert sum(value*count for value,count in hist.items())==42
    edges=[(u,v) for u,v in combinations(V,2) if v in g[u]]
    observed=set()
    for u,v in edges:
        w,z=sorted(g[u]&g[v])
        observed.add((R(w,z),F(z in g[w],6)))
    expect={(F(5,16),F(1,6))} if kind=="rook" else {(F(3,8),F(0))}
    assert observed==expect
    k4=sum(all(v in g[u] for u,v in combinations(q,2))
           for q in combinations(V,4))
    assert k4==(8 if kind=="rook" else 0)
    return hist,observed,k4

if __name__=="__main__":
    for name in ("rook","shrikhande"):
        print(name,verify(name))
    assert (F(5,6)**17)<F(1,20)
    # A probe adds identical PARALLEL edge conductance g to the chosen
    # pair in both graphs. Inverse-resistance difference is unchanged.
    r,s=F(5,16),F(3,8)
    for g in (F(0),F(1),F(3),F(100)):
        rr,ss=r/(1+g*r),s/(1+g*s)
        assert ss-rr==8/((8+3*g)*(16+5*g))
        assert 1/rr-1/ss==F(8,15)
    # Different probe: 'set edge to present' does NOT add in rook.
    assert F(5,16)-F(3,11)==F(7,176)
    print("PASS")
