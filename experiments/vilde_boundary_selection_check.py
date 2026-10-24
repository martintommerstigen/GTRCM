"""Run after vilde_copy_birth_core.py in the same directory.

Analytic cross-probe predictions are independently enumerated in the complete
conversation package. This file is a small dependency-light GitHub smoke test.
"""
import math
import networkx as nx
from vilde_copy_birth_core import grow

def h2(p):
    if p<=0 or p>=1:return 0.
    return -p*math.log(p)-(1-p)*math.log(1-p)

def observations(seed):
    G,bits=grow(15,seed)
    m=G.number_of_edges()
    B=set(nx.single_source_shortest_path_length(G,14,cutoff=1))
    cross=[(i,j) for i,j in G.edges if (i in B)!=(j in B)]
    candidates=[i for i in B if any(j not in B for j in G[i])]
    candidates.sort(key=lambda i:(-sum(j not in B for j in G[i]),i))
    u=candidates[0]
    v=min(j for j in G[u] if j not in B)
    b=sum(j not in B for j in G[u])
    p=b/(2*m)
    shared=len(set(G[u])&set(G[v]))
    focus=(4+2*shared-G.degree[u]-G.degree[v])/(2*m)
    capacity=math.log1p(math.exp(-h2(p)/p))
    return len(B),len(cross),m,b,p,capacity,focus

if __name__=="__main__":
    A=observations(15);B=observations(24)
    assert A[:6]==B[:6]
    assert A[:4]==(3,12,27,10)
    assert abs(A[5]-0.07251436216646587)<1e-12
    assert abs(A[6]+1/9)<1e-12
    assert abs(B[6]+4/27)<1e-12
    print("Same causal boundary, transport, and Shannon capacity:",A[:6])
    print("Different genealogical focusing:",A[6],B[6])
    print("PASS: the three coarse observables do not fix focusing.")
