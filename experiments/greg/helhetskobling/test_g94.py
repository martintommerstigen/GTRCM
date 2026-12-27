import json,tempfile,time
from pathlib import Path
import numpy as np
from g94_organ import Joint,D,SL,DT,features
rng=np.random.default_rng(91)
with tempfile.TemporaryDirectory() as tmp:
 p=Path(tmp);j=Joint(p,p/'arm')
 t=1_000_000_000_000
 def observe(t,y,w=True):
    j.observe(t,np.full(9,y),np.full(9,y*.5),w,np.ones(11)*.1,np.zeros(11,bool))
 # Correlation that does not exist in audio/body alone.
 for i in range(1600):
    t+=DT;y=float((i//8)%2)
    j.hub.put('ink_self',t-DT//2,[y,0,0,0,0,0,0],t-DT//3)
    observe(t,y)
 assert j.count['aux_targets']==1600*7-7
 assert j.hub.count['ink_self_received']==1600
 assert j.hub.count['ink_self_eligible']==1600
 assert np.any(j.W[:18,1+SL['ink_self'].start:1+SL['ink_self'].stop])
 old=j.count['aux_targets'];t+=DT;observe(t,0,False)
 assert j.count['aux_targets']==old and not np.isfinite(j.prev[1][9:18]).any()
 j.hub.put('ink_self',t-2*DT,[1]*7,t+DT)
 assert j.hub.count['ink_self_received']==1600 # older event
 t+=DT
 j.hub.put('ink_self',t-DT//2,[1]*7,t-DT//3)
 j.hub.put('ink_self',t-DT//4,[0]*7,t-DT//5)
 observe(t,0)
 assert j.count['aux_targets']==old and j.hub.count['ink_self_ambiguous']==2
 # A future receipt must not affect an earlier frame.
 j.hub.put('ink_other',t,[1]*7,t+4*DT)
 t+=DT;observe(t,0)
 assert not np.isfinite(j.prev[1][SL['ink_other']]).any()
 t+=3*DT;observe(t,0)
 assert np.isfinite(j.prev[1][SL['ink_other']]).all()
 # A missing frame prevents plastic updates across the gap.
 q=j.count['frames'];t+=2*DT;observe(t,0)
 assert j.count['frames']==q
 state=json.loads(json.dumps(j.state(),allow_nan=False));k=Joint(p,p/'arm',state=state)
 assert np.array_equal(j.W,k.W) and np.array_equal(j.C,k.C) and k.prev is None
 assert j.hub.last==k.hub.last and k.hub.held=={}
 # Gate must fail with too few trials and with a worse yoke/ablation.
 trial=np.ones((2,40,4));trial[:,:,[0]]=0.5
 for i in range(60):k.evals.append(trial.tolist())
 assert k.gate()==(40,40)
 for i in range(120):k.evals.append(np.ones((2,40,4)).tolist())
 assert k.gate()==(0,0)
 # Forecast creates a pending evaluation; no validation means legacy identical.
 t+=DT;k.hub.put('ink_self',t,[1]*7,t)
 k.observe(t,np.ones(9)*.2,np.ones(9)*.2,True,np.ones(11)*.1,np.ones(11,bool))
 H=np.ones((40,9))*.3;W=H.copy()
 a,b,h,w=k.forecast(t,t,[(t,np.ones(9)*.2)],H,W)
 assert np.array_equal(a,H) and np.array_equal(b,W) and (h,w)==(0,0)
 for i in range(40):
    t+=DT;k.observe(t,np.ones(9)*.2,np.ones(9)*.2,True,np.ones(11)*.1,np.zeros(11,bool))
 assert not k.pending and len(k.evals)==120
 json.dumps(k.state(),allow_nan=False)
 print('PASS receipt timing, ambiguity, masks, learned weights, gap, persistence, gate and held-out forecast')
 # Counterfactual comparison on a causal, unseen pattern: same audio history, different visual input.
 z=np.zeros(D);a=np.zeros(D);z[SL['ink_self']]=0
 p0=j.W[:9]@features(z,a)
 z[SL['ink_self'].start]=1;p1=j.W[:9]@features(z,a)
 assert np.max(np.abs(p1-p0))>1e-5
 print('PASS actual cross-channel weights, difference',float(np.max(np.abs(p1-p0))))
