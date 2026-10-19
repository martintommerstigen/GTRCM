#!/usr/bin/env python3
"""Dynamic observability of one active GF2 meter (REP/DER/NEG; not GEN).
Checks every invertible 3x3 GF2 update, every nonzero sensor and target.
Python 3.10+, standard library only.
"""
from itertools import product
from collections import Counter
import json

X=tuple(range(8))
p=lambda z:z.bit_count()%2

def space(gens):
    q={0}
    for g in gens:q|={x^g for x in tuple(q)}
    return q

def rank(gens):return len(space(gens)).bit_length()-1

def world_step(rows,x):
    return sum(p(row&x)<<i for i,row in enumerate(rows))

def pullback(rows,g):
    q=0
    for i,row in enumerate(rows):
        if (g>>i)&1:q^=row
    return q

def probes(rows,g,N):
    seen=[]
    for _ in range(N):
        seen.append(g)
        g=pullback(rows,g)
    return seen

def distinguish(rows,g,h):
    reading=probes(rows,g,3)
    sig={x:tuple(p(mask&x) for mask in reading) for x in X}
    return all(sig[x]!=sig[y] or p(h&x)==p(h&y)
               for x in X for y in X)

def instrument_step(x,m,rows=(2,4,1)):
    return world_step(rows,x),m^p(x&1)

def run():
    cycle=(2,4,1)
    identity=(1,2,4)
    swap=(2,1,4)
    assert probes(cycle,1,3)==[1,2,4]
    assert rank(probes(cycle,1,3))==3
    assert 7 in space(probes(cycle,1,3))
    assert rank(probes(identity,1,3))==1
    assert rank(probes(swap,1,3))==2
    assert not distinguish(identity,1,7)
    assert not distinguish(swap,1,7)
    assert distinguish(cycle,1,7)
    for x in X:
        for m in (0,1):
            y,z=x,m
            for _ in range(3):y,z=instrument_step(y,z)
            assert y==x and z==(m^p(7&x))
    matrices=[T for T in product(range(8),repeat=3) if rank(T)==3]
    assert len(matrices)==168
    distribution=Counter()
    tested=0
    for T in matrices:
        for sensor in range(1,8):
            q=probes(T,sensor,3)
            distribution[rank(q)]+=1
            assert rank(q)==rank(probes(T,sensor,7))
            assert len({tuple(p(a&x) for a in q) for x in X})==2**rank(q)
            for target in range(1,8):
                assert (target in space(q))==distinguish(T,sensor,target)
                tested+=1
    assert tested==8232
    assert distribution=={1:168,2:336,3:672},distribution
    start=1
    assert (start&1)==1 and (world_step(cycle,start)&1)==0
    assert world_step(cycle,world_step(cycle,world_step(cycle,start)))==start
    result={
        "status":"REP/DER/NEG; not GTRCM-GEN or physical validation",
        "invertible_maps":168,"map_sensor_pairs":1176,
        "map_sensor_target_checks":tested,
        "observable_rank_distribution":dict(sorted(distribution.items())),
        "cycle_three_sensor_pullbacks":probes(cycle,1,3),
        "world_returns_after_three_couplings":True,
        "single_internal_meter_stores_initial_parity_after_three":True,
        "warning":"Full observability does not guarantee viability along the probe path."
    }
    print("PASS: 168 invertible GF2 updates; 1176 sensors; 8232 target checks")
    print("rank distribution",dict(sorted(distribution.items())))
    print("one sensor pulled back",probes(cycle,1,3),"gains rank 3")

if __name__=="__main__":run()
