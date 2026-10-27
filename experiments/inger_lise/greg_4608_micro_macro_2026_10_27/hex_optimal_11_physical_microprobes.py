#!/usr/bin/env python3
"""Exact optimal truth-table interrogation count for 4608 independent
local reversible permutations respecting N,px,py. Each local probe
prepares one specified six-bit state and reads full outgoing six-bit state.
"""
import numpy as np, math
from collections import defaultdict
from pathlib import Path
p=Path(__file__).parent
maps=np.frombuffer((p/'hex_all_4608_collision_tables.u8').read_bytes(),np.uint8).reshape(4608,64)
v=((1,0),(0,1),(-1,1),(-1,0),(0,-1),(1,-1))
G=defaultdict(list)
for s in range(64):
 key=(s.bit_count(),sum(((s>>i)&1)*v[i][0] for i in range(6)),
                  sum(((s>>i)&1)*v[i][1] for i in range(6)))
 G[key].append(s)
groups=[z for z in G.values() if len(z)>1]
assert len(groups)==9
tests=[]
lower=0
for states in groups:
 tests.extend(states[:-1])
 lower+=len(states)-1
assert lower==11 and len(tests)==11
print('MINIMAL_NONADAPTIVE_SINGLE_MICROSTATE_READOUT_PROBES',len(tests))
print('SELECTED_FULL_MICRO_PREPARATIONS',tests)
signatures=[tuple(int(maps[i,s]) for s in tests) for i in range(4608)]
assert len(set(signatures))==4608
print('PASS all 4608 laws uniquely decode with only 11 local state preparations')
for s in tests:
 subset=[x for x in tests if x!=s]
 unique=len({tuple(int(maps[i,j]) for j in subset) for i in range(4608)})
 assert unique<4608
 print('REMOVE_PREP',s,'UNIQUE_LAWS',unique)
assert all(len({tuple(int(maps[i,j]) for j in tests if j!=s) for i in range(4608)})==2304 for s in tests)
print('COMBINATORIAL_INFO_LOWER_BOUND',math.log2(4608))
print('CONDITIONAL_OPTIMALITY_PROOF:',"For each independent size-2 collision class, at least one state must be probed; for each size-3 class, at least two must be probed to identify all 3! permutations. Here there are seven classes of size 2 and two of size 3, so 7*1+2*2=11 in the worst case.")
print('OPEN physical reset/preparation/readout costs and endogenous decoding')
