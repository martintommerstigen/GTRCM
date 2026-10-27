#!/usr/bin/env python3
"""Linearized molecular-chaos Boltzmann transfer operator derived from
each exact local reversible hex-velocity collision permutation:
J_ij = d E[postcollision occupancy_i]/d input_occupation_j at p0.
Streaming U(k)=diag(exp(-i k.v_i)) J. No sound speed or attenuation fit.

WARNING: molecular chaos is an independent REPRESENTATION ASSUMPTION;
correlations in deterministic finite reversible lattice gas may violate it.
"""
from pathlib import Path
import csv,cmath
import numpy as np
from collections import Counter
p=Path(__file__).parent
modes=list(csv.DictReader((p/"hex_rotational_collision_36.csv").open()))
sim={int(r["mode"]):r for r in csv.DictReader((p/"hex_36_wave_fits.csv").open())}
vel=np.array([[1,0],[0,1],[-1,1],[-1,0],[0,-1],[1,-1]],dtype=float)
bits=np.array([[(s>>i)&1 for i in range(6)] for s in range(64)],dtype=float)
p0=.34
prob=np.array([p0**int(n)*(1-p0)**(6-int(n)) for n in bits.sum(axis=1)])
assert abs(sum(prob)-1)<1e-12
Q=vel.T@vel/6
print('EXACT AXIAL SECOND MOMENT',Q.tolist())
def collision_jacobian(row):
  mapping=[int(row["map_hex"][2*i:2*i+2],16) for i in range(64)]
  out=bits[mapping]
  J=np.einsum('s,si,sj->ij',prob,out,bits-p0)/(p0*(1-p0))
  assert np.max(abs(J@np.ones(6)-np.ones(6)))<1e-12
  assert np.max(abs(J@vel-vel))<1e-12
  assert np.max(abs(np.ones(6)@J-np.ones(6)))<1e-12
  assert np.max(abs(vel.T@J-vel.T))<1e-12
  return J
def solve(mode,kx,ky):
  J=collision_jacobian(modes[mode])
  kval=np.array([kx,ky],dtype=float)*2*np.pi/512
  U=np.exp(-1j*(vel@kval))[:,None]*J
  vals,vecs=np.linalg.eig(U)
  expected=np.sqrt(kval@Q@kval)
  # choose sound eigenvalue with positive angle near expected
  allowed=[z for z in vals if np.angle(z)>0.002]
  z=min(allowed,key=lambda z:abs(np.angle(z)-expected))
  return np.angle(z),-np.log(abs(z)),z,vals
k=4
print('SOUND ROOT FROM MICROSTATE-DERIVED LINEAR COLLISION-STREAM')
for mode in (0,3,6,9,15,21,23,34,35):
  J=collision_jacobian(modes[mode])
  vals=np.linalg.eigvals(J)
  vals_sorted=sorted(vals,key=lambda z:abs(z-1))
  try:
   omega,decay,z,v=solve(mode,k,0)
  except Exception as e:
   print('MODE',mode,'root not available',str(e),'J_eigs',np.round(vals,6))
   continue
  fitted=sim[mode]
  print('MODE',mode,'invariants',modes[mode]['invariant_dim'],
        'J_eigs',np.round(vals_sorted,6),
        'microPred_phase_speed',omega/(2*np.pi*k/512),
        'microPred_decay',decay,
        'observed_speed',float(fitted['c_axial']),
        'observed_decay',float(fitted['damping']))
results=[]
for row in modes:
  mode=int(row["mode"])
  J=collision_jacobian(row)
  eigen=np.linalg.eigvals(J)
  # four complex/angular nonhydrodynamic directions, via unit-1 rank and sector.
  residual=np.sort(np.abs(eigen-1))
  near=np.count_nonzero(np.abs(eigen-1)<1e-8)
  try:ome,lam,z,_=solve(mode,4,0)
  except:ome=lam=float('nan')
  fitted=sim[mode]
  results.append({'mode':mode,'linear_exact_1_eigenvalues':near,
    'pred_axial_speed':ome/(2*np.pi*4/512),
    'pred_attenuation':lam,'observed_axial_speed':fitted['c_axial'],
    'observed_attenuation':fitted['damping'],
    'observable_class':row['invariant_dim']})
with (p/'hex_36_micro_to_boltzmann_prediction.csv').open('w',newline='') as f:
 w=csv.DictWriter(f,fieldnames=results[0].keys());w.writeheader();w.writerows(results)
print('MICRO_TO_MACRO_PREDICTION_CHECK_COMPLETED')
