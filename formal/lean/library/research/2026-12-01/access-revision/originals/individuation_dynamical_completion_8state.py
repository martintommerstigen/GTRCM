#!/usr/bin/env python3
"""Exact 8-state audit: smallest dynamically closed completion of selected probes.
The full finite state set, deterministic bijection F and probes are ASSUMED REP.
All future strings are mathematical counterfactual calculations, never a past/future
ontic container. Physically working participant must produce current records.
"""
from itertools import permutations
from collections import Counter
import json

N=8
X=list(range(N))
# first, second, third projection bits; these are analytic REPs
def bit(i,j):return (i>>j)&1
h0=tuple(bit(i,0) for i in X)
h1=tuple(bit(i,1) for i in X)
h2=tuple(bit(i,2) for i in X)
pair=tuple((h0[i],h1[i]) for i in X)
allh=(h0,h1,h2,pair)
def normalize(v):
    ids={};out=[]
    for x in v:
        if x not in ids:ids[x]=len(ids)
        out.append(ids[x])
    return tuple(out)
def signature(F,h,k,backward=False):
    # current bit plus k successive computed future (or retrospective) bits
    inv=[0]*N
    if backward:
        for i,j in enumerate(F):inv[j]=i
    T=inv if backward else F
    out=[]
    for i in X:
        z=i
        vals=[]
        for j in range(k+1):
            vals.append(h[z]);z=T[z]
        out.append(tuple(vals))
    return normalize(out)
def closure(F,h):
    old=normalize(h)
    for k in range(N+1):
        p=signature(F,h,k)
        if p==old and k>0:
            return p,k-1
        old=p
    raise Exception("failed bounded closure")
def is_quotient(F,partition):
    return all(partition[i]!=partition[j] or partition[F[i]]==partition[F[j]]
               for i in X for j in X)
def first_order(F,h):
    return is_quotient(F,normalize(h))
def history_length(F,h,limit=N):
    # x_t sequence of currently retained bits from current back k readings.
    # This is a physical POSSIBILITY ONLY if registers and source's continuation exist.
    for k in range(limit+1):
        p=signature(F,h,k,backward=True)
        if all(p[i]!=p[j] or h[F[i]]==h[F[j]] for i in X for j in X):
            return k
    return None

dist=Counter(); rounds=Counter(); past=Counter(); unique_examples={}
join_det=0; both_closed=0; first_closed=0; both_h0h1=0; max_past=(-1,None)
distinct_partition_pairs=Counter()
for p in permutations(X):
    cl,depth=closure(p,h0)
    assert is_quotient(p,cl)
    assert all(cl[i]!=cl[j] or h0[i]==h0[j] for i in X for j in X)
    # minimality among all quotients refining h0:
    # for a closed quotient Q, h(F^j) is Q-measurable, hence cl is no finer.
    size=len(set(cl))
    dist[size]+=1; rounds[depth]+=1
    l=history_length(p,h0)
    assert l is not None
    past[l]+=1
    if l>max_past[0]:max_past=(l,p)
    unique_examples.setdefault(str(size),list(p))
    a=first_order(p,h0);b=first_order(p,h1)
    if a:first_closed+=1
    if a and b:
        both_closed+=1
        assert first_order(p,pair)
        join_det+=1
    clpair,depthpair=closure(p,pair)
    distinct_partition_pairs[(size,len(set(clpair)))]+=1
    assert is_quotient(p,clpair)
assert sum(dist.values())==40320
assert join_det==both_closed
# Every reversible deterministic source has a finite observable-history
# length that predicts h(F(x)) given all past h(F^-j(x)), but recording costs.
assert sum(past.values())==40320
print("TOTAL",sum(dist.values()))
print("MINIMUM CLOSED STATE-COUNT FOR 1 SELECTED BIT",dict(sorted(dist.items())))
print("MAX FORWARD REFINEMENT DEPTH",max(rounds),"DISTRIBUTION",dict(sorted(rounds.items())))
print("PHYSICALLY REQUIRED BACKWARD RECORD LENGTH (IF ACCESSIBLE)",dict(sorted(past.items())))
print("MAX MEMORY LOOKBACK",max_past[0],max_past[1])
print("SINGLE BIT AUTONOMOUS",first_closed,"BOTH SINGLE BITS AUTONOMOUS",both_closed,"JOIN CLOSED",join_det)
print("JOINT PROJECTION DIVERGENCE", {str(k):v for k,v in sorted(distinct_partition_pairs.items())})
print("EXAMPLES",unique_examples)
print("PASS: finite model-completion theorem + deterministic join closure, exhaustive 8! bijections")
