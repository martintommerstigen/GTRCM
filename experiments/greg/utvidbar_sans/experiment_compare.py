"""Sandbox-only paired, causal comparison on identical frame and receipt inputs."""
from pathlib import Path
from collections import deque
import numpy as np
import g94_organ as G4
import g95_organ as G5
class Joint(G5.Joint):
    def __init__(self,root,arm,seed=None,state=None):
        assert state and state.get('schema')==1
        super().__init__(root,arm,seed,state)
        st=dict(state);st.pop('hub',None);st['evals']=[]
        self.old=G4.Joint(root,arm,None,st)
        self.pairs=deque(maxlen=150)
    def observe(self,*args):
        f=self.hub.frame;data=[]
        def same(t):
            z=f(t);data.append(tuple(q.copy() for q in z));return z
        self.hub.frame=same
        before=self.evals[-1] if self.evals else None;other=self.old.evals[-1] if self.old.evals else None
        try:super().observe(*args)
        finally:self.hub.frame=f
        assert len(data)==1
        self.old.hub.frame=lambda t:tuple(q[:80] for q in data[0])
        self.old.observe(*args)
        if self.evals and self.old.evals and self.evals[-1] is not before and self.old.evals[-1] is not other:
            # Each pair is finalized at the same actual future frame. No reuse as training.
            a=np.asarray(self.evals[-1],float);b=np.asarray(self.old.evals[-1],float)
            z=np.stack((a[:,:,0],b[:,:,0],a[:,:,1],a[:,:,2],a[:,:,3]),axis=2)
            self.pairs.append(np.where(np.isfinite(z),z,None).tolist())
    def forecast(self,*args):
        self.old.forecast(*args)
        return super().forecast(*args)
    def state(self):
        r=super().state();r['paired_sandbox_only']=list(self.pairs);return r
