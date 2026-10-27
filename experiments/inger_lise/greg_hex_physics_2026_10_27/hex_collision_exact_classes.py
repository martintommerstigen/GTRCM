#!/usr/bin/env python3
"""Enumerate all six-velocity occupancy patterns and exact local,
reversible number+momentum preserving collision equivalence classes.
Compute all linear additive collision invariants with SymPy.
"""
from collections import defaultdict
import sympy as S
from math import factorial
v=[(1,0),(0,1),(-1,1),(-1,0),(0,-1),(1,-1)]
def stat(s):
 occup=[(s>>i)&1 for i in range(6)]
 return sum(occup),sum(occup[i]*v[i][0] for i in range(6)),sum(occup[i]*v[i][1] for i in range(6))
groups=defaultdict(list)
for x in range(64):groups[stat(x)].append(x)
for key,states in groups.items():
 if len(states)>1: print('GROUP',key,'states',states,'size',len(states))
print('GROUP_COUNTS',len(groups),'nontrivial',sum(len(x)>1 for x in groups.values()))
print('ALL_PRESERVING_REVERSIBLE_LOCAL_COLLISION_PERMUTATIONS',__import__('math').prod(factorial(len(x)) for x in groups.values()))
# enumerate rank of vector differences spanning all admissible collisions
vectors=[]
for g in groups.values():
 for s in g[1:]:
  t=g[0]
  vectors.append([((s>>i)&1)-((t>>i)&1) for i in range(6)])
A=S.Matrix(vectors)
print('RANK',A.rank(),'NULL_DIM',len(A.nullspace()),'NULLSPACE',A.nullspace())
print('IND_N',A*S.ones(6,1)==S.zeros(A.rows,1))
print('IND_PX',A*S.Matrix([v[i][0] for i in range(6)])==S.zeros(A.rows,1))
print('IND_PY',A*S.Matrix([v[i][1] for i in range(6)])==S.zeros(A.rows,1))
for i in range(6):
 for j in range(i+1,6):
  if v[j]==tuple(-a for a in v[i]):
   print('OPPOSITE_PAIR',i,j)
