#!/usr/bin/env python3
"""Inger Lise, 2026-10-26: exact graph-gradient error correction audit.
REP/DER/NEG only. All clocks, state matching, graph and fault bounds assumed.
No probability model or global clock. Standard-library Python.
"""
from fractions import Fraction as Q
from itertools import combinations
from random import Random


def edges_complete(n):
    return list(combinations(range(n), 2))


def mincut(n, edges):
    if n < 2:
        raise ValueError('n must be at least 2')
    best = len(edges)
    # nontrivial cuts are determined up to complements; keep vertex 0 in side A.
    for mask in range(1 << (n - 1)):
        side = {0} | {i+1 for i in range(n-1) if mask & (1 << i)}
        if len(side) == n:
            continue
        best = min(best, sum((a in side) != (b in side) for a,b in edges))
    return best


def connected(n, edges):
    seen={0}
    while True:
        new=seen|{v for a,b in edges for u,v in [(a,b),(b,a)] if u in seen}
        if new==seen: return len(seen)==n
        seen=new


def readings(phi, edges):
    return tuple(phi[b]-phi[a] for a,b in edges)


def reconstructed(n, edges, values, tree):
    """Try solving observations on a selected spanning tree; return None if disconnected."""
    known={0:Q(0)}
    while True:
        changed=False
        for idx in tree:
            a,b=edges[idx]; y=values[idx]
            if a in known and b not in known:
                known[b]=known[a]+y; changed=True
            elif b in known and a not in known:
                known[a]=known[b]-y; changed=True
        if not changed:
            break
    return tuple(known[i] for i in range(n)) if len(known)==n else None


def candidate_distances(n,edges,values):
    """Independent candidate search: infer phi from all (n-1)-edge subsets."""
    candidates={}
    for t in combinations(range(len(edges)),n-1):
        phi=reconstructed(n,edges,values,t)
        if phi is not None:
            mismatches=sum(a!=b for a,b in zip(readings(phi,edges),values))
            candidates[phi]=min(mismatches,candidates.get(phi,len(edges)+1))
    return candidates


def exhaustive_graph_cuts():
    counts={}
    for n in range(2,6):
        all_edges=edges_complete(n)
        tally={}
        for mask in range(1<<len(all_edges)):
            e=[x for j,x in enumerate(all_edges) if (mask>>j)&1]
            lam=mincut(n,e)
            assert (lam>0)==connected(n,e)
            tally[lam]=tally.get(lam,0)+1
        assert sum(tally.values())==(1<<len(all_edges))
        counts[n]=dict(sorted(tally.items()))
    # Complete K4 supports correcting 1 unknown corrupted edge, K5 also 1.
    assert mincut(4,edges_complete(4))==3
    assert mincut(5,edges_complete(5))==4
    print('GRAPH CUT CHECK PASS',counts)


def exact_examples():
    triangle=edges_complete(3)
    phi_a=(Q(0),Q(0),Q(0))
    phi_b=(Q(0),Q(1),Q(1))
    y=(Q(1),Q(0),Q(0))
    assert sum(x!=z for x,z in zip(readings(phi_a,triangle),y))==1
    assert sum(x!=z for x,z in zip(readings(phi_b,triangle),y))==1
    assert mincut(3,triangle)==2
    print('TRIANGLE AMBIGUITY PASS',phi_a,phi_b,y)

    e=edges_complete(4)
    phi=(Q(0),Q(2),Q(5),Q(9))
    y=list(readings(phi,e));y[0]+=7
    c=candidate_distances(4,e,y)
    best=min(c.values())
    winners={k for k,v in c.items() if v==best}
    assert (best,winners)==(1,{phi})
    print('K4 SINGLE-FAULT RECOVERY PASS',dict(zip(e,y)),phi,best,'candidates',len(c))

    # No static, state-matched q: any finite set of edge readings can be
    # manufactured by separate phi^(j) with ZERO channel error.
    states=[]
    for (a,b),val in zip(e,y):
        current=[Q(0)]*4
        current[b]=val
        assert current[b]-current[a]==val
        states.append(tuple(current))
    assert len(set(states))>=2
    print('INVASIVE HISTORY ALIAS PASS: the same readings have a zero-fault evolving-state realization')


def randomized():
    rng=Random(20261026)
    for n,N in [(4,500),(5,150)]:
        e=edges_complete(n)
        for _ in range(N):
            phi=tuple([Q(0)]+[Q(rng.randint(-12,12),rng.randint(1,9)) for _ in range(n-1)])
            y=list(readings(phi,e))
            j=rng.randrange(len(e))
            error=Q(rng.randint(1,9),rng.randint(1,6))*rng.choice([-1,1])
            y[j]+=error
            cand=candidate_distances(n,e,y)
            minima=min(cand.values())
            best={q for q,d in cand.items() if d==minima}
            assert minima==1 and best=={phi},(n,phi,j,cand)
        print('EXACT SINGLE-FAULT DECODING PASS',n,N)


def main():
    exhaustive_graph_cuts()
    exact_examples()
    randomized()
    print('ALL PASS (assumed static common state; dynamic case is not decodable without added bounds)')

if __name__=='__main__': main()
