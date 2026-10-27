#!/usr/bin/env python3
from pathlib import Path
ROOT=Path(__file__).resolve().parent
from collections import defaultdict
from itertools import permutations
v=[(1,0),(0,1),(-1,1),(-1,0),(0,-1),(1,-1)]
def q(state):
 return (state.bit_count(),sum(((state>>i)&1)*v[i][0] for i in range(6)),
         sum(((state>>i)&1)*v[i][1] for i in range(6)))
groups=defaultdict(list)
for s in range(64):groups[q(s)].append(s)
def rotate(s):
 return ((s<<1)&63)|(s>>5)
identity=list(range(64))
rotation=list(range(64))
rev=list(range(64))
# Opposite pair cycles selected to commute with 60deg rotation
for A in ([9,18,36],[27,54,45]):
 for x,y in zip(A,A[1:]+A[:1]):rotation[x]=y
 for x,y in zip(A,A[-1:]+A[:-1]):rev[x]=y
for key,states in groups.items():
 if len(states)==2:
  x,y=states
  rotation[x]=y;rotation[y]=x
  rev[x]=y;rev[y]=x
# Third physically different reversible collision law:
# swap only zero-momentum pairs, leave all other patterns intact
minimal=list(range(64))
for x,y in ((9,18),(27,54),(21,42)):
 minimal[x]=y;minimal[y]=x
for name,mp in (('IDENTITY',identity),('MIXED',rotation),('REVERSE',rev),('SPARSE',minimal)):
 assert sorted(mp)==list(range(64))
 assert all(q(i)==q(mp[i]) for i in range(64))
 if name in ('MIXED','REVERSE'):
  assert all(rotate(mp[i])==mp[rotate(i)] for i in range(64)),name
 print(name,'nontrivial',sum(i!=mp[i] for i in range(64)))
# header for CUDA
s="#pragma once\n#include <stdint.h>\n"
for name,mp in (('identity',identity),('mixed',rotation),('reverse',rev),('sparse',minimal)):
 s+=f"__constant__ unsigned char COLL_{name.upper()}[64] = {{"+",".join(map(str,mp))+"};\n"
open(str(ROOT/'hex_collision_tables.cuh'),'w').write(s)
print('PASSED all conserved particle number, 2D momentum, bijection, rotation-equivariance (mixed/reverse)')
