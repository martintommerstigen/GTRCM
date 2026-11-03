#!/usr/bin/env python3
"""Roger R28: reversible degree-preserving physical REWIRING changes global H-law orbits.

Physical world: 6 vertex bits, 9 live-edge mediator bits and an adjacency
topology encoding t.  The two topologies are *both* connected 3-regular simple
graphs with 9 live edges: K3,3 (bipartite) and a 2-switch of K3,3 with
triangles.  No extra edge or mediator is allocated in a rewrite: the old two
live bonds are displaced to two new vertex pairs, carrying their mediators.

H is Eik/ Roger R26 reversible local gate.  Each H event runs on an existing
physical edge.  An optional reversible four-vertex rewiring event permutes
two live bonds. Full 65,536-state reachability is exhausted for several rules,
including a fake topology-label negative control.

Status: GTRCM REP/conditional DER/DEM/NEG, NOT generated physical microphysics.
"""
from collections import deque,Counter
import json

V=6
OLD_PAIRS=((0,3),(1,4))
NEW_PAIRS=((0,1),(3,4))
BIP_COMPLETE=tuple((a,b) for a in (0,1,2) for b in (3,4,5))
COMMON=tuple(x for x in BIP_COMPLETE if x not in OLD_PAIRS)
assert len(COMMON)==7
GRAPHS=(OLD_PAIRS+COMMON,NEW_PAIRS+COMMON)
E=9
T_BIT=1<<(V+E)
WORLD=1<<(V+E+1)
NODEMASK=(1<<V)-1

def edge_list(s,real_rewire=True):
    topology=bool(s&T_BIT) if real_rewire else False
    return GRAPHS[topology]

def degrees(edges):
    deg=[0]*V
    for a,b in edges:
        assert a!=b
        deg[a]+=1;deg[b]+=1
    return tuple(deg)

def is_connected(edges):
    nbr={i:set() for i in range(V)}
    for a,b in edges:nbr[a].add(b);nbr[b].add(a)
    seen={0};todo=[0]
    for i in todo:
        for j in nbr[i]:
            if j not in seen:seen.add(j);todo.append(j)
    return len(seen)==V

def is_bipartite(edges):
    nbr={i:set() for i in range(V)}
    for a,b in edges:nbr[a].add(b);nbr[b].add(a)
    colors={}
    for start in range(V):
        if start in colors:continue
        colors[start]=0;todo=[start]
        for a in todo:
            for b in nbr[a]:
                if b not in colors:colors[b]=1-colors[a];todo.append(b)
                elif colors[b]==colors[a]:return False
    return True

def triangles(edges):
    lookup=set(edges)
    return sum(all(tuple(sorted(pair)) in lookup for pair in
            ((a,b),(b,c),(a,c))) for a in range(V) for b in range(a+1,V)
            for c in range(b+1,V))

def H(s,k,real_rewire=True):
    a,b=edge_list(s,real_rewire)[k]
    aa=(s>>a)&1;bb=(s>>b)&1; m=(s>>(V+k))&1
    d=1^aa^bb
    if d:
        if m:s^=(1<<a)|(1<<b)
        s^=1<<(V+k)
    return s

def trigger(s,mode):
    a=lambda i:(s>>i)&1
    if mode=="frozen":return False
    if mode=="free":return True
    if mode=="equal01":return a(0)==a(1)
    if mode=="different01":return a(0)!=a(1)
    if mode=="equal03":return a(0)==a(3)
    if mode=="xor_witness":return bool(a(0)^a(1)^((s>>V)&1))
    raise ValueError(mode)

def transitions(s,mode,real_rewire=True):
    for k in range(E):yield H(s,k,real_rewire)
    if trigger(s,mode):yield s^T_BIT

