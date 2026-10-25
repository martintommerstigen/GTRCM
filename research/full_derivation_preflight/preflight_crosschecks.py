#!/usr/bin/env python3
"""Independent exact checks of Kaja GF2 observability and Tuva's Rook/Shrikhande
four-vertex parity. Standard-library mathematics, NOT original author scripts
or empirical / ontological GTRCM GEN.
"""
from itertools import product, permutations, combinations
from collections import Counter
from fractions import Fraction
import json
from pathlib import Path

parity=lambda x:x.bit_count()&1
def span(vectors):
    s={0}
    for a in vectors:s|={v^a for v in tuple(s)}
    return s
def rank(vectors):
    return len(span(vectors)).bit_length()-1
def pullback(T,g):
    ans=0
    for i,row in enumerate(T):
        if (g>>i)&1:ans^=row
    return ans

invertible=[T for T in product(range(8),repeat=3) if rank(T)==3]
assert len(invertible)==168
hist=Counter();total=0
for T in invertible:
    for g in range(1,8):
        a=[g];a.append(pullback(T,a[-1]));a.append(pullback(T,a[-1]))
        hist[rank(a)]+=1
        for h in range(1,8):
            targets={tuple(parity(y&x) for y in a):set() for x in range(8)}
            for x in range(8):targets[tuple(parity(y&x) for y in a)].add(parity(h&x))
            assert all(len(p)==1 for p in targets.values()) == (h in span(a))
            total+=1
assert hist=={1:168,2:336,3:672} and total==8232

vertices=[(a,b) for a in range(4) for b in range(4)]
rookedges=set(); shrikedges=set()
shrik={(1,0),(3,0),(0,1),(0,3),(1,1),(3,3)}
for i,j in combinations(range(16),2):
    u,v=vertices[i],vertices[j]
    if u[0]==v[0] or u[1]==v[1]:rookedges.add((i,j))
    if ((v[0]-u[0])%4,(v[1]-u[1])%4) in shrik:shrikedges.add((i,j))
assert len(rookedges)==len(shrikedges)==48
pairs=list(combinations(range(4),2))
def count_patterns(edges):
    counts=Counter()
    for t in permutations(range(16),4):
        mask=sum((int(tuple(sorted((t[i],t[j]))) in edges)<<k)
                 for k,(i,j) in enumerate(pairs))
        counts[mask]+=1
    return counts
A,D=count_patterns(rookedges),count_patterns(shrikedges)
assert sum(A.values())==sum(D.values())==43680
assert all(A[m]-D[m]==192*(-1)**m.bit_count() for m in range(64))
proper=0
for n in range(6):
    for inds in combinations(range(6),n):
        left=Counter();right=Counter()
        for mask,val in A.items():left[tuple((mask>>i)&1 for i in inds)]+=val
        for mask,val in D.items():right[tuple((mask>>i)&1 for i in inds)]+=val
        assert left==right
        proper+=1
assert proper==63 and (A[63]//24,D[63]//24)==(8,0)
TV=Fraction(sum(abs(A[m]-D[m]) for m in range(64)),2*43680)
assert TV==Fraction(64,455)

result={"status":"PASS",
 "kind":"Independent finite mathematical checks, not original code reruns or physics GEN",
 "kaja":{"invertible_maps":168,"sensor_pairs":sum(hist.values()),
         "checks":total,"rank_histogram":dict(sorted(hist.items()))},
 "tuva":{"fourtuples":43680,"patterns":64,"proper_marginals_equal":proper,
         "K4_rook":8,"K4_shrikhande":0,
         "difference":"192*(-1)^popcount(s)","total_variation":"64/455"},
 "limitations":["prespecified GF2 space and two named graphs",
                "not an Eira experiment reproduction",
                "no physical or fundamental law generation"]}
print(json.dumps(result,indent=2))
Path(__file__).with_name("preflight_crosschecks_results.json").write_text(
    json.dumps(result,indent=2)+"\n",encoding="utf-8")
