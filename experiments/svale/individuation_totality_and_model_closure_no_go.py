#!/usr/bin/env python3
"""Two model-boundary no-gos in explicitly chosen finite representations.

1. Every individuation interacts with another does NOT force global connectedness.
2. A local projection of one closed reversible process need NOT inherit a closed law.

REP/DER/NEG; no physical law, no global set ontologically asserted.
"""
from itertools import combinations, permutations

def components(n, links):
    neighbors={i:set() for i in range(n)}
    for a,b in links:
        neighbors[a].add(b); neighbors[b].add(a)
    seen=set(); count=0
    for i in range(n):
        if i in seen: continue
        count+=1
        frontier=[i]
        while frontier:
            j=frontier.pop()
            if j in seen:continue
            seen.add(j)
            frontier.extend(neighbors[j]-seen)
    return count, min(map(len,neighbors.values()))

counts={}
witness=None
for n in range(2,7):
    all_edges=list(combinations(range(n),2))
    total=1<<len(all_edges)
    no_isolates=disconnected=0
    for bits in range(total):
        links=[edge for j,edge in enumerate(all_edges) if (bits>>j)&1]
        c, mindeg=components(n,links)
        if mindeg>=1:
            no_isolates+=1
            if c>1:
                disconnected+=1
                if witness is None:witness=(n,links)
    counts[n]=(total,no_isolates,disconnected)
assert witness is not None and witness[0]==4 and len(witness[1])==2 and len({a for e in witness[1] for a in e})==4, witness

states=list((a,b) for a in (0,1) for b in (0,1))
def lumpable(perm,coordinate):
    for i,j in combinations(range(4),2):
        if states[i][coordinate]==states[j][coordinate]:
            if states[perm[i]][coordinate]!=states[perm[j]][coordinate]:
                return False
    return True
classcounts={"both":0,"x_only":0,"y_only":0,"neither":0}
nonclosed=None
for p in permutations(range(4)):
    x,y=lumpable(p,0),lumpable(p,1)
    classcounts["both" if x and y else "x_only" if x else "y_only" if y else "neither"]+=1
    if not x and nonclosed is None:
        nonclosed=p

assert classcounts=={"both":4,"x_only":4,"y_only":4,"neither":12},classcounts
assert sum(classcounts.values())==24
# Canonical CNOT: x'=x xor y, y'=y. Same observable x but different next x.
cnot=tuple(states.index((x^y,y)) for x,y in states)
assert not lumpable(cnot,0) and lumpable(cnot,1)
assert states[cnot[0]][0]==0 and states[cnot[1]][0]==1 # (0,0), (0,1)

# Strict proper parthood of subsets: the maximal whole cannot have a proper super-part.
for n in range(1,7):
    whole=(1<<n)-1
    for x in range(1,whole):
        assert any((x&y)==x and x!=y for y in range(1,whole+1))
    assert not any((whole&y)==whole and whole!=y for y in range(1,whole+1))
print("EXACT FINITE GRAPH ENUMERATION: total, no isolated individuation, yet disconnected")
for n, row in counts.items():print(n,*row)
print("WITNESS",witness)
print("EXACT 4-STATE BIJECTION CLASSIFICATION",classcounts)
print("CNOT projection x-alone FAILS, y-alone PASSES",cnot)
print("PROPER-PART LOGIC: every nonwhole part has a superpart; whole itself cannot")
print("PASS: strict-part axiom cannot include totality; interacting parts may be disconnected; model restriction need not be dynamically closed")
