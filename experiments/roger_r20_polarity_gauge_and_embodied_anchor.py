#!/usr/bin/env python3
"""Roger R20: global polarity is an operational gauge only relative to a
specified probe alphabet. Independent component-flips commute with Eik F.
Exact exhaustive tests of connected/disconnected finite graph quotients,
then a physical reference bit resolves relative, not absolute orientation.

Source: Eik local event F, Andreas source-truth and holonomy gauge.
GTRCM REP/DER/DEM/NEG, NOT generated physical gauge field.
"""
from itertools import combinations
from collections import defaultdict
import json

def components(V,edges):
    remain=set(range(V));out=[]
    while remain:
        start=min(remain);remain.remove(start);part={start};queue=[start]
        for v in queue:
            for a,b in edges:
                w=b if v==a else a if v==b else None
                if w in remain:
                    remain.remove(w);part.add(w);queue.append(w)
        out.append(tuple(sorted(part)))
    return out

def f(s,V,edges,k):
    a,b=edges[k];d=((s>>a)^(s>>b))&1
    if d:
        if (s>>(V+k))&1:s^=(1<<a)|(1<<b)
        s^=1<<(V+k)
    return s

def flip_component(s,part):
    for v in part:s^=1<<v
    return s

def unanchored_observation(s,V,edges):
    return (tuple(((s>>a)^(s>>b))&1 for a,b in edges),
            tuple((s>>(V+j))&1 for j in range(len(edges))))

def reachable_count(V,edges,comps):
    lim=1<<(V+len(edges));visited=set();cnt=0
    for root in range(lim):
        if root in visited:continue
        cnt+=1;orbit={root};work=[root]
        for x in work:
            for k in range(len(edges)):
                y=f(x,V,edges,k)
                if y not in orbit:orbit.add(y);work.append(y)
            for c in comps:
                y=flip_component(x,c)
                if y not in orbit:orbit.add(y);work.append(y)
        assert not (orbit&visited)
        visited|=orbit
    return cnt

def case(V,edges,with_bfs=True):
    E=len(edges);comps=components(V,edges)
    keys=defaultdict(list)
    for s in range(1<<(V+E)):
        keys[unanchored_observation(s,V,edges)].append(s)
        for part in comps:
            y=flip_component(s,part)
            assert unanchored_observation(y,V,edges)==unanchored_observation(s,V,edges)
            for k in range(E):
                assert f(y,V,edges,k)==flip_component(f(s,V,edges,k),part)
    # Each component's global flip is the entire kernel of the local
    # XOR + mediator-response observation map.
    assert len(keys)==2**(V+E-len(comps))
    assert set(map(len,keys.values()))=={2**len(comps)}
    for fiber in keys.values():
        root=fiber[0]
        gauge={root}
        for part in comps:
            gauge|={flip_component(u,part) for u in tuple(gauge)}
        assert set(fiber)==gauge

    predicted=1
    for part in comps:
        e_part=sum(1 for a,b in edges if a in part and b in part)
        predicted*=2**e_part+len(part)//2
    if with_bfs:
        assert reachable_count(V,edges,comps)==predicted

    # A physically embodied reference r is part of the same full world:
    # o_anchor = a0 XOR r, rather than an externally bestowed absolute 0.
    if V>=1:
        observed_anchor=defaultdict(int)
        for s in range(1<<(V+E)):
            un=unanchored_observation(s,V,edges)
            for r in (0,1):
                observed_anchor[(un,((s>>0)&1)^r)]+=1
        assert len(observed_anchor)==len(keys)*2
        assert set(observed_anchor.values())=={2**len(comps)}
        # It breaks node-only flip with r fixed, but never breaks joint flip.
        for s in range(1<<(V+E)):
            y=flip_component(s,comps[0])
            assert (((s>>0)&1)^0)!=(((y>>0)&1)^0)
            assert (((s>>0)&1)^0)==(((y>>0)&1)^1)

    return {"V":V,"E":E,"components":len(comps),
            "microstates":1<<(V+E),"unanchored_response_classes":len(keys),
            "per_class_gauge_orbit_size":2**len(comps),
            "gauge_quotiented_dynamical_orbits":predicted}

def main():
    out=[]
    for V in range(1,5):
        all_edges=list(combinations(range(V),2))
        for mask in range(1<<len(all_edges)):
            edges=tuple(edge for j,edge in enumerate(all_edges) if (mask>>j)&1)
            out.append(case(V,edges))
    assert len(out)==75
    tests={
      "triangle":(3,((0,1),(1,2),(0,2))),
      "path4":(4,((0,1),(1,2),(2,3))),
      "cycle4":(4,((0,1),(1,2),(2,3),(3,0))),
      "path5":(5,((0,1),(1,2),(2,3),(3,4))),
      "complete5":(5,tuple(combinations(range(5),2))),
      "disconnected5":(5,((0,1),(1,2),(3,4)))
    }
    summary={key:case(*args) for key,args in tests.items()}
    assert summary["triangle"]["gauge_quotiented_dynamical_orbits"]==9
    assert summary["path4"]["gauge_quotiented_dynamical_orbits"]==10
    assert summary["cycle4"]["gauge_quotiented_dynamical_orbits"]==18
    assert summary["complete5"]["gauge_quotiented_dynamical_orbits"]==1026
    print(json.dumps({
      "status":"REP/DER/DEM; operational gauge fixed by allowed probes",
      "all_simple_labeled_graphs_V_le_4":len(out),
      "larger_cases":summary,
      "connected_graph_original_R18_orbit_count":"V-1+2^(E+1)",
      "connected_graph_if_global_complement_is_unobservable":"floor(V/2)+2^E",
      "unanchored_probes":"all edge XOR contacts + all mediator bits",
      "operational_equivalence":"component-wise complements only",
      "physically_embedded_reference":"a_0 XOR reference_bit, not absolute external bit",
      "key_limitation":"A mathematical symmetry need not be an ontological gauge when external polarity-sensitive probes are physically available. Reference availability is an empirical relation, not a naming convention."
    },indent=2,ensure_ascii=False))
    print("R20 ALL GAUGE-ORBIT CHECKS PASS")

if __name__=="__main__":main()
