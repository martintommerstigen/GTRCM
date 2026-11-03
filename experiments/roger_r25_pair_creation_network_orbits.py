#!/usr/bin/env python3
"""Roger R25: compare the network reachability of all eight Eik C1-C6 gates.

Six allow pair changes while preserving Z2; two obey C7 and N-integer
conservation. Exhaustively classify their full vertex+mediator orbits on
multiple finite connected graphs, including 5-vertex cases.
This tests whether the weaker parity is operationally sufficient to
classify reachability under the same local graph contact architecture.
"""
from itertools import product,permutations,combinations
from collections import Counter,defaultdict
import json

X=tuple(product((0,1),repeat=3))
IDX={x:i for i,x in enumerate(X)}
def S(x):a,b,m=x;return b,a,m
def C(x):a,b,m=x;return 1-a,1-b,m
def M(x):a,b,m=x;return a,b,1-m
def eq(f,g):return all(f[IDX[g(x)]]==g(f[IDX[x]]) for x in X)
def inverse(f):
    out=[None]*8
    for x,y in zip(X,f):out[IDX[y]]=x
    return tuple(out)
def depends(f):
    for out in range(3):
        for inp in range(3):
            if not any(f[IDX[x]][out]!=f[IDX[tuple(v^(j==inp) for j,v in enumerate(x))]][out] for x in X):
                return False
    return True
def chosen():
    out=[]
    for f in permutations(X):
        if not eq(f,S) or not eq(f,C) or not depends(f):continue
        if f==inverse(f):continue
        fi=inverse(f)
        if any(M(f[IDX[M(x)]])!=fi[IDX[x]] for x in X):continue
        out.append(f)
    assert len(out)==8
    return out
def N_local(f):
    return all(sum(x[:2])==sum(y[:2]) for x,y in zip(X,f))
def C7(f):
    return all(f[IDX[x]]==x for x in X if x[0]==x[1])
def F_global(s,V,edges,k,f):
    i,j=edges[k]
    bits=((s>>i)&1,(s>>j)&1,(s>>(V+k))&1)
    final=f[IDX[bits]]
    for loc,new in zip((i,j,V+k),final):
        if ((s>>loc)&1)!=new:s^=1<<loc
    return s
def orbit_audit(V,edges,f):
    E=len(edges);visited=set();hist=Counter();by_parity=defaultdict(list)
    for s in range(1<<(V+E)):
        if s in visited:continue
        todo=[s];orbit={s}
        for x in todo:
            for k in range(E):
                y=F_global(x,V,edges,k,f)
                if y not in orbit:orbit.add(y);todo.append(y)
        assert not(orbit&visited);visited|=orbit
        charges={sum((x>>i)&1 for i in range(V)) for x in orbit}
        assert len({n%2 for n in charges})==1
        parity=next(iter(charges))%2
        hist[tuple(sorted(charges))]+=1
        by_parity[parity].append(len(orbit))
    assert len(visited)==1<<(V+E)
    return {
       "num_orbits":sum(hist.values()),
       "parity0_orbit_sizes":sorted(by_parity[0],reverse=True)[:6],
       "parity1_orbit_sizes":sorted(by_parity[1],reverse=True)[:6],
       "orbit_charge_sets":{",".join(map(str,key)):v for key,v in hist.items()}
    }
def main():
    gates=chosen()
    assert sum(N_local(g) for g in gates)==2
    assert all(N_local(g)==C7(g) for g in gates)
    graphs={
      "edge2":(2,((0,1),)),
      "path3":(3,((0,1),(1,2))),
      "triangle":(3,((0,1),(1,2),(0,2))),
      "path4":(4,((0,1),(1,2),(2,3))),
      "cycle4":(4,((0,1),(1,2),(2,3),(3,0))),
      "path5":(5,((0,1),(1,2),(2,3),(3,4))),
      "cycle5":(5,((0,1),(1,2),(2,3),(3,4),(4,0)))
    }
    summary=[]
    for ix,g in enumerate(gates):
        entry={"rule":ix,"integer_N_conserved":N_local(g),
               "equal_sector_changes":[
                   {"from":x,"to":y}
                   for x,y in zip(X,g) if x[0]==x[1] and x!=y],
               "cases":{key:orbit_audit(*args,g) for key,args in graphs.items()}}
        summary.append(entry)
    # We can now distinguish laws by genuine network orbit invariants.
    print(json.dumps({"status":"REP/conditional DER/DEM/NEG",
       "all_8_C1_C6_candidate_laws":summary},indent=2,ensure_ascii=False))
    print("R25 ALL NETWORK EVENT GRAMMAR ORBITS PASS")
if __name__=="__main__":main()
