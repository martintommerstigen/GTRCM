#!/usr/bin/env python3
"""Roger R30: a SAME, always-present physical edge provides a reversible,
polarity-invariant trigger that can unlock every old source orbit.

R28 rewires two existing links on K3,3 to a connected triangular 3-regular
graph without changing degrees, live-edge count, or mediator count. R29 gave
the orbit coverage criterion.  Here guard = XOR(a0,a4) on a bond that EXISTS
in BOTH topology states, so the comparator can be a controlled LOCAL contact,
not a free distant observer. Tests exact access, backwards-contact distances,
BFS of whole 65,536 states, and necessary negative controls.

No physical selection of motif, actual event timing or energy cost is derived.
"""
from collections import deque, Counter
import json
import roger_r28_degree_preserving_topology_rewire as world

V=world.V;E=world.E;T_BIT=world.T_BIT
NO_T=1<<(V+E)
CROSS=(0,4)
assert CROSS in world.GRAPHS[0] and CROSS in world.GRAPHS[1]
EDGE_IDX=world.GRAPHS[0].index(CROSS)
assert world.GRAPHS[1].index(CROSS)==EDGE_IDX

def source_relation(s):
    return ((s>>CROSS[0])^(s>>CROSS[1]))&1

def edge_memory(s):
    return (s>>(V+EDGE_IDX))&1

def guard(s,mode):
    d=source_relation(s);m=edge_memory(s)
    if mode=="different":return d==1
    if mode=="equal":return d==0
    if mode=="different_and_m0":return d==1 and m==0
    if mode=="different_and_m1":return d==1 and m==1
    if mode=="memory0":return m==0
    if mode=="always":return True
    return False

def reverse_H(s,k):
    # Physical predecessor under forward H_e (order 4) is H_e^3.
    q=s
    for _ in range(3):q=world.H(q,k)
    assert world.H(q,k)==s
    return q

def min_contacts_to_guard(mode):
    dist=[-1]*NO_T;work=deque()
    for s in range(NO_T):
        if guard(s,mode):
            dist[s]=0;work.append(s)
    while work:
        s=work.popleft()
        for k in range(E):
            prev=reverse_H(s,k)
            if dist[prev]<0:
                dist[prev]=dist[s]+1
                work.append(prev)
    counts=Counter(dist)
    return {
      "mode":mode,
      "initially_guard_enabled":counts[0],
      "unreachable_from_guard":counts[-1],
      "max_minimum_forward_contacts":max(dist),
      "distance_histogram":dict(sorted(counts.items())),
      "all_old_state_orbits_can_reach_guard":(-1 not in counts)
    }

def all_world_orbits(mode):
    seen=bytearray(NO_T*2); sizes=[]
    for seed in range(NO_T*2):
        if seen[seed]:continue
        p=(seed&world.NODEMASK).bit_count()&1
        seen[seed]=1;work=deque([seed]);num=0
        while work:
            s=work.popleft();num+=1
            assert ((s&world.NODEMASK).bit_count()&1)==p
            for k in range(E):
                t=world.H(s,k)
                if not seen[t]:seen[t]=1;work.append(t)
            if guard(s,mode):
                t=s^T_BIT
                assert guard(t,mode)==guard(s,mode)
                if not seen[t]:seen[t]=1;work.append(t)
        sizes.append(num)
    return {"orbits":len(sizes),
            "largest":sorted(sizes,reverse=True)[:5],
            "singletons":sizes.count(1)}

def main():
    modes=("different","equal","different_and_m0",
           "different_and_m1","memory0","always")
    for typ in (0,1):
        edges=set(world.GRAPHS[typ])
        assert CROSS in edges and world.is_connected(world.GRAPHS[typ])
        assert world.degrees(world.GRAPHS[typ])==(3,)*V
    # The guard is invariant under the global node complement
    # (relative polarization gauge), and topology rewrite leaves the
    # control register itself untouched.
    for s in range(NO_T):
        t=s^world.NODEMASK
        for mode in modes:
            assert guard(s,mode)==guard(t,mode)
            assert guard(s,mode)==guard(s^T_BIT,mode)
    distance={m:min_contacts_to_guard(m) for m in modes}
    orbits={m:all_world_orbits(m) for m in modes}
    assert orbits["different"]["orbits"]==2
    assert distance["different"]["unreachable_from_guard"]==0
    assert distance["different"]["max_minimum_forward_contacts"]>=1
    assert orbits["equal"]["orbits"]==1026
    assert distance["equal"]["unreachable_from_guard"]==1024
    assert orbits["different_and_m0"]["orbits"]==514
    assert distance["different_and_m0"]["unreachable_from_guard"]==512
    assert orbits["different_and_m1"]["orbits"]==514
    assert distance["different_and_m1"]["unreachable_from_guard"]==512
    assert orbits["always"]["orbits"]==2
    print(json.dumps({
       "status":"REP/DER/DEM/NEG, conditional control not fundamental GEN",
       "full_world_states":NO_T*2,
       "always_present_existing_edge":CROSS,
       "source_only_relative_xor_control":True,
       "global_node_complement_invariant":True,
       "same_guard_available_pre_post_rewiring":True,
       "degree_and_mediator_conservation":True,
       "guard_access_distances_on_bipartite_world":distance,
       "combined_full_state_orbits":orbits,
       "interpretation":"Triggering a physical four-vertex bond rewire on an always-live edge difference is sufficient to cross every old local orbit. Requiring equality or a special mediator state leaves genuine unreachable worlds.",
       "caveats":"Selected rewiring motif breaks graph automorphism equivalence. The controlled four-body contact, timing and resource budget are assumed, not generated by ontology."
    },indent=2,ensure_ascii=False))
    print("R30 LOCAL RELATIVE CONTROL COMPLETE PASS")

if __name__=="__main__":main()
