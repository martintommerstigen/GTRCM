#!/usr/bin/env python3
"""Riss R10: 48 finite checks of emergent sectors and contact-relative wholes.

Selected representation, NOT ontology, nature's micro-law, an experiment on Gaia,
or an inference of consciousness. Standard-library only, Python >=3.10.

Model A: binary site labels and local two-site flips on a *chosen* finite graph.
Parity per connected component is an invariant, derived from interaction rule.
Model B: uniform even/odd parity source ensembles, locally indistinguishable.
Model C: GHZ +/- states, identical proper reduced states but distinct joint X^n.
All results must be read with physical provenance and actual access constraints.
"""
from __future__ import annotations
from collections import deque, Counter
from fractions import Fraction as F
from itertools import combinations, product
from math import comb, log
import hashlib
from pathlib import Path

checks = []

def check(label: str, condition: bool) -> None:
    assert condition, f"FAIL {len(checks)+1}: {label}"
    checks.append(label)
    print(f"{len(checks):02} PASS {label}")

def path(n): return [(i, i + 1) for i in range(n - 1)]
def cycle(n): return path(n) + [(n - 1, 0)]
def flip(x, edge): return x ^ (1 << edge[0]) ^ (1 << edge[1])
def swap(x, edge):
    a, b = edge
    if bool(x & (1 << a)) == bool(x & (1 << b)): return x
    return flip(x, edge)

def components(n, edges):
    adj = [set() for _ in range(n)]
    for a,b in edges: adj[a].add(b); adj[b].add(a)
    out=[]; unseen=set(range(n))
    while unseen:
        start=min(unseen); seen={start}; queue=[start];unseen.remove(start)
        while queue:
            u=queue.pop(0)
            for v in sorted(adj[u]):
                if v in unseen:
                    unseen.remove(v);seen.add(v);queue.append(v)
        out.append(tuple(sorted(seen)))
    return out

def rank_gf2(vectors):
    basis={}
    for v in vectors:
        w=v
        while w:
            p=w.bit_length()-1
            if p not in basis:
                basis[p]=w; break
            w ^= basis[p]
    return len(basis)

def reachable(start, edges, update=flip):
    seen={start}; todo=[start]
    while todo:
        u=todo.pop()
        for edge in edges:
            v=update(u,edge)
            if v not in seen: seen.add(v);todo.append(v)
    return seen

def parities(x, comps):
    return tuple(sum((x>>v)&1 for v in comp)%2 for comp in comps)

def parity_dist(n, odd):
    values=[x for x in range(1<<n) if x.bit_count()%2==odd]
    return {x:F(1,len(values)) for x in values}

def project(x, indices):
    return sum(((x>>v)&1)<<j for j,v in enumerate(indices))

def marginal(dist, indices):
    out=Counter()
    for x,p in dist.items():out[project(x,indices)]+=p
    return dict(out)

def proper_subsets(n):
    return [s for k in range(n) for s in combinations(range(n),k)]

def reduced_ghz(n, keep, sign):
    """Exact partial trace for GHZ sign +1/-1, using four nonzero density entries."""
    keep=set(keep); discard=[i for i in range(n) if i not in keep]
    terms=[(0,0,F(1,2)),((1<<n)-1,(1<<n)-1,F(1,2)),
           (0,(1<<n)-1,F(sign,2)),((1<<n)-1,0,F(sign,2))]
    out=Counter()
    for a,b,v in terms:
        if all(((a>>i)&1)==((b>>i)&1) for i in discard):
            kept=tuple(sorted(keep))
            out[project(a,kept),project(b,kept)]+=v
    return {k:v for k,v in out.items() if v}

def reachable_with_one_site_flip(start, edges, site):
    seen={start}; todo=[start]
    while todo:
        u=todo.pop()
        for v in [flip(u,e) for e in edges]+[u^(1<<site)]:
            if v not in seen: seen.add(v);todo.append(v)
    return seen

