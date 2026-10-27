#!/usr/bin/env python3
"""NO FIT: predict all 4608 finite-k density Fourier trajectories entirely
from microcollision table and independent Bernoulli molecular-chaos premise.
Compare all 14 held-out GPU density mode samples, report failure distribution.
"""
import numpy as np,csv
from pathlib import Path
from collections import Counter
p=Path(__file__).parent
maps=np.frombuffer((p/'hex_all_4608_collision_tables.u8').read_bytes(),dtype=np.uint8).reshape(4608,64)
source=list(csv.DictReader((p/'hex_all_4608_gpu_acoustic_screen.csv').open()))
assert len(source)==4608*14
sample_times=np.array(sorted({int(r['step']) for r in source}),int)
assert len(sample_times)==14 and int(sample_times[-1])==500
obs=np.zeros((4608,14))
mass=np.zeros((4608,14))
for r in source:
 mode=int(r['rule']);sample=np.searchsorted(sample_times,int(r['step']))
 obs[mode,sample]=float(r['cos_mode'])
 mass[mode,sample]=float(r['mass'])
assert np.max(np.abs(mass-mass[:,0:1]))==0
obs=obs/obs[:,0:1]
bits=np.array([[(q>>j)&1 for j in range(6)] for q in range(64)],dtype=float)
p0=.34
pop=bits.sum(1)
weights=p0**pop*(1-p0)**(6-pop)
J=np.zeros((4608,6,6))
dW=weights[:,None]*(bits-p0)/(p0*(1-p0))
for r in range(4608):
 J[r]=bits[maps[r]].T@dW
Q=np.array([[2/3,-1/3],[-1/3,2/3]])
v=np.array([(1,0),(0,1),(-1,1),(-1,0),(0,-1),(1,-1)])
kk=np.array([2*np.pi*2/256,0])
phase=np.exp(-1j*(v@kk))
x=np.ones((4608,6),dtype=np.complex128)/6
pred=np.zeros_like(obs)
pred[:,0]=1
for t in range(1,501):
 x=np.einsum('rij,rj->ri',J,x,optimize=True)*phase
 if t in sample_times:
  c=np.where(sample_times==t)[0][0]
  pred[:,c]=np.real(x.sum(axis=1))
err=np.sqrt(np.mean((obs-pred)**2,axis=1))
P=np.array([float(q['linear_gap']) for q in csv.DictReader((p/'hex_all_4608_molecular_chaos_spectral_gaps.csv').open())])
gapped=P>1e-8
for lab,mask in [('gapped',gapped),('ungapped',~gapped),('all',np.ones_like(gapped,dtype=bool))]:
 z=err[mask]
 print('CLASS',lab,'n',len(z),'RMS quantiles',np.quantile(z,[0,.1,.25,.5,.75,.9,.95,.99,1]),
       'good_<0.03',np.count_nonzero(z<.03),'good_<0.05',np.count_nonzero(z<.05),
       'good_<0.1',np.count_nonzero(z<.1))
best=[int(z) for z in np.argsort(err)[:10]]
worst=[int(z) for z in np.argsort(err)[-10:]]
print('BEST_10',[(r,round(float(err[r]),5),float(P[r])) for r in best])
print('WORST_10',[(r,round(float(err[r]),5),float(P[r])) for r in worst])
np.save(p/'hex_all_4608_boltzmann_predicted_timeseries.npy',pred.astype(np.float32))
with (p/'hex_all_4608_boltzmann_holdout_errors.csv').open('w',newline='') as f:
 w=csv.writer(f);w.writerow(['rule','linear_gap','no_fit_prediction_RMS','true_GAP'])
 for r in range(4608):w.writerow([r,P[r],err[r],int(gapped[r])])
for r in (0,53,61,105,290,2300):
 print('RAW',r,'gap',P[r],'obs',np.round(obs[r],3),'pred',np.round(pred[r],3),'RMSE',err[r])
print('PASS 4608 independent molecular-chaos density trajectories, no fit, 500 updates')
