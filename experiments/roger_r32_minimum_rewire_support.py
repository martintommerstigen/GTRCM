#!/usr/bin/env python3
"""Roger R32 — exact lower bound on resource support of degree-preserving
simple-graph rewiring. All labeled graph pairs up to V=5 independently audited.

If G and H have the same full labeled vertex degree sequence and G!=H,
symmetric difference has the same number of red(deleted) and blue(added)
edges incident to each vertex. Thus it decomposes into alternating circuits,
and a simple graph needs at least a 4-edge alternating circuit. Minimum
nontrivial change toggles 2 deleted and 2 added live bonds and 4 vertices.

An already established physical relation must communicate across these four
endpoints, or the change requires a chain with real intermediate resources.
Finite known graph combinatorics, not GTRCM law GEN.
"""
from itertools import combinations
from collections import defaultdict,Counter
import json

def properties(n,edges):
    deg=[0]*n
    adj=[set() for _ in range(n)]
    for a,b in edges:
        deg[a]+=1;deg[b]+=1
        adj[a].add(b);adj[b].add(a)
    color={};connected=True;bip=True
    for root in range(n):
        if root in color:continue
        if color:connected=False
        color[root]=0;q=[root]
        for u in q:
            for v in adj[u]:
                if v not in color:color[v]=1-color[u];q.append(v)
                elif color[u]==color[v]:bip=False
    return tuple(deg),connected,bip

def graphs_by_deg(n):
    poss=tuple(combinations(range(n),2))
    out=defaultdict(list)
    for mask in range(1<<len(poss)):
        edges=frozenset(e for i,e in enumerate(poss) if (mask>>i)&1)
        props=properties(n,edges)
        out[props[0]].append((edges,props[1],props[2]))
    return out

def audit(n):
    groups=graphs_by_deg(n)
    checked=0;diff_count=Counter();minimal_support=9999;minimal_diff=9999
    bip_to_odd_same_degree_connected=0
    bip_to_odd_by_four_switch=0
    some_witness=None
    for degree,graphs in groups.items():
        for first,second in combinations(graphs,2):
            (A,cA,bA),(B,cB,bB)=first,second
            checked+=1
            lost=A-B;gained=B-A;diff=len(lost)+len(gained)
            assert diff>0
            # Complete local degree-balance, not merely summed edge count.
            for v in range(n):
                out=sum(v in e for e in lost)
                enter=sum(v in e for e in gained)
                assert out==enter
            assert len(lost)==len(gained)>=2
            assert diff>=4 and diff%2==0
            support=set(v for e in lost|gained for v in e)
            assert len(support)>=4
            diff_count[diff]+=1
            minimal_support=min(minimal_support,len(support))
            minimal_diff=min(minimal_diff,diff)
            if diff==4:
                assert len(lost)==len(gained)==2
                assert len(support)==4
                assert all(sum(v in e for e in lost)==1 for v in support)
                assert all(sum(v in e for e in gained)==1 for v in support)
            if cA and cB and bA!=bB:
                bip_to_odd_same_degree_connected+=1
                if diff==4:
                    bip_to_odd_by_four_switch+=1
                    if some_witness is None:
                        some_witness={"removed":sorted(lost),"added":sorted(gained),
                         "degrees":degree,"bipartite":sorted(A if bA else B),
                         "nonbipartite":sorted(B if bA else A)}
    if n<4:
        assert checked==0 or minimal_diff>=4
    if n<5:assert bip_to_odd_same_degree_connected==0
    if n==5:
        assert bip_to_odd_same_degree_connected>0
        assert bip_to_odd_by_four_switch>0
    return {
       "vertices":n,"all_simple_graphs":2**(n*(n-1)//2),
       "same_degree_distinct_graph_pairs_checked":checked,
       "minimum_nontrivial_symmetric_difference":None if not checked else minimal_diff,
       "minimum_distinct_vertex_support":None if not checked else minimal_support,
       "edge_change_histogram":dict(diff_count),
       "connected_same_degree_bip_to_odd_pairs":bip_to_odd_same_degree_connected,
       "connected_bip_to_odd_pairs_by_single_two_edge_switch":bip_to_odd_by_four_switch,
       "one_explicit_witness":some_witness
    }

def main():
    audit_data=[audit(n) for n in range(1,6)]
    print(json.dumps({
       "status":"REP/DER/DEM; known graph alternating-cycle minimum",
       "all_labeled_graphs_up_to_5_checked":sum(x["all_simple_graphs"] for x in audit_data),
       "all_relevant_equal_degree_graph_pairs_checked":sum(x["same_degree_distinct_graph_pairs_checked"] for x in audit_data),
       "symmetric_difference_theorem":"Each node has equal removed/added degree. A nonempty balanced red-blue edge symmetric difference on simple graphs has an alternating circuit of length >=4.",
       "minimum_physical_relation_rewire":"remove >=2 live bonds and add >=2 live bonds on >=4 distinct endpoints; same degrees per labeled vertex",
       "minimum_connected_bipartite_to_odd_vertices":5,
       "by_n":audit_data,
       "not_generated":"physical reason degree conservation holds, contact scheduling, four-participant event mechanism, actual energetic cost"
    },indent=2,ensure_ascii=False))
    print("R32 MINIMUM DEGREE-PRESERVING REWIRE SUPPORT PASS")

if __name__=="__main__":main()
