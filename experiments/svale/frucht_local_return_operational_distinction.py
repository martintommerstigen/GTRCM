#!/usr/bin/env python3
"""Physically probe-relative individuation: Frucht graph, known 1939 construction.

MODEL assumptions: 12 mathematically presented contact sites (not ontic things),
18 undirected relation channels, memory-bearing random walker, preparable
start/return mark and terminal comparison. 'Infinite spectral equality'
proved via finite Cayley-Hamilton recurrence; experimental access is NOT free.

Frucht is asymmetric, cubic, yet two sites have identical all-length random
walk return probabilities; following a permitted contact to neighbors and
comparing their returns splits them. Standard graph mathematics, GTRCM use only.
"""
from itertools import permutations
from collections import Counter
n=12
E=[(0,1),(0,6),(0,7),(1,2),(1,7),(2,3),(2,8),(3,4),(3,9),
   (4,5),(4,9),(5,6),(5,10),(6,10),(7,11),(8,11),(8,9),(10,11)]
assert len(E)==18
adj=[set() for _ in range(n)]
for u,v in E:
    adj[u].add(v);adj[v].add(u)
assert all(len(a)==3 for a in adj)
assert len(set(tuple(sorted(a)) for a in adj))==12

# Verify automorphism group exactly (no primitive vertex labels survive):
# Search all adjacency-compatible completions, pruning at every mapped pair.
autos=[]
def extend(mapping,used):
    if len(mapping)==n:
        autos.append(tuple(mapping[i] for i in range(n)))
        return
    def key(v):
        return (-sum(u in mapping for u in adj[v]),v)
    v=min((i for i in range(n) if i not in mapping),key=key)
    for w in range(n):
        if w in used:continue
        if all(((u in adj[v])==(mapping[u] in adj[w]))
               for u in mapping):
            mapping[v]=w
            extend(mapping,used|{w})
            del mapping[v]
extend({},set())
assert len(autos)==1 and autos[0]==tuple(range(n))

# Closed walks W_k(v)=(A^k)_{vv}, all exact integers.
# From finite 12x12 A and Cayley-Hamilton, equal for k=0...11
# => equal for all k>=0 because the same monic degree-12 polynomial
# gives the same diagonal recurrence on both slots.
M=[[int(i==j) for j in range(n)] for i in range(n)]
walks=[]
for k in range(12):
    walks.append(tuple(M[i][i] for i in range(n)))
    M=[[sum(M[i][h] for h in adj[j]) for j in range(n)] for i in range(n)]
sigs={v:tuple(w[v] for w in walks) for v in range(n)}
classes={}
for v,sig in sigs.items():
    classes.setdefault(sig,[]).append(v)
groups=sorted(tuple(verts) for verts in classes.values())
assert len(groups)==11,groups
ambiguous=[g for g in groups if len(g)==2]
assert ambiguous==[(1,10)],ambiguous
print("Frucht 12-situations, 18 channels, all degree3")
print("AUTOMORPHISM COUNT",len(autos),"-> 12 relational role orbits")
print("ALL-LENGTH RETURN-WALK SPECTRAL CLASSES",len(groups))
print("COSPECTRAL BUT NONAUTOMORPHIC",ambiguous)

# The first distinguishable one-hop interaction asks about a physically
# accessible neighboring channel's own observed return-walk statistics.
# Neighbors can be contacted from the designated site; their returns
# require a new prepared anchor, memory, transport, and re-comparison.
min_k=None
for k in range(12):
    neigh=lambda v:tuple(sorted(tuple(walks[j][u] for j in range(k+1))
                                for u in adj[v]))
    if neigh(1)!=neigh(10):
        min_k=k
        print("FIRST ACCESSIBLE NEIGHBOR PROBE DISTINGUISHES AT POWER",k)
        print("neighbor signatures at 1:",neigh(1))
        print("neighbor signatures at 10:",neigh(10))
        break
assert min_k is not None
# Return probability in 3-regular physical random walk = W_k(v)/3**k;
# all equal for site 1,10, independent of k, under this protocol.
for k in range(12):assert walks[k][1]==walks[k][10]
print("PASS: all 12 closed-walk base cases equal, hence all k via CH")
print("PASS: a richer physical probe distinguishes the pair, without new ontic labels")
print("NOT established: that these are conscious experiencers, or real particle states")
