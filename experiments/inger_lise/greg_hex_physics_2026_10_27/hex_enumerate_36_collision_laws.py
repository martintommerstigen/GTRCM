#!/usr/bin/env python3
from pathlib import Path
ROOT=Path(__file__).resolve().parent
"""Enumerate all 4608 number+axial-momentum preserving reversible local
collisions, classify 60° rotational and reflection symmetry, enumerate
exact linear additive invariant dimensions, export 36 CUDA tables.
"""
from collections import defaultdict,Counter
from itertools import permutations,product
from math import factorial,prod
import csv
import sympy as S
vel=[(1,0),(0,1),(-1,1),(-1,0),(0,-1),(1,-1)]
def q(s):
 return s.bit_count(),sum(((s>>i)&1)*vel[i][0] for i in range(6)),sum(((s>>i)&1)*vel[i][1] for i in range(6))
groups=defaultdict(list)
for s in range(64):groups[q(s)].append(s)
active=[tuple(st) for st in groups.values() if len(st)>1]
assert len(active)==9
assert prod(factorial(len(st)) for st in active)==4608
def perm_bits(x,transform):
 return sum(((x>>i)&1)<<transform(i) for i in range(6))
rot=lambda s:perm_bits(s,lambda i:(i+1)%6)
ref=lambda s:perm_bits(s,lambda i:(-i)%6)
selected=[];dihedral=0
for perms in product(*(permutations(g) for g in active)):
 mp=list(range(64))
 for g,to in zip(active,perms):
  for s,u in zip(g,to):mp[s]=u
 if any(mp[rot(i)]!=rot(mp[i]) for i in range(64)):continue
 mirror=all(mp[ref(i)]==ref(mp[i]) for i in range(64))
 dihedral+=int(mirror)
 rows=[[((mp[s]>>i)&1)-((s>>i)&1) for i in range(6)] for s in range(64) if mp[s]!=s]
 rank=S.Matrix(rows).rank() if rows else 0
 assert rank<=3
 selected.append((mp,rank,mirror))
assert len(selected)==36
print('ALL_GLOBAL_COLLISION_PERMUTATIONS',4608)
print('ROTATION_EQUIVARIANT',len(selected),'DIHEDRAL_EQUIVARIANT',dihedral)
print('ADDITIVE_INVARIANT_DIMS',sorted(Counter(6-r for _,r,_ in selected).items()))
with open(str(ROOT/'hex_rotational_collision_36.csv'),'w',newline='') as f:
 w=csv.writer(f);w.writerow(['mode','invariant_dim','reflection_symmetric','changed_states','map_hex'])
 for z,(mp,rank,mirror) in enumerate(selected):
  w.writerow([z,6-rank,int(mirror),sum(mp[i]!=i for i in range(64)),''.join(f'{v:02x}' for v in mp)])
h="#pragma once\n__constant__ unsigned char COLL_36[36][64] = {\n"
for mp,rank,mirror in selected:h+=" {"+",".join(map(str,mp))+"},\n"
h+="};\n"
open(str(ROOT/'hex_rotational_36.cuh'),'w').write(h)
# Concrete reference modes in previous table and identify their numbers.
g=__import__('re').findall(r'COLL_(\w+)\[64\] = \{([^}]+)',open(str(ROOT/'hex_collision_tables.cuh')).read())
for label,src in g:
 vec=[int(v) for v in src.split(',')]
 index=[i for i,(mp,r,mi) in enumerate(selected) if mp==vec]
 print('REFERENCE',label,'mode_index',index)
print('PASS exact enumeration rank and group theory')
