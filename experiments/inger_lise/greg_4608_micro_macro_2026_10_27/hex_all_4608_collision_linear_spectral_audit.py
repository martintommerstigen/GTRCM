#!/usr/bin/env python3
"""Exhaustive spectral classification of ALL 4608 locally reversible,
number+momentum-preserving 6-bit collision permutations at finite p0.
Quantify gap needed for universal hydrodynamic sound, WITHOUT assuming
rotational symmetry or using simulation-fitted frequencies.
"""
from itertools import permutations,product
from collections import Counter,defaultdict
from math import factorial
import csv,numpy as np
from pathlib import Path
path=Path(__file__).parent
vel=np.array([(1,0),(0,1),(-1,1),(-1,0),(0,-1),(1,-1)])
b=np.array([[(i>>j)&1 for j in range(6)] for i in range(64)],dtype=float)
N=b.sum(axis=1); P=b@vel
g=defaultdict(list)
for i in range(64):
    g[(int(N[i]),int(P[i,0]),int(P[i,1]))].append(i)
multi=[tuple(v) for v in g.values() if len(v)>1]
assert len(multi)==9
p0=.34
weights=p0**N*(1-p0)**(6-N)
# Orthogonal invariants under Euclidean channel basis
A=np.column_stack((np.ones(6),vel))
Qfull,_=np.linalg.qr(A,mode='complete')
H=Qfull[:,3:]
R=Qfull[:,:3]
classifications=Counter()
entries=[]
examples={}
for r,choice in enumerate(product(*(permutations(t) for t in multi))):
    mapping=np.arange(64)
    for st,ps in zip(multi,choice):
        for old,new in zip(st,ps):mapping[old]=new
    J=b[mapping].T@(weights[:,None]*(b-p0))/(p0*(1-p0))
    assert np.linalg.norm(J@A-A)<1e-10
    assert np.linalg.norm(A.T@J-A.T)<1e-10
    Nmat=H.T@J@H
    eig=np.linalg.eigvals(Nmat)
    rad=float(np.max(np.abs(eig)))
    gap=1-rad
    coupled=sum(mapping!=np.arange(64))
    # Euclidean channel right/left invariant complement is invariant
    assert np.linalg.norm(R.T@J@H)<1e-10
    assert np.linalg.norm(H.T@J@R)<1e-10
    cat='strong' if gap>.1 else 'weak' if gap>1e-8 else 'ungapped'
    classifications[cat]+=1
    if cat not in examples:examples[cat]=(r,mapping.tolist(),gap,coupled)
    entries.append((r,coupled,rad,gap,cat,
       ','.join(f'{z.real:.5g}{z.imag:+.5g}i' for z in eig)))
with (path/'hex_all_4608_molecular_chaos_spectral_gaps.csv').open('w',newline='') as f:
 w=csv.writer(f);w.writerow(['rule','changed_states','nonhydro_radius','linear_gap','gap_class','nonhydro_eigenvalues'])
 w.writerows(entries)
with (path/'hex_all_4608_collision_tables.u8').open('wb') as f:
 for choice in product(*(permutations(t) for t in multi)):
    mapping=np.arange(64,dtype=np.uint8)
    for st,ps in zip(multi,choice):
        for old,new in zip(st,ps):mapping[old]=new
    f.write(mapping.tobytes())
print('TOTAL_LOWS',len(entries),'GAP_CLASSES',dict(classifications))
rads=np.array([t[2] for t in entries])
print('SPECTRAL_GAP_QUANTILES',np.quantile(1-rads,[0,.01,.05,.1,.25,.5,.75,.9,.95,.99,1]))
for key,(idx,mp,gap,count) in examples.items():
 print('REPRESENTATIVE',key,'INDEX',idx,'GAP',gap,'CHANGED',count,'MAP',mp)
print('PASS all 4608 collision Jacobians, 3 exact conserved right+left modes, NONHYDRO spectral classification')
