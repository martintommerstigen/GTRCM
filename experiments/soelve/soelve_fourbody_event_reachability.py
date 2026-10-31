#!/usr/bin/env python3
"""Conditional four-way GTRCM event channel: actual reachability not mere detection.
REP/DER/NEG. Same graph return statistics, different four-body action spaces.
"""
import json
from collections import deque
from itertools import combinations
from pathlib import Path
from soelve_spectral_contact import adjacency

def four_body_event_masks(a):
    # One *possible* indivisible joint response: all four registers change.
    # This is a *chosen* mathematical event, not a universal law from P1a.
    return [sum(1 << i for i in group)
            for group in combinations(range(len(a)), 4)
            if all(a[i][j] for i, j in combinations(group, 2))]

def rank_mod_two(vectors):
    pivots={}
    for vec in vectors:
        v=vec
        while v:
            pivot=v.bit_length()-1
            if pivot in pivots:
                v^=pivots[pivot]
            else:
                pivots[pivot]=v
                break
    return len(pivots)

def explicit_reachable(masks,initial=0):
    # Zero-cost proof for GF(2) involutive event transitions by BFS.
    q=deque([initial]); seen={initial}
    while q:
        x=q.popleft()
        for mask in masks:
            y=x^mask
            if y not in seen:
                seen.add(y); q.append(y)
    return seen

def run(out='fourbody_reachability_results.json'):
    r={}
    for name in ['rook','shrikhande']:
        masks=four_body_event_masks(adjacency(name))
        rank=rank_mod_two(masks)
        reachable=explicit_reachable(masks)
        assert len(reachable)==2**rank
        assert all(int(x).bit_count()%2==0 for x in reachable)
        r[name]={'permitted_four_way_event_types':len(masks),
                 'independent_event_directions_GF2':rank,
                 'reachable_register_configurations':len(reachable)}
    assert r['rook']=={'permitted_four_way_event_types':8,
                       'independent_event_directions_GF2':7,
                       'reachable_register_configurations':128}
    assert r['shrikhande']=={'permitted_four_way_event_types':0,
                             'independent_event_directions_GF2':0,
                             'reachable_register_configurations':1}
    r['meaning']='Higher-order physically permitted interactions change actual accessible dynamics in this chosen finite model; geometry, F2 toggles, event availability and one-event grammar were imported, not generated.'
    Path(out).write_text(json.dumps(r,indent=2,ensure_ascii=False)+'\n')
    print('PASS: 8 possible collective events, rank 7, 128 reachable (rook)')
    print('PASS: 0 such events, rank 0, only initial state reachable (Shrikhande)')
    return r
if __name__=='__main__': run()
