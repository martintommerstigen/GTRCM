#!/usr/bin/env python3
"""Refine all 4608 finite-p0 Boltzmann collision Jacobians into:
(a) extra eigenvalue exactly 1; (b) peripheral resonant ±1 or complex unit;
(c) strict gap. Test symmetric hydrodynamic matrix independent of collision.
"""
from pathlib import Path
import numpy as np,csv
from collections import Counter
p=Path(__file__).parent
maps=np.frombuffer((p/'hex_all_4608_collision_tables.u8').read_bytes(),dtype=np.uint8).reshape(4608,64)
vel=np.array([(1,0),(0,1),(-1,1),(-1,0),(0,-1),(1,-1)])
bits=np.array([[(s>>i)&1 for i in range(6)] for s in range(64)],dtype=float)
p0=.34
weights=p0**bits.sum(1)*(1-p0)**(6-bits.sum(1))
B=np.column_stack((np.ones(6),vel))
Q,_=np.linalg.qr(B,mode='complete')
R=Q[:,:3];H=Q[:,3:]
stats=Counter()
represent={}
for idx,arr in enumerate(maps):
 J=bits[arr].T@(weights[:,None]*(bits-p0))/(p0*(1-p0))
 Z=H.T@J@H
 eig=np.linalg.eigvals(Z)
 at_one=np.count_nonzero(np.abs(eig-1)<1e-8)
 peripheral=np.count_nonzero(np.abs(abs(eig)-1)<1e-8)
 if peripheral==0:label='strict_gap'
 elif at_one:label='additional_stationary'
 else:label='periodic_nonstationary'
 stats[label]+=1
 if label not in represent:represent[label]=(idx,eig)
 # exact 3-mode projected kinetic k-operator: a zero + two sound roots
 for k in ((1.,0.),(.3,.7),(1.,-1.)):
  Vdiag=np.diag(vel@np.array(k))
  E=R.T@Vdiag@R
  spectrum=np.sort(np.linalg.eigvalsh(E))
  cov=np.mean((vel@np.array(k))**2)
  expected=np.array([-np.sqrt(cov),0,np.sqrt(cov)])
  assert np.max(abs(spectrum-expected))<1e-12
print('MICRO_COLLISION_SPECTRAL_CLASSES',dict(stats))
print('REPRESENTATIVE_CLASSES')
for k,(idx,arr) in represent.items():print(k,'index',idx,'nonhydro_eigenvalues',arr)
print('PASS independent hydrodynamic projected eigenvalue theorem on 3 unrelated directions, all rules share R.')
