#!/usr/bin/env python3
"""Roger R18 — exact orbit classification for Eik's three-bit event on graphs.

For connected G=(V,E), all states with 0<N<V form one orbit for each
conserved integer N=sum vertex bits, of size C(V,N)*2^E. For N=0 or V,
every mediator assignment is a separate fixed point. For disconnected
graphs use per-component N and frozen mediator assignments.
Known finite group/exclusion-process mathematics; conditional on Eik's gate.
"""
from itertools import product,combinations,permutations
from math import comb
from collections import defaultdict,Counter
import json

def F(s,V,edges,k):
    i,j=edges[k]
    m=V+k
    d=((s>>i)^(s>>j))&1
    if d:
        if (s>>m)&1:s^=(1<<i)|(1<<j)
        s^=1<<m
    return s

def connected_components(V,edges):
    todo=set(range(V));comps=[]
    while todo:
        current={min(todo)}
        todo-=current
        stack=list(current)
        while stack:
            u=stack.pop()
            for a,b in edges:
                z=b if a==u else (a if b==u else None)
                if z is not None and z in todo:
                    todo.remove(z);current.add(z);stack.append(z)
        comps.append(tuple(sorted(current)))
    return tuple(sorted(comps))

def signature(s,V,edges,components):
    label=[]
    for vertices in components:
        num=sum((s>>x)&1 for x in vertices)
        mids=tuple(j for j,(a,b) in enumerate(edges)
                   if a in vertices and b in vertices)
        frozen=tuple((s>>(V+j))&1 for j in mids) if num in (0,len(vertices)) else None
        label.append((num,frozen))
    return tuple(label)

def graph_audit(V,edges):
    E=len(edges);Nstates=1<<(V+E)
    comps=connected_components(V,edges)
    groups=defaultdict(set)
    for s in range(Nstates):
        groups[signature(s,V,edges,comps)].add(s)
        for e in range(E):
            z=F(s,V,edges,e)
            assert F(F(F(F(s,V,edges,e),V,edges,e),V,edges,e),V,edges,e)==s
            # F^2 exactly swaps adjacent node bits, leaves every mediator.
            y=F(z,V,edges,e)
            a,b=edges[e]
            expected=s
            if ((s>>a)^(s>>b))&1:expected^=(1<<a)|(1<<b)
            assert y==expected
            assert signature(z,V,edges,comps)==signature(s,V,edges,comps)

    visited=set();orbits=[]
    for label,allowed in groups.items():
        s=min(allowed)
        orbit={s};stack=[s]
        while stack:
            u=stack.pop()
            for e in range(E):
                z=F(u,V,edges,e)
                if z not in orbit:
                    assert z in allowed
                    orbit.add(z);stack.append(z)
        assert orbit==allowed,(V,edges,label,len(orbit),len(allowed))
        assert not orbit.intersection(visited)
        visited.update(orbit);orbits.append((label,len(orbit)))
    assert len(visited)==Nstates

    if len(comps)==1:
        expected=V-1+2**(E+1) if V>1 else 2
        assert len(orbits)==expected,(V,E,len(orbits),expected)
        bins=Counter()
        for s in range(Nstates):
            bits=sum((s>>i)&1 for i in range(V))
            bins[bits]+=1
        assert all(bins[k]==comb(V,k)*(2**E) for k in range(V+1))
        for n in range(1,V):
            matching=[size for label,size in orbits if label[0][0]==n]
            assert matching==[comb(V,n)*2**E]
        for n in (0,V):
            matching=[size for label,size in orbits if label[0][0]==n]
            assert len(matching)==2**E and set(matching)=={1}
    return {
        "V":V,"E":E,"states":Nstates,"connected_components":len(comps),
        "orbit_count":len(orbits),
        "orbit_sizes_sorted":sorted((z for _,z in orbits),reverse=True)[:12],
        "connected_prediction":V-1+2**(E+1) if len(comps)==1 and V>1 else None
    }

def c1_c7_force_number():
    states=list(product((0,1),repeat=3))
    equal=[x for x in states if x[0]==x[1]]
    unequal=[x for x in states if x[0]!=x[1]]
    checked=0
    for p in permutations(unequal):
        f={**{x:x for x in equal},**dict(zip(unequal,p))}
        assert all(sum(f[x][:2])==sum(x[:2]) for x in states)
        checked+=1
    assert checked==24
    return checked

def main():
    checked=0;summary=[]
    # ALL simple labelled graphs on up to 4 vertices, connected or not.
    for V in range(1,5):
        possible=list(combinations(range(V),2))
        for mask in range(1<<len(possible)):
            edges=tuple(e for k,e in enumerate(possible) if (mask>>k)&1)
            summary.append(graph_audit(V,edges))
            checked+=1
    assert checked==75
    notable={}
    cases={
      "path3":(3,((0,1),(1,2))),
      "triangle":(3,((0,1),(1,2),(0,2))),
      "path4":(4,((0,1),(1,2),(2,3))),
      "cycle4":(4,((0,1),(1,2),(2,3),(3,0))),
      "path5":(5,((0,1),(1,2),(2,3),(3,4))),
      "cycle5":(5,((0,1),(1,2),(2,3),(3,4),(4,0))),
      "complete5":(5,tuple(combinations(range(5),2))),
      "disconnected5":(5,((0,1),(1,2),(3,4)))
    }
    for name,(V,edges) in cases.items():
        notable[name]=graph_audit(V,edges)
    assert notable["triangle"]["orbit_count"]==18
    assert notable["path4"]["orbit_count"]==19
    assert notable["cycle4"]["orbit_count"]==35
    assert notable["complete5"]["orbit_count"]==(5-1+2**11)

    result={
      "status":"REP/DER/DEM (general conditional orbit theorem) / NEG for merely Z2",
      "exhaustively_checked_all_simple_labelled_graphs_V_le_4":checked,
      "additional_5_vertex_graph_cases":len(cases)-4,
      "C1_bijective_and_C7_fix_equal_24_rules_all_preserve_integer_local_N":c1_c7_force_number(),
      "F_squared_is_exact_vertex_SWAP_and_preserves_mediator":True,
      "connected_graph_mixed_sector_orbit_size":"binom(V,N)*2^E, 0<N<V",
      "connected_graph_uniform_sector":"2^E separate fixed points each for N=0 and N=V",
      "connected_graph_orbit_count":"V-1+2^(E+1) for V>=2",
      "disconnected_case":"each component conserves its own N; frozen mediator bits in uniform components label additional components",
      "notable_graphs":notable,
      "limitations":"The conserved N is a BIT OCCUPANCY quantity, not automatically particle number, electric charge, material mass or empirically fundamental. Graph and selective indifference were assumed.",
      "source":"Eik R13-R16 original gate and small examples; Roger independent derivation and general finite-graph orbit classification"
    }
    print(json.dumps(result,indent=2,ensure_ascii=False))
    print("R18 GRAPH-ORBIT THEOREM ALL EXACT CHECKS PASS")

if __name__=="__main__":main()
