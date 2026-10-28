#!/usr/bin/env python3
"""Two mathematically distinct axes of GTRCM operational individuation, REP.

A. Active current contact pattern changes: role distinctions may grow OR shrink.
B. Allowed physical measurement repertoire expands on same pattern:
   indistinguishability equivalence can only refine, never merge.

The first is an automorphism-orbit proxy, not a universal definition of a subject.
"""
from itertools import combinations,permutations
from collections import Counter
def links(n):return tuple(combinations(range(n),2))
def canon(e):return (min(e),max(e))
def role_count(n,A):
    edges=set(A)
    autos=[p for p in permutations(range(n)) if
           {tuple(sorted((p[u],p[v]))) for u,v in edges}==edges]
    seen=set();count=0
    for i in range(n):
        if i in seen:continue
        count+=1
        seen.update(p[i] for p in autos)
    return count
n=5;E=links(n);FULL=(1<<len(E))-1
roles={}
for m in range(1<<len(E)):
    graph=[e for j,e in enumerate(E) if (m>>j)&1]
    roles[m]=role_count(n,graph)
    assert roles[m]==role_count(n,[e for j,e in enumerate(E) if (FULL^m)>>j&1])
chg=Counter();duality=0
for m in range(1<<len(E)):
    for j,e in enumerate(E):
        if m>>j &1:continue
        m1=m|(1<<j)
        # complement duality between (G,G+e) and (bar(G+e),bar(G))
        dual_old=FULL^m1;dual_new=FULL^m
        assert not (dual_old>>j&1) and (dual_new>>j&1)
        d=roles[m1]-roles[m]
        assert roles[dual_new]-roles[dual_old]==-d
        duality+=1
        chg['increase' if d>0 else 'decrease' if d<0 else 'same']+=1
assert chg=={'increase':1770,'decrease':1770,'same':1580}
print("PASS all 1024 active patterns, all 5120 one-link-actualization events")
print("ROLE CHANGES",dict(chg),"complement involution checks",duality)
print("THEOREM: number of added contacts is not a monotone measure of individuation")

# Same current world: richer physical probes must distinguish >= as much.
# For Frucht, returning to same marked site under a uniform walker is a probe.
# Enhanced probe includes accessible neighbors' independent return signatures.
edges12=[(0,1),(0,6),(0,7),(1,2),(1,7),(2,3),(2,8),(3,4),(3,9),
   (4,5),(4,9),(5,6),(5,10),(6,10),(7,11),(8,11),(8,9),(10,11)]
N=12;adj=[set() for _ in range(N)]
for i,j in edges12:adj[i].add(j);adj[j].add(i)
M=[[int(i==j) for j in range(N)] for i in range(N)]
closed=[]
for k in range(N):
    closed.append(tuple(M[i][i] for i in range(N)))
    M=[[sum(M[i][t] for t in adj[j]) for j in range(N)] for i in range(N)]
def count(sig):
    return len(set(sig))
before=[tuple(w[v] for w in closed) for v in range(N)]
after=[(before[v],tuple(sorted(tuple(closed[j][u] for j in range(5)) for u in adj[v])))
       for v in range(N)]
assert count(before)==11
assert count(after)==12
for i,j in combinations(range(N),2):
    if before[i]!=before[j]:
        assert after[i]!=after[j]
assert before[1]==before[10] and after[1]!=after[10]
print("PASS same current relation pattern, probe extension refines 11 to 12")
print("PROBE FOR SOURCE 1:",after[1][1])
print("PROBE FOR SOURCE 10:",after[10][1])
print("DER: bigger repertoire refines same-state relative identity; "
      "active physical reconfiguration can also merge distinct roles")
print("NOT a theory of intrinsic particles, probability amplitudes, Lorentz or Einstein")
