"""Vilde Rolf, 2026-10-24: microscopic copy-birth rule (toy model).

Do not interpret a finite graph, bit state or event index as GTRCM's atomos,
a physical spacetime, a gravitational horizon or phenomenal experience.
"""
import random
import networkx as nx

def micro_event(graph, bits, target, source):
    assert graph.has_edge(target, source)
    n=len(graph)
    out=tuple(bits[j] if j!=target else bits[source] for j in range(n))+(bits[source],)
    new=graph.copy()
    new.add_edges_from(((n,source),(n,target)))
    return new,out

def grow(n,seed=20261024):
    assert n>=3
    edge_rng=random.Random(seed)
    direction_rng=random.Random(seed+123456)
    G=nx.Graph([(0,1),(1,2),(0,2)])
    bits=(0,1,0)
    for _ in range(3,n):
        u,v=edge_rng.choice(sorted(G.edges()))
        target,source=(u,v) if direction_rng.randrange(2)==0 else (v,u)
        G,bits=micro_event(G,bits,target,source)
    return G,bits

if __name__=="__main__":
    G,bits=grow(15)
    print("generated",G.number_of_nodes(),"vertices",G.number_of_edges(),"edges")
