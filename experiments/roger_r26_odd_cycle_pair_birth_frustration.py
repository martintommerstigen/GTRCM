#!/usr/bin/env python3
"""Roger R26: odd-cycle frustration of staggered number conservation.

Take Eik F and conjugate by complementing exactly ONE local participant.
This H remains reversible and respects Eik C1-C6, but not C7, and allows
00<->11 transitions while conserving only parity in general.

THEOREM for any finite connected simple loop-free graph:
 BIPARTITE: H is globally conjugate to F by flipping one sublattice; orbit
             count V-1+2^(E+1); conserved staggered INTEGER charge.
 NONBIPARTITE: odd cycle frustrates that conjugacy; H generated group is
              transitive in each global parity sector, exactly TWO orbits.
Proof uses spanning-tree gauge, swaps, and one odd chord pair-flip.
Exhaustive verification includes all 1099 labelled simple graphs V<=5.
GTRCM REP/DER/DEM; graph & bit ontology are NOT GEN.
"""
from itertools import combinations,product
import json

def local_F(a,b,m):
    d=a^b
    x=m&d
    return a^x,b^x,m^d

def local_H(a,b,m):
    # Conjugate F by (a,b,m)->(a,b XOR 1,m).
    d=a^b^1
    x=m&d
    return a^x,b^x,m^d

def check_local():
    tuples=tuple(product((0,1),repeat=3))
    assert len({local_H(*x) for x in tuples})==8
    for a,b,m in tuples:
        u,v,k=local_F(a,b^1,m)
        assert local_H(a,b,m)==(u,v^1,k)
        h=local_H(a,b,m)
        assert h[0]^h[1]==a^b
        assert local_H(b,a,m)==(h[1],h[0],h[2])
        assert local_H(1-a,1-b,m)==(1-h[0],1-h[1],h[2])
    assert local_H(0,0,1)==(1,1,0)
    assert local_H(1,1,1)==(0,0,0)
    def inverse_state(x):
        for y in tuples:
            if local_H(*y)==x:return y
        assert False
    for x in tuples:
        a,b,m=x
        t=local_H(a,b,m^1)
        reverse=(t[0],t[1],t[2]^1)
        assert reverse==inverse_state(x)
    assert all(
       any(local_H(*x)[o]!=local_H(*tuple(v^(i==inp) for i,v in enumerate(x)))[o]
           for x in tuples)
       for o in range(3) for inp in range(3))
    return True

def components(V,edges):
    other={i:[] for i in range(V)}
    for a,b in edges:other[a].append(b);other[b].append(a)
    colors={};parts=[]
    for root in range(V):
        if root in colors:continue
        colors[root]=0;queue=[root];nodes=[root];bip=True
        for a in queue:
            for b in other[a]:
                if b not in colors:
                    colors[b]=1-colors[a];nodes.append(b);queue.append(b)
                elif colors[b]==colors[a]:bip=False
        parts.append((tuple(nodes),bip))
    return colors,parts

def global_gate(s,V,edges,k,H=True):
    a,b=edges[k]
    ma=(s>>a)&1;mb=(s>>b)&1;mm=(s>>(V+k))&1
    target=local_H(ma,mb,mm) if H else local_F(ma,mb,mm)
    for slot,value in zip((a,b,V+k),target):
        if (s>>slot)&1 != value:s^=1<<slot
    return s

def flip_part(s,vertices):
    for v in vertices:s^=1<<v
    return s

def orbit_count(V,edges):
    E=len(edges);total=1<<(V+E);seen=set();num=0
    for initial in range(total):
        if initial in seen:continue
        num+=1
        visited={initial};front=[initial]
        for s in front:
            for k in range(E):
                z=global_gate(s,V,edges,k)
                if z not in visited:visited.add(z);front.append(z)
                assert sum((s>>i)&1 for i in range(V))%2==sum((z>>i)&1 for i in range(V))%2
        assert not (visited&seen)
        seen|=visited
    assert len(seen)==total
    return num

