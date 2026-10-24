#!/usr/bin/env python3
"""Reproduce the matched boundary/transport but opposite focusing witness.
Run in same folder as vilde_reversible_micro_2026.py; requires networkx.
Bound 8 is stipulated, not a derived natural constant.
"""
from vilde_reversible_micro_2026 import World,Event
import networkx as nx

def step_cap8(world):
    G=world.G
    edges=sorted((a,b) for a,b in G.edges()
                 if G.degree(a)<8 and G.degree(b)<8)
    if not edges:return None
    source,target=world.rng.choice(edges)
    if world.rng.randrange(2):source,target=target,source
    old=world.bits[target]
    candidates=[]
    neighbors=sorted(G[source])
    for i,a in enumerate(neighbors):
        for b in neighbors[i+1:]:
            if (not G.has_edge(a,b) and world.bits[a]!=world.bits[b]
                and G.degree(a)+int(a in (source,target))<8
                and G.degree(b)+int(b in (source,target))<8):
                candidates.append((a,b))
    chord=world.rng.choice(candidates) if candidates else None
    w=len(G)
    world.bits[target]=world.bits[source]
    world.bits[w]=old
    G.add_edges_from(((source,w),(target,w)))
    if chord:G.add_edge(*chord)
    ev=Event(source,target,w,None,chord,old)
    world.log.append(ev)
    assert max(dict(G.degree()).values())<=8
    return ev

def focusing_and_boundary(world,root,u,v):
    G=world.G
    B=set(nx.single_source_shortest_path_length(G,root,cutoff=1))
    outside=set(G)-B
    eligible=set(frozenset((a,b)) for a,b in G.edges()
                 if G.degree(a)<8 and G.degree(b)<8)
    M=len(eligible)
    cut=sum((a in B)!=(b in B) for a,b in G.edges())
    b=sum(frozenset((u,z)) in eligible for z in G[u] if z in outside)
    assert u in B and v in outside and frozenset((u,v)) in eligible
    ex_u=sum(frozenset((u,z)) in eligible and z!=v and not G.has_edge(z,v)
             for z in G[u])
    ex_v=sum(frozenset((v,z)) in eligible and z!=u and not G.has_edge(z,u)
             for z in G[v])
    F=(2-ex_u-ex_v)/(2*M)
    return M,cut,b,F,ex_u,ex_v

if __name__=="__main__":
    witnesses=[(0,32,64,1),(8,72,23,-3)]
    for seed,u,v,numer in witnesses:
        world=World(20261024+1009*seed)
        while len(world.G)<80:
            assert step_cap8(world) is not None
        M,cut,b,F,exu,exv=focusing_and_boundary(world,75,u,v)
        assert (M,cut,b)==(71,5,1)
        assert abs(F-numer/142)<1e-12
        print('seed',seed,'M,cut,b',(M,cut,b),'F',F,
              'exclusive_neighbors',(exu,exv))
    print('PASS: identical coarse flux, opposite sign of genealogical focusing')