def orbit_audit(mode,real_rewire=True):
    visited=bytearray(WORLD);orbit_sizes=[];parity_counts=Counter()
    representatives=[];cross_topology=0
    for seed in range(WORLD):
        if visited[seed]:continue
        parity=(seed&NODEMASK).bit_count()%2
        visited[seed]=1
        todo=deque([seed])
        size=0;topmask=0
        while todo:
            s=todo.popleft();size+=1
            assert (s&NODEMASK).bit_count()%2==parity
            topmask|=1 if not (s&T_BIT) else 2
            for nxt in transitions(s,mode,real_rewire):
                if not visited[nxt]:
                    visited[nxt]=1
                    todo.append(nxt)
        orbit_sizes.append(size)
        parity_counts[parity]+=1
        if topmask==3:cross_topology+=1
        if len(representatives)<8:
            representatives.append({"seed":seed,"size":size,"both_topologies":topmask==3})
    assert sum(orbit_sizes)==WORLD and all(visited)
    return {
        "orbits":len(orbit_sizes),
        "largest_orbits":sorted(orbit_sizes,reverse=True)[:5],
        "singleton_orbits":orbit_sizes.count(1),
        "parity_orbits":dict(parity_counts),
        "orbits_spanning_both_topologies":cross_topology,
        "examples":representatives[:3]
    }

def local_checks():
    assert degrees(GRAPHS[0])==degrees(GRAPHS[1])==(3,)*6
    assert is_connected(GRAPHS[0]) and is_connected(GRAPHS[1])
    assert is_bipartite(GRAPHS[0]) and not is_bipartite(GRAPHS[1])
    assert triangles(GRAPHS[0])==0 and triangles(GRAPHS[1])==2
    assert len(set(GRAPHS[0])^set(GRAPHS[1]))==4
    assert set(GRAPHS[0])^set(GRAPHS[1])==set(OLD_PAIRS+NEW_PAIRS)
    # Every exact H step and its inverse remain possible on the same topology.
    for typ in (0,1):
        for s0 in range(1<<(V+E)):
            s=s0 | (typ*T_BIT)
            for k in range(E):
                x=s
                for _ in range(4):x=H(x,k)
                assert x==s
                # Rewire does not mutate the vertex/memory registers.
            x=s^T_BIT
            assert (x^T_BIT)==s
            assert (x&(T_BIT-1))==(s&(T_BIT-1))

def main():
    local_checks()
    cases={}
    for mode in ("frozen","free","equal01","different01","equal03","xor_witness"):
        cases[mode]=orbit_audit(mode,True)
    cases["fake_rewire_label_only"]=orbit_audit("free",False)
    assert cases["frozen"]["orbits"]==1031
    assert cases["free"]["orbits"]==2
    assert cases["free"]["largest_orbits"]==[WORLD//2,WORLD//2]
    assert cases["fake_rewire_label_only"]["orbits"]==1029
    assert cases["equal01"]["orbits"]>=2
    assert cases["different01"]["orbits"]>=2

    print(json.dumps({
        "status":"REP/conditional DER/DEM/NEG; finite 2-switch, no actual GEN",
        "full_states":WORLD,
        "n_vertices":V,"n_live_edges":E,
        "degree_sequence":list(degrees(GRAPHS[0])),
        "old_bipartite":True,"new_nonbipartite":True,
        "triangles_old_new":[triangles(GRAPHS[0]),triangles(GRAPHS[1])],
        "rewire_four_vertex_two_edge_switch":{"removed":OLD_PAIRS,
            "added":NEW_PAIRS},
        "same_edge_mediator_capacity_before_after":True,
        "every_local_H_is_reversible_order4":True,
        "full_orbit_audits":cases,
        "interpretation":"If a physically actual degree-preserving rewiring event connects a bipartite 3-regular world to a connected odd-cycle 3-regular world, the existing local H gate can mix all full states per global parity. Merely changing a non-operative topology label fails.",
        "not_generated":"who triggers rewiring; occurrence clock; contact energy; real nodes; spontaneous topology selection; QM/GR"
    },indent=2,ensure_ascii=False))
    print("R28 FULL PHYSICAL REWIRE AUDIT PASS")

if __name__=="__main__":main()