def audit(V,edges):
    colors,parts=components(V,edges)
    E=len(edges)
    pred=1
    for vertices,bip in parts:
        m=sum(a in vertices and b in vertices for a,b in edges)
        pred*= (len(vertices)-1+2**(m+1)) if bip else 2
    # Prove graph-wide conjugacy to original Eik F in each bipartite
    # component using its physically relational two-coloring.
    for vertices,bip in parts:
        if bip:
            turn=tuple(v for v in vertices if colors[v])
            for s in range(1<<(V+E)):
                gauge=flip_part(s,turn)
                for k,(a,b) in enumerate(edges):
                    if a in vertices and b in vertices:
                        left=flip_part(global_gate(gauge,V,edges,k,H=False),turn)
                        right=global_gate(s,V,edges,k,H=True)
                        assert left==right,(V,edges,k,s,left,right)
    computed=orbit_count(V,edges)
    assert computed==pred,(V,edges,computed,pred,parts)
    return {"V":V,"E":E,"bipartite":len(parts)==1 and parts[0][1],
            "components":len(parts),"observed_orbits":computed,
            "theorem_prediction":pred}

def main():
    assert check_local()
    graph_count=0
    results={}
    notable={
        "path3":(3,((0,1),(1,2))),
        "triangle":(3,((0,1),(1,2),(2,0))),
        "path4":(4,((0,1),(1,2),(2,3))),
        "cycle4":(4,((0,1),(1,2),(2,3),(3,0))),
        "path5":(5,((0,1),(1,2),(2,3),(3,4))),
        "cycle5":(5,((0,1),(1,2),(2,3),(3,4),(4,0))),
        "K5":(5,tuple(combinations(range(5),2)))
    }
    for V in range(1,6):
        possible=tuple(combinations(range(V),2))
        for mask in range(1<<len(possible)):
            edges=tuple(e for j,e in enumerate(possible) if (mask>>j)&1)
            audit(V,edges)
            graph_count+=1
    assert graph_count==1099
    for key,(V,edges) in notable.items():
        colors,parts=components(V,edges)
        E=len(edges)
        pred=1
        for vertices,bip in parts:
            m=sum(a in vertices and b in vertices for a,b in edges)
            pred*= (len(vertices)-1+2**(m+1)) if bip else 2
        results[key]={"V":V,"E":E,"bipartite":len(parts)==1 and parts[0][1],
                       "predicted_orbits":pred}
    assert results["triangle"]["predicted_orbits"]==2
    assert results["path4"]["predicted_orbits"]==19
    assert results["cycle4"]["predicted_orbits"]==35
    assert results["cycle5"]["predicted_orbits"]==2
    assert results["K5"]["predicted_orbits"]==2
    print(json.dumps({
      "status":"REP/DER/DEM/NEG, NOT microevent GEN",
      "all_simple_labeled_graphs_V_le_5_exhaustively_verified":graph_count,
      "representative":results,
      "local_rule":"H = bit-flip-on-one-endpoint conjugate of Eik F",
      "local_pair_creation":"001 -> 110 in coordinates (a,b,m)",
      "local_parity_conserved":True,
      "bipartite_graph_conserved_staggered_integer":"sum_v(a_v XOR chi_v) where chi_i XOR chi_j=1 on every edge",
      "bipartite_connected_orbits":"V-1+2^(E+1)",
      "odd_cycle_connected_orbits":2,
      "nonbipartite_proof":"Spanning-tree staggered transform makes tree edges ordinary F; an odd-cycle chord leaves one pair-creation H. Tree F^2 swaps generate all vertex permutations; H^2 and tree swaps generate two-vertex complements, making each global parity sector reachable. An active edge can toggle mediator while restoring vertices.",
      "physical_caveat":"No derivation that odd-cycle topological frustration is the realized microphysics, no automatic identification with particle creation, charge or fundamental gauge field."
    },indent=2,ensure_ascii=False))
    print("R26 TOPOLOGICAL PARITY-ONLY ORBIT THEOREM PASS")
if __name__=="__main__":main()
