#!/usr/bin/env python3
"""Roger R31 — minimal connected degree-preserving topology change that changes
the H-gate's global conservation regime, plus whole-world reachability.

Enumerate EVERY simple labeled graph on up to 5 vertices.  For V<=4 no
degree sequence has both a connected bipartite and a connected nonbipartite
realization; V=5 admits a two-live-edge 2-switch that does so.  The simplest
explicit 5-node world has 5 node registers + 5 live mediator registers +
one topology representation, 2048 full states.  No mediator capacity change.

H is Eik F conjugated by a one-participant complement (Roger R26).
"""
from itertools import combinations
from collections import defaultdict,deque,Counter
import json

OLD=((0,4),(1,3))
NEW=((0,1),(3,4))
SHARED=((0,2),(0,3),(1,2))
GRAPHS=(OLD+SHARED,NEW+SHARED)
V=5;E=5
LIMIT=1<<(V+E)
T_BIT=LIMIT
NODEMASK=(1<<V)-1
COMMON=(0,3)

def properties(V,edge_list):
    deg=[0]*V
    nbr=[[] for _ in range(V)]
    for i,j in edge_list:
        deg[i]+=1;deg[j]+=1
        nbr[i].append(j);nbr[j].append(i)
    col={};connected=True;bip=True
    for root in range(V):
        if root in col:continue
        if col:connected=False
        col[root]=0
        todo=[root]
        for i in todo:
            for j in nbr[i]:
                if j not in col:col[j]=1-col[i];todo.append(j)
                elif col[i]==col[j]:bip=False
    return tuple(deg),connected,bip

def minimality_audit():
    result=[]
    for n in range(1,6):
        possible=tuple(combinations(range(n),2))
        witness=None
        by_degree=defaultdict(lambda:{"bip":None,"odd":None})
        for mask in range(1<<len(possible)):
            edges=tuple(edge for k,edge in enumerate(possible) if (mask>>k)&1)
            d,c,b=properties(n,edges)
            if not c:continue
            bkey="bip" if b else "odd"
            if by_degree[d][bkey] is None:by_degree[d][bkey]=edges
        for degrees,types in by_degree.items():
            if types["bip"] is not None and types["odd"] is not None:
                witness={"degrees":degrees,"bip":types["bip"],"odd":types["odd"]}
                break
        result.append({"n":n,"graphs":1<<len(possible),
          "distinct_connected_degree_sequences":len(by_degree),
          "has_two_connected_bip_odd_realizations_same_degrees":witness is not None,
          "witness":witness})
        assert (witness is not None)==(n==5)
    return result

def triangles(edge_list):
    es=set(edge_list)
    return sum(all(tuple(sorted(pair)) in es for pair in ((a,b),(a,c),(b,c)))
               for a in range(V) for b in range(a+1,V) for c in range(b+1,V))

def gate(s,k,actual=True):
    topology=bool(s&T_BIT) if actual else False
    a,b=GRAPHS[topology][k]
    da=(s>>a)&1;db=(s>>b)&1;m=(s>>(V+k))&1
    d=1^da^db
    if d:
        if m:s^=(1<<a)|(1<<b)
        s^=1<<(V+k)
    return s

def physical_local_guard(s,mode):
    a,b=COMMON
    rel=((s>>a)^(s>>b))&1
    med=(s>>(V+GRAPHS[0].index(COMMON)))&1
    if mode=="free":return True
    if mode=="frozen":return False
    if mode=="difference":return rel==1
    if mode=="equality":return rel==0
    if mode=="difference_m0":return rel==1 and med==0
    raise ValueError(mode)

