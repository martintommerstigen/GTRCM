"""Matched, yoked, old and ablated models on the same held-out sequence."""
from pathlib import Path
from tempfile import TemporaryDirectory
import time
import numpy as np
import g94_organ as G4
import g95_organ as G5
with TemporaryDirectory() as tmp:
 p=Path(tmp);a=G4.Joint(p,p/'a');b=G5.Joint(p,p/'b');c=G5.Joint(p,p/'c')
 rng=np.random.default_rng(9501);x=rng.integers(0,2,5400);yoke=x[rng.permutation(len(x))];t=10**15
 start=time.monotonic()
 for i in range(1,4000):
    t+=G5.DT
    for j,z in [(a,x),(b,x),(c,yoke)]:
        j.hub.put('ink_other',t,[int(z[i]),0,0,0,0,0,0],t)
        j.observe(t,np.full(9,x[i-1]*.8),np.full(9,.2),True,np.full(11,.1),np.zeros(11,bool))
 print('seconds for training 3 models',round(time.monotonic()-start,2))
 errors=np.zeros(5)
 for i in range(4000,len(x)):
    truth=x[i-1]*.8
    for k,(j,M,z) in enumerate(((a,G4,x),(b,G5,x),(c,G5,yoke))):
        h=np.full(9,x[i-2]*.8);v=np.r_[h,np.full(9,.2),np.full(11,.1),np.full(M.D-29,np.nan)]
        v[M.SL['ink_other']]=[int(z[i-1]),0,0,0,0,0,0]
        age=np.r_[np.zeros(29),np.ones(M.D-29)];age[M.SL['ink_other']]=0.
        pred=M.estimate(j.W[:9],M.features(v,age),h)
        errors[k]+=np.mean(np.abs(np.clip(pred,0,2)-truth))
        if k==1:
           pred=M.estimate(j.C[:9],M.features(v[:29],age[:29]),h)
           errors[3]+=np.mean(np.abs(np.clip(pred,0,2)-truth));errors[4]+=np.mean(np.abs(h-truth))
 errors/=len(x)-4000
 print('held-out [G94, G95, G95-yoked, G95-ablation, persistence]',errors.tolist())
 assert errors[1]<.95*min(errors[[0,2,3,4]])
 print('PASS faster acquisition of an actual distinct relation with missing modalities')