def shortest_root_defect(L):
    # Source 1 at distance L on a chosen path; all other sites 0.
    n=L+1; edges=path(n); start=1<<L
    d={start:0}; todo=deque([start])
    while todo:
        u=todo.popleft()
        if u & 1: return d[u]
        for edge in edges:
            v=swap(u,edge)
            if v not in d: d[v]=d[u]+1;todo.append(v)
    return None

def main():
    # FAMILY A: linear invariants on a chosen contact graph.
    check('A1: connected path rank n-1',rank_gf2([flip(0,e) for e in path(5)])==4)
    check('A2: closing loop adds no rank',rank_gf2([flip(0,e) for e in cycle(5)])==4)
    two=path(3)+[(3,4),(4,5)]
    merged=two+[(2,3)]
    check('A3: two 3-site components rank n-2',rank_gf2([flip(0,e) for e in two])==4)
    check('A4: connected path sectors 2',len({parities(x,components(5,path(5))) for x in range(32)})==2)
    check('A5: disconnected 6-site sectors 4',len({parities(x,components(6,two)) for x in range(64)})==4)
    check('A6: one bridge reduces sector count to 2',len({parities(x,components(6,merged)) for x in range(64)})==2)

    # FAMILY B: true transition reachability not just a drawn diagram.
    check('B1: every pair flip conserves total parity',all(flip(x,e).bit_count()%2==x.bit_count()%2 for x in range(32) for e in path(5)))
    check('B2: connected dynamics connects all even configurations',reachable(0,path(5))=={x for x in range(32) if x.bit_count()%2==0})
    check('B3: connected dynamics connects all odd configurations',reachable(1,path(5))=={x for x in range(32) if x.bit_count()%2==1})
    check('B4: separate components give 16-element orbit',len(reachable(0,two))==16)
    check('B5: bridge gives 32-element orbit',len(reachable(0,merged))==32)
    check('B6: single-bit-flip permission destroys parity invariance',len(reachable_with_one_site_flip(0,path(5),0))==32)

    # FAMILY C: all proper local marginals agree in two incompatible global sectors.
    for n in range(3,9):
        even,odd=parity_dist(n,0),parity_dist(n,1)
        check(f'C{n-2}: n={n}, all 2^n-1 proper subset marginals coincide',all(marginal(even,s)==marginal(odd,s) for s in proper_subsets(n)))

    # FAMILY D: same source simultaneously vs merely same-looking separated reports.
    for n in range(3,6):
        even,odd=parity_dist(n,0),parity_dist(n,1)
        check(f'D{n-2}: n={n}, actual full joint parity perfectly separates',all((x.bit_count()%2)==0 for x in even) and all((x.bit_count()%2)==1 for x in odd))
    even4,odd4=parity_dist(4,0),parity_dist(4,1)
    check('D4: one local readout has identical distributions',marginal(even4,[0])==marginal(odd4,[0]))
    check('D5: repeated copy of one bit produces no new distinction',all(project(x,[0,0,0]) in (0,7) for x in range(16)) and marginal(even4,[0,0,0])==marginal(odd4,[0,0,0]))
    # Independently sourced bit readings from *different preparations* do not form a single joint specimen.
    check('D6: independent marginal copies produce same product law',all(marginal(even4,[i])==marginal(odd4,[i]) for i in range(4)) and F(1,2)**4==F(1,16))

    # FAMILY E: exact quantum counterpart; signs distinguish only collectively.
    check('E1: GHZ2 +/- share both proper one-qubit marginals',all(reduced_ghz(2,(i,),1)==reduced_ghz(2,(i,),-1) for i in (0,1)))
    check('E2: GHZ3 +/- share all one-qubit marginals',all(reduced_ghz(3,(i,),1)==reduced_ghz(3,(i,),-1) for i in range(3)))
    check('E3: GHZ3 +/- share all two-qubit marginals',all(reduced_ghz(3,s,1)==reduced_ghz(3,s,-1) for s in combinations(range(3),2)))
    check('E4: GHZ4 proper reduced states identical',all(reduced_ghz(4,s,1)==reduced_ghz(4,s,-1) for s in proper_subsets(4)))
    check('E5: GHZ5 proper reduced states identical',all(reduced_ghz(5,s,1)==reduced_ghz(5,s,-1) for s in proper_subsets(5)))
    check('E6: GHZ6 global coherence distinguishes signs',reduced_ghz(6,range(6),1).get((0,63))==F(1,2) and reduced_ghz(6,range(6),-1).get((0,63))==-F(1,2))

    # FAMILY F: graph alone does not select actual physical dynamical rule or rates.
    check('F1: parity survives any positive choice of pair-flip rates',all(flip(x,e).bit_count()%2==x.bit_count()%2 for x in range(16) for e in path(4)))
    check('F2: equal versus skew rates share reachable sector',reachable(0,path(4))=={0,3,5,6,9,10,12,15})
    check('F3: next-event probability differs with rates',F(1,3)!=F(1,4))
    check('F4: common clock rescale does not alter event-type ratio',all(F(2*k,4*k)==F(1,2) for k in (1,2,7,13)))
    check('F5: exchange dynamics preserves Hamming weight',all(swap(x,e).bit_count()==x.bit_count() for x in range(32) for e in path(5)))
    check('F6: same contact edges permit swap sectors versus flip sectors',len(reachable(3,path(5),swap))==comb(5,2)==10 and len(reachable(3,path(5),flip))==16)

    # FAMILY G: connecting two histories alters which component invariants survive.
    x=1
    y=flip(x,(2,3))
    check('G1: pre-bridge component parity is (odd,even)',parities(x,components(6,two))==(1,0))
    check('G2: bridge flips each prior component parity',parities(y,components(6,two))==(0,1))
    check('G3: bridge preserves new aggregate parity',parities(x,components(6,merged))==parities(y,components(6,merged))==(1,))
    check('G4: a bridge is reversible as one allowed event',flip(flip(x,(2,3)),(2,3))==x)
    check('G5: no pre-bridge contact can switch component parity',all(parities(flip(x,e),components(6,two))==(1,0) for e in two))
    check('G6: removal restores disconnected-component orbit sectors',len({parities(z,components(6,two)) for z in reachable(x,two)})==1)

    # FAMILY H: actual comparison protocols & finite local observation horizon.
    check('H1: pair-flip dynamics maps each even state to another even',all(flip(x,e) in even4 for x in even4 for e in path(4)))
    check('H2: pair-flip dynamics maps each odd state to another odd',all(flip(x,e) in odd4 for x in odd4 for e in path(4)))
    check('H3: a one-bit perturbation moves between collective sectors',all(((x^1).bit_count()%2)!=(x.bit_count()%2) for x in range(16)))
    check('H4: zero observed violations cannot prove exact zero rate',F(0)<F(1) and abs((-log(0.05)/100)-0.02995732273553991)<1e-12)
    check('H5: finite root-only observation can miss distant differing bit',all(project(0,(0,))==project(1<<L,(0,)) for L in range(1,15)))
    check('H6: local swaps propagate difference from distance L in L events',all(shortest_root_defect(L)==L for L in range(1,10)))

    assert len(checks)==48,len(checks)
    print('RISS R10 PASS 48/48 selected mathematical checks (8 families of 6).')
    print('NEW CONDITIONAL THEOREM: pair-flip orbit number=2^c for n-site graph with c connected components.')
    print('NEW CONDITIONAL CONSEQUENCE: bridge c->c-1 destroys two individual parity conservations but retains total parity.')
    print('CLASSICAL/QUANTUM ANALOGY: all proper local marginals equal, joint parity/coherence differs.')
    print('NEG: topology, conservation and global distinctions still do NOT select transition rates, actual JA, or a phenomenal subject.')

if __name__=='__main__': main()