def full_orbits(mode,actual=True):
    seen=bytearray(2*LIMIT);orbit_sizes=[];npar=Counter()
    for root in range(2*LIMIT):
        if seen[root]:continue
        npar[(root&NODEMASK).bit_count()%2]+=1
        seen[root]=1;todo=deque([root]);n=0
        while todo:
            s=todo.popleft();n+=1
            for k in range(E):
                nxt=gate(s,k,actual)
                if not seen[nxt]:seen[nxt]=1;todo.append(nxt)
            if physical_local_guard(s,mode):
                nxt=s^T_BIT
                assert physical_local_guard(nxt,mode)
                if not seen[nxt]:seen[nxt]=1;todo.append(nxt)
        orbit_sizes.append(n)
    assert sum(orbit_sizes)==2*LIMIT
    return {"orbits":len(orbit_sizes),
       "largest":sorted(orbit_sizes,reverse=True)[:5],
       "singletons":orbit_sizes.count(1),
       "parity_orbits":dict(npar)}

def reach_guard(mode):
    # Reverse multi-source BFS in the bipartite local H-gate world.
    dist=[-1]*LIMIT;todo=deque()
    for s in range(LIMIT):
        if physical_local_guard(s,mode):
            dist[s]=0;todo.append(s)
    while todo:
        s=todo.popleft()
        for k in range(E):
            t=s
            for _ in range(3):t=gate(t,k) # predecessor because F^4=I
            assert gate(t,k)==s
            if dist[t]<0:dist[t]=dist[s]+1;todo.append(t)
    return {"unreachable":dist.count(-1),
            "max_minimal_contacts":max(dist),
            "histogram":dict(Counter(dist))}

def main():
    minimal=minimality_audit()
    for g in GRAPHS:
        d,c,b=properties(V,g)
        assert d==(3,2,2,2,1) and c
    assert properties(V,GRAPHS[0])[2] and not properties(V,GRAPHS[1])[2]
    assert triangles(GRAPHS[0])==0 and triangles(GRAPHS[1])==1
    assert set(GRAPHS[0])^set(GRAPHS[1])==set(OLD+NEW)
    assert COMMON in GRAPHS[0] and COMMON in GRAPHS[1]
    for topo in (0,1):
        for s in range(LIMIT):
            x=s|(topo*T_BIT)
            for k in range(E):
                y=x
                for _ in range(4):y=gate(y,k)
                assert y==x
    modes=("frozen","free","difference","equality","difference_m0")
    results={m:full_orbits(m) for m in modes}
    times={m:reach_guard(m) for m in modes}
    assert results["frozen"]["orbits"]==(V-1+2**(E+1))+2==70
    assert results["free"]["orbits"]==2
    assert results["difference"]["orbits"]==2
    assert times["difference"]["unreachable"]==0
    assert results["equality"]["orbits"]==2+2**(E+1)==66
    assert times["equality"]["unreachable"]==2**(E+1)==64
    assert results["difference_m0"]["orbits"]==2+2**E==34
    assert results["free"]["largest"]==[LIMIT,LIMIT]
    neg=full_orbits("free",actual=False)
    assert neg["orbits"]==68
    print(json.dumps({
      "status":"REP/conditional DER/DEM/NEG; topology GEN not inferred",
      "minimality_all_labeled_simple_graphs_V_le_5":minimal,
      "first_possible_connected_degree_preserving_bip_to_odd_V":5,
      "two_edge_switch_four_vertex_support":{"removed":OLD,"added":NEW},
      "old_new_triangle_count":[0,1],
      "both_graphs_connected":True,
      "old_new_degrees":[3,2,2,2,1],
      "both_have_E":E,
      "full_world_states":2*LIMIT,
      "local_guard_ALWAYS_present_on_edge":COMMON,
      "full_orbits":results,
      "shortest_forward_contact_depth_to_local_trigger":times,
      "negative_label_only_orbits":neg,
      "no_extra_mediator_or_edge_count_allocated":True,
      "not_generated":"four-endpoint rewire physics, mediator transport cost, event selection clock, actual nature"
    },indent=2,ensure_ascii=False))
    print("R31 MINIMAL CONNECTED REWIRE EXACT PASS")

if __name__=="__main__":main()
