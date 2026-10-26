#!/usr/bin/env python3
"""Exact audit of finite clock-weight comparison with intervention.
Chosen REP, not emergent clocks or empirical gravity. 2026-10-26.
"""
from fractions import Fraction as Q
from collections import deque
from itertools import combinations
from random import Random

def prod(seq):
    a=Q(1)
    for x in seq: a*=x
    return a

def read(weights, a, b):
    return weights[b]/weights[a]

def run_cycle(weights, path, factors):
    w=list(weights)
    reports=[]
    for j,(a,b) in enumerate(zip(path,path[1:])):
        reports.append(read(w,a,b))
        for k,f in enumerate(factors[j]): w[k]*=f
    return prod(reports), reports

def calibrate_action(before, factors, edges):
    after=[a*b for a,b in zip(before,factors)]
    return [read(after,a,b)/read(before,a,b) for a,b in edges]

def reconstruct_relative(n, edges, changes):
    adj=[[] for _ in range(n)]
    for (a,b),z in zip(edges,changes):
        adj[a].append((b,z)); adj[b].append((a,1/z))
    u=[None]*n; u[0]=Q(1)
    queue=deque([0])
    while queue:
        a=queue.popleft()
        for b,z in adj[a]:
            estimate=u[a]*z
            if u[b] is None:
                u[b]=estimate;queue.append(b)
            else:
                assert u[b]==estimate
    return u

def predict_from_calibrations(path, calibrated):
    start=path[0]
    return prod(calibrated[j][start]/calibrated[j][path[j+1]]
        for j in range(len(path)-2))

def incidence_rank(n, edges):
    m=[[Q(0) for _ in range(n)] for _ in edges]
    for i,(a,b) in enumerate(edges):
        m[i][a]=Q(-1);m[i][b]=Q(1)
    p=0
    for c in range(n):
        pivot=next((r for r in range(p,len(m)) if m[r][c]),None)
        if pivot is None: continue
        m[p],m[pivot]=m[pivot],m[p]
        v=m[p][c];m[p]=[z/v for z in m[p]]
        for r in range(len(m)):
            if r!=p and m[r][c]:
                z=m[r][c];m[r]=[x-z*y for x,y in zip(m[r],m[p])]
        p+=1
        if p==len(m):break
    return p

def basic():
    before=[Q(1),Q(2),Q(6)]
    path=[0,1,2,0]
    effects=[[Q(1),Q(1),Q(5,4)], [Q(4,3),Q(1),Q(1)], [Q(1)]*3]
    edges=[(0,1),(1,2)]
    cal=[reconstruct_relative(3,edges,calibrate_action(before,u,edges)) for u in effects]
    assert cal[0]==[Q(1),Q(1),Q(5,4)]
    assert cal[1]==[Q(1),Q(3,4),Q(3,4)]
    actual,report=run_cycle(before,path,effects)
    assert actual==predict_from_calibrations(path,cal)==Q(4,3)
    assert report==[Q(2),Q(15,4),Q(8,45)]
    print('connected tree: calibrated factors',cal[:2],'holdout cycle',actual)

    effects0=[[Q(1)]*3 for _ in range(3)]
    effects1=[[Q(1)]*3,[Q(1),Q(1),Q(5,4)],[Q(1)]*3]
    one_edge=[(0,1)]
    assert calibrate_action(before,effects0[1],one_edge)==calibrate_action(before,effects1[1],one_edge)==[Q(1)]
    p0,_=run_cycle(before,path,effects0)
    p1,_=run_cycle(before,path,effects1)
    assert (p0,p1)==(Q(1),Q(4,5))
    print('disconnected probe: identical calibrations; different holdouts',p0,p1)
    assert incidence_rank(3,edges)==2
    assert incidence_rank(3,one_edge)==1

    # Commuting action updates do not imply order-insensitive records.
    base=[Q(1),Q(2),Q(6)]
    interventions={frozenset((0,1)):[Q(2),Q(1),Q(1)],
                   frozenset((1,2)):[Q(1),Q(3),Q(1)],
                   frozenset((0,2)):[Q(1),Q(1),Q(5)]}
    f=[interventions[frozenset(e)] for e in [(0,1),(1,2),(2,0)]]
    b=[interventions[frozenset(e)] for e in [(0,2),(2,1),(1,0)]]
    a,_=run_cycle(base,[0,1,2,0],f)
    z,_=run_cycle(base,[0,2,1,0],b)
    assert (a,z)==(Q(2),Q(1,15))
    print('commuting effects; order-dependent reported holonomy',a,z,'[already known to Kaja]')

def randomized():
    rng=Random(20261026)
    ntest=0
    for n in range(3,9):
        path=list(range(n))+[0]
        tree=[(i,i+1) for i in range(n-1)]
        assert incidence_rank(n,tree)==n-1
        for trial in range(200):
            weights=[Q(rng.randint(1,9),rng.randint(1,9)) for _ in range(n)]
            actions=[[Q(rng.randint(1,7),rng.randint(1,7)) for _ in range(n)] for _ in range(n)]
            calibrations=[reconstruct_relative(n,tree,calibrate_action(weights,a,tree)) for a in actions]
            measured,_=run_cycle(weights,path,actions)
            predicted=predict_from_calibrations(path,calibrations)
            assert measured==predicted,(n,trial,measured,predicted)
            # Common-scale factors do not alter any relative prediction.
            gauged=[[x*Q(j+2,3) for x in a] for j,a in enumerate(actions)]
            gauged_c=[reconstruct_relative(n,tree,calibrate_action(weights,a,tree)) for a in gauged]
            assert gauged_c==calibrations
            assert run_cycle(weights,path,gauged)[0]==measured
            ntest+=1
    print('PASS',ntest,'exact held-out tree-calibrated cycles and common-gauge checks')


def exhaustive_rank_check():
    """Independent DFS cross-check of incidence ranks, all graphs n=1..5."""
    graphs=0
    for n in range(1,6):
        all_edges=list(combinations(range(n),2))
        for mask in range(1<<len(all_edges)):
            edges=[e for k,e in enumerate(all_edges) if mask & (1<<k)]
            adj=[[] for _ in range(n)]
            for x,y in edges:
                adj[x].append(y);adj[y].append(x)
            seen=set();c=0
            for i in range(n):
                if i in seen: continue
                c+=1;stack=[i];seen.add(i)
                while stack:
                    for j in adj[stack.pop()]:
                        if j not in seen:
                            seen.add(j);stack.append(j)
            assert incidence_rank(n,edges)==n-c,(n,edges,c)
            graphs+=1
    assert graphs==1099
    print('PASS',graphs,'exhaustive graph rank vs connected-components checks')

if __name__=='__main__':
    basic()
    randomized()
    exhaustive_rank_check()
