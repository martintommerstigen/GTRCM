#!/usr/bin/env python3
"""Riss R11c: transition-invariant / gauge-loop duality on chosen graph regimes.

No ontological primitive graph is claimed. Boundary incidence is a supplied
representation, not a derivation of physical spacetime, SU(3), or actual law.
"""
from itertools import combinations
import random
import numpy as np
from sympy import Matrix

CHECKS=[]
def check(name,result):
    assert bool(result),name
    CHECKS.append(name)

def incidence(n,edges):
    b=Matrix.zeros(n,len(edges))
    for j,(u,v) in enumerate(edges):
        assert 0<=u<v<n
        b[u,j]=-1
        b[v,j]=1
    return b

def components(n,edges):
    parent=list(range(n))
    def find(x):
        while parent[x]!=x:
            parent[x]=parent[parent[x]]
            x=parent[x]
        return x
    for u,v in edges:
        ru,rv=find(u),find(v)
        parent[rv]=ru
    groups={}
    for x in range(n):groups.setdefault(find(x),set()).add(x)
    return sorted(groups.values(),key=lambda c:min(c))

def component_indicator(n,grp):
    return Matrix([int(i in grp) for i in range(n)])

def test_one(n,edges,tag):
    b=incidence(n,edges)
    k=len(components(n,edges))
    rank=b.rank()
    check(f"{tag} independent rank = n-components",rank==n-k)
    check(f"{tag} conservation dimension = components",len(b.T.nullspace())==k)
    check(f"{tag} loop dimension = edges-n+components",len(b.nullspace())==len(edges)-n+k)
    for grp in components(n,edges):
        w=component_indicator(n,grp)
        check(f"{tag} physical-transfer invariant component {min(grp)}",b.T*w==Matrix.zeros(len(edges),1))
    rng=np.random.default_rng(len(edges)*37+n)
    if len(edges):
        theta=rng.uniform(-2,2,size=len(edges))
        alpha=rng.uniform(-2,2,size=n)
        bb=np.array(b.tolist(),dtype=float)
        transformed=theta+bb.T@alpha
        for j,v in enumerate(b.nullspace()):
            c=np.array(v,dtype=float).flatten()
            check(f"{tag} gauge-invariant cycle {j}",abs(c@(transformed-theta))<1e-10)
            check(f"{tag} each cycle is closed {j}",b*v==Matrix.zeros(n,1))
    return k,rank,len(b.nullspace())

def reachable_states(n,edges):
    seen={0};queue=[0]
    while queue:
        x=queue.pop()
        for a,b in edges:
            y=x^(1<<a)^(1<<b)
            if y not in seen:
                seen.add(y);queue.append(y)
    return seen

def run():
    edges0=[(0,1),(1,2),(0,2),(3,4),(4,5),(3,5)]
    edges1=edges0+[(2,3)]
    edges2=edges1+[(1,4)]
    before=test_one(6,edges0,"two disconnected triangles")
    joined=test_one(6,edges1,"first bridging interaction")
    cyclic=test_one(6,edges2,"second bridging interaction")
    check("initial: two independent conserved component totals",before==(2,4,2))
    check("first bridge: one component total survives, no new loop",joined==(1,5,2))
    check("second bridge: one genuinely new closed-loop phase",cyclic==(1,5,3))
    check("initial reachable configurations from chosen zero",len(reachable_states(6,edges0))==16)
    check("after one bridge reachable configurations from zero",len(reachable_states(6,edges1))==32)
    check("after second bridge orbit remains 32",len(reachable_states(6,edges2))==32)
    c0=components(6,edges0)
    w0=component_indicator(6,c0[0]);w1=component_indicator(6,c0[1])
    B1=incidence(6,edges1)
    check("first bridge destroys each old conservation separately",B1.T*w0!=Matrix.zeros(len(edges1),1) and B1.T*w1!=Matrix.zeros(len(edges1),1))
    check("first bridge retains combined global conservation",B1.T*(w0+w1)==Matrix.zeros(len(edges1),1))
    B2=incidence(6,edges2)
    loops=B2.nullspace()
    check("new independent loop actually uses both bridges",any(v[-1]!=0 and v[-2]!=0 for v in loops))
    # Test duality across random undirected simple graphs on six represented points.
    universe=list(combinations(range(6),2))
    random.seed(6102026)
    seen=set()
    for j in range(175):
        sampled=tuple(edge for edge in universe if random.getrandbits(1))
        if sampled in seen: continue
        seen.add(sampled)
        test_one(6,list(sampled),f"random graph {j}")
    print("Initial independent components (k, rank, cycles):",before)
    print("One bridge (k, rank, cycles):",joined)
    print("Two bridges (k, rank, cycles):",cyclic)
    print("RISS R11c PASS",len(CHECKS),"exact and numerical assertions across",len(seen),"random undirected graph models")
    print("PHYSICS-MATH: charge invariants = left incidence kernel; closed gauge phases = right incidence kernel")
    print("OPEN: the physical event incidence structure and actual gauge dynamics are not generated from P0/P1a")

if __name__=="__main__":run()
