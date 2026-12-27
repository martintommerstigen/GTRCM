"""G94 counterexample: preserving marginal inputs is not preserving their relation."""
from pathlib import Path
from tempfile import TemporaryDirectory
import json, time
import numpy as np
from g94_organ import Joint, Hub, SL, DT, D, features, estimate
with TemporaryDirectory() as tmp:
    root=Path(tmp)
    a=Joint(root,root/'a');b=Joint(root,root/'b')
    rng=np.random.default_rng(3094)
    x=rng.integers(0,2,9000);yoke=x[rng.permutation(len(x))]
    t=10**15
    for i in range(1,7000):
        t+=DT
        for j,z in [(a,x),(b,yoke)]:
            j.hub.put('ink_other',t,[int(z[i]),0,0,0,0,0,0],t)
            j.observe(t,np.full(9,x[i-1]*.8),np.full(9,.2),True,np.full(11,.1),np.zeros(11,bool))
    errors=np.zeros(4)
    for i in range(7000,len(x)):
        truth=x[i-1]*.8
        for k,j in enumerate((a,b)):
            h=np.full(9,x[i-2]*.8);v=np.r_[h,np.full(9,.2),np.full(11,.1),np.full(D-29,np.nan)]
            v[SL['ink_other']]=[int((x if k==0 else yoke)[i-1]),0,0,0,0,0,0]
            age=np.r_[np.zeros(29),np.ones(D-29)];age[SL['ink_other']]=0.
            pred=estimate(j.W[:9],features(v,age),h)
            errors[k]+=np.mean(np.abs(np.clip(pred,0,2)-truth))
            if k==0:
                p=estimate(j.C[:9],features(v[:29],age[:29]),h)
                errors[2]+=np.mean(np.abs(np.clip(p,0,2)-truth))
                errors[3]+=np.mean(np.abs(h-truth))
    errors/=len(x)-7000
    print('held-out MAE [matched, yoked, ablation, persistence]:',errors.tolist())
    assert errors[0]<.95*min(errors[1:])
    # Two rotations: a complete previous inode can be drained, a missing one is a gap.
    arm=root/'live-actions.jsonl';arm.write_text('')
    h=Hub(root,arm,None)
    assert h.arm_rows()==[]
    def put(q,n):
        with q.open('a') as f:f.write(json.dumps({'n':n})+'\n')
    put(arm,1);assert h.arm_rows()==[{'n':1}]
    put(arm,2);arm.rename(root/'live-actions.previous');put(arm,3)
    assert h.arm_rows()==[{'n':2}]
    assert h.arm_rows()==[{'n':3}]
    assert h.arm_rows()==[]
    arm.rename(root/'unexpected');put(arm,4)
    assert h.arm_rows()==[] and h.count['arm_gap']==1
    assert h.arm_rows()==[{'n':4}]
    print('PASS exact rotation and missing-inode gap')
