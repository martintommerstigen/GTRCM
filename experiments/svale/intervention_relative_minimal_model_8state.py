#!/usr/bin/env python3
"""Two reversible, connected physical action laws each separately compressible,
but joint accessible-action repertoire demands larger model closure.

Enumerated 8-cycles and physically controlled action bit; all finite REP.
"""
from itertools import permutations,combinations,product
from collections import Counter
N=8
X=range(N);h=lambda s:s&1
def norm(vec):
    d={};out=[]
    for v in vec:
        if v not in d:d[v]=len(d)
        out.append(d[v])
    return tuple(out)
def is_cycle(F):
    j=0;seen=set()
    while j not in seen:
        seen.add(j);j=F[j]
    return len(seen)==N and j==0
def close(actions):
    part=norm([h(i) for i in X])
    for j in range(9):
        newer=norm([(part[i],)+tuple(part[F[i]] for F in actions) for i in X])
        if newer==part:return part,j
        part=newer
    raise AssertionError("unclosed")
def closed(part,acts):
    return all(part[i]!=part[k] or all(part[F[i]]==part[F[k]] for F in acts)
               for i in X for k in X)
groups=Counter();classes={2:[],4:[],8:[]}
for F in permutations(X):
    if is_cycle(F):
        q,d=close((F,))
        n=len(set(q))
        groups[n]+=1
        classes.setdefault(n,[]).append((F,q))
assert groups=={2:144,4:288,8:4608}
# Seek two real reversible 8-cycles, both h-completion size 4,
# but both available operations force size 8.
witness=None
for (F,pa),(G,pb) in combinations(classes[4],2):
    both,depth=close((F,G))
    if len(set(both))>4:
        witness=(F,G,pa,pb,both,depth)
        break
assert witness,witness
F,G,pa,pb,both,depth=witness
assert len(set(both))==8
assert closed(pa,(F,)) and closed(pb,(G,))
assert not closed(pa,(G,)) or not closed(pb,(F,))
# Test controllable physical action register a in {0,1}.
# Combined world (s,a) -> (F_a(s), a) is globally reversible.
forward=lambda s,a: (F[s],a) if a==0 else (G[s],a)
invF=[0]*8;invG=[0]*8
for i,v in enumerate(F):invF[v]=i
for i,v in enumerate(G):invG[v]=i
backward=lambda s,a: (invF[s],a) if a==0 else (invG[s],a)
assert all(backward(*forward(s,a))==(s,a) for s,a in product(X,(0,1)))
# Also physical action bits permit arbitrary finite different action words;
# use all 2^4 words and all 8 states, verify joint-state prediction by common q.
for acts in product((0,1),repeat=4):
    for s in X:
        t=s
        for a in acts:
            t=forward(t,a)[0]
        for v in X:
            if both[v]==both[s]:
                w=v
                for a in acts:
                    w=forward(w,a)[0]
                assert h(t)==h(w)
print("CONNECTED 8-CYCLE CLASS COUNTS",dict(groups))
print("F",F,"F-CLOSED BLOCKS",len(set(pa)))
print("G",G,"G-CLOSED BLOCKS",len(set(pb)))
print("COMMON ACTION-REPERTOIRE CLOSED BLOCKS",len(set(both)),"DEPTH",depth)
print("REVERSIBLE PHYSICAL ACTION-CONTROL WORLDSTATES",8*2)
print("ALL 16 ACTION WORDS OF LENGTH FOUR FROM EIGHT PREPS",16*8)
print("PASS: two individually 4-class models need 8 classes if both intervention regimes physically available")
