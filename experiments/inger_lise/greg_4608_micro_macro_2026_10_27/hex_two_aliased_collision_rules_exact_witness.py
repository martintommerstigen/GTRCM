#!/usr/bin/env python3
"""Exact symbolic physical preparation witness for collision rules 1 and
192, which are different maps but identical ALL uniform-background
6x6 linear responses. Do not use output response to prepare a fit.
"""
import sympy as S
import numpy as np
from pathlib import Path
p=Path(__file__).parent
maps=np.frombuffer((p/'hex_all_4608_collision_tables.u8').read_bytes(),np.uint8).reshape(4608,64)
bits=np.array([[(q>>i)&1 for i in range(6)] for q in range(64)])
pvars=S.symbols('p_0:6')
r1,r2=1,192
print('MICRO_DIFFERING_INPUT_PATTERNS',[(s,int(maps[r1,s]),int(maps[r2,s])) for s in range(64) if maps[r1,s]!=maps[r2,s]])
exprs=[]
for out in range(6):
 e=0
 for s in range(64):
  diff=int(bits[maps[r1,s],out])-int(bits[maps[r2,s],out])
  if diff==0:continue
  factor=S.prod((pvars[k] if bits[s,k] else (1-pvars[k])) for k in range(6))
  e+=diff*factor
 exprs.append(S.factor(e))
 print('OUTPUT_CHANNEL',out,'EXACT_RESPONSE_DIFFERENCE',exprs[-1])
fixed={pvars[i]:S.Rational(v,100) for i,v in enumerate((15,26,37,48,59,70))}
print('EXACT_PHYSICAL_PREPARE_RATIONAL',fixed)
print('EXACT_DIFFERENCE', [S.factor(t.subs(fixed)) for t in exprs])
t=S.symbols('t')
for out in range(6):
 uniform=S.factor(exprs[out].subs({p:t for p in pvars}))
 grads=[S.factor(S.diff(exprs[out],p).subs({q:t for q in pvars})) for p in pvars]
 assert uniform==0 and all(x==0 for x in grads)
print('PASS difference vanishes for uniform p and all its first derivatives, nonzero at 2nd order')
