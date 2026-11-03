#!/usr/bin/env python3
"""Roger R29: exact orbit-access theorem for internal topology-change guards.

In R28 two physically connected topologies G0,G1 share the same source
and mediator registers, but use distinct live-edge incidences. G1's local
H dynamics is transitive within each global parity sector.

THEOREM for this architecture:
  #combined orbits = 2 + #(G0-local orbits with NO reachable enabled switch).
Sufficient and necessary for global parity transitivity is at least ONE
physically reachable switch-enabled state in EVERY G0-local orbit.
This is a finite group/orbit incidence result; tested against an independent
whole-world BFS, including a crucial counterexample: enabling access only
from the formerly trapped states is insufficient to connect all other sectors.
"""
from collections import deque,Counter
import json
import roger_r28_degree_preserving_topology_rewire as world

V=world.V;E=world.E;T_BIT=world.T_BIT;NO_TOPO=1<<(V+E)
STAGGERED={sum(1<<i for i in (0,1,2)),sum(1<<i for i in (3,4,5))}

def guarded(s,kind):
    if kind=="staggered_only":return (s&world.NODEMASK) in STAGGERED
    if kind=="mixed_only":return (s&world.NODEMASK) not in STAGGERED
    if kind=="mediator0":return bool((s>>V)&1)
    if kind=="zero_mediator":return not bool((s>>V)&1)
    return world.trigger(s,kind)

def g0_partition():
    assigned=[-1]*NO_TOPO
    orbits=[]
    for seed in range(NO_TOPO):
        if assigned[seed]>=0:continue
        idx=len(orbits)
        assigned[seed]=idx; todo=deque([seed]);elements=[]
        while todo:
            s=todo.popleft();elements.append(s)
            for k in range(E):
                t=world.H(s,k,True)
                assert (t&T_BIT)==0
                if assigned[t]<0:
                    assigned[t]=idx
                    todo.append(t)
                else:assert assigned[t]==idx
        orbits.append(elements)
    assert len(orbits)==1029
    assert sum(len(x) for x in orbits)==NO_TOPO
    return assigned,orbits

def parity(s):
    return (s&world.NODEMASK).bit_count()&1

def formula(orbits,kind):
    misses=[]
    hits=[]
    for idx,orb in enumerate(orbits):
        n=sum(guarded(s,kind) for s in orb)
        if n:hits.append((idx,n,len(orb)))
        else:misses.append((idx,len(orb),parity(orb[0])))
    predicted=2+len(misses)
    return {"mode":kind,"predicted_orbits":predicted,
        "g0_local_orbits_total":len(orbits),
        "g0_orbits_with_enabled_state":len(hits),
        "g0_orbits_without_enabled_state":len(misses),
        "missed_singleton_orbits":sum(1 for x in misses if x[1]==1),
        "missed_nonsingleton_orbits":sum(1 for x in misses if x[1]>1),
        "unreachable_g0_sizes":sorted((x[1] for x in misses),reverse=True)[:8],
        "enabled_state_count":sum(x[1] for x in hits)}

def whole_world_bfs(kind):
    visited=bytearray(2*NO_TOPO)
    sizes=[]
    for seed in range(2*NO_TOPO):
        if visited[seed]:continue
        p=parity(seed);visited[seed]=1
        todo=deque([seed]);count=0
        while todo:
            s=todo.popleft();count+=1
            assert parity(s)==p
            for k in range(E):
                t=world.H(s,k,True)
                if not visited[t]:
                    visited[t]=1;todo.append(t)
            if guarded(s,kind):
                t=s^T_BIT
                # guard cannot change merely from applying its own switch
                assert guarded(t,kind)
                if not visited[t]:
                    visited[t]=1;todo.append(t)
        sizes.append(count)
    return {"orbits":len(sizes),"sizes":sorted(sizes,reverse=True)[:8]}

def main():
    _,orbits=g0_partition()
    kinds=["frozen","free","equal01","different01","equal03",
           "xor_witness","staggered_only","mixed_only","mediator0","zero_mediator"]
    audit=[]
    for kind in kinds:
        f=formula(orbits,kind)
        b=whole_world_bfs(kind)
        assert f["predicted_orbits"]==b["orbits"],(kind,f,b)
        f["whole_world_bfs_orbits"]=b["orbits"]
        f["largest_combined_orbits"]=b["sizes"]
        audit.append(f)
    d={a["mode"]:a for a in audit}
    assert d["frozen"]["predicted_orbits"]==1031
    assert d["free"]["predicted_orbits"]==2
    assert d["equal01"]["predicted_orbits"]==2
    assert d["different01"]["predicted_orbits"]==1026
    assert d["xor_witness"]["predicted_orbits"]==514
    assert d["staggered_only"]["predicted_orbits"]==7
    assert d["staggered_only"]["missed_nonsingleton_orbits"]==5
    assert d["staggered_only"]["missed_singleton_orbits"]==0
    assert d["mixed_only"]["predicted_orbits"]==1026
    assert d["mixed_only"]["missed_singleton_orbits"]==1024

    print(json.dumps({
        "status":"REP/DER/DEM; orbit-access necessary/sufficient theorem within architecture",
        "world_states":2*NO_TOPO,
        "source_graph0_orbits":len(orbits),
        "source_graph1_orbits_per_parity":1,
        "general_theorem":"2 + number of switch-unreachable G0 local orbits",
        "global_transitivity_criterion":"Each G0 local orbit includes at least one switch-enabled physical state; graph1 already parity-transitive.",
        "all_10_policies_independent_BFS_agree":True,
        "policies":audit,
        "core_lesson":"A trigger may free every local fixed-point yet still fail to open the larger graph for entire mixed-state classes. Examine access per orbit, not just per source bit state or a few positive demos.",
        "not_generated":"the physical cause, meaning and energy cost of any guard or topology-switch"
    },indent=2,ensure_ascii=False))
    print("R29 ORBIT-ACCESS THEOREM ALL POLICY CHECKS PASS")
if __name__=="__main__":main()
