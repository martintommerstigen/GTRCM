"""G90 candidate: local residual projection from new observed consequences.
REP only. Never changes legacy state or ranks actions. No raw waveform archive;
sufficient statistics are local and provisional. Source/eligibility as inputs
must already be certified by G88; this reference uses increasing single-source
ids. Not a production integration, not a motor policy.
"""
import numpy as np

class ResidualLens:
    def __init__(self, width, scope, ridge=1e-5):
        self.width=width;self.scope=scope;self.ridge=ridge
        self.cross=np.zeros(width);self.gram=np.zeros((width,width))
        self.last=-1;self.count=0;self.w=None
    def feature(self, raw):
        x=np.asarray(raw,dtype=np.float64)
        if x.shape!=(self.width,) or not np.isfinite(x).all():
            raise ValueError("unavailable raw contact")
        x=x-x.mean()
        # explicit representation, not a learned universal sensory law
        return x/max(float(np.linalg.norm(x)),1e-12)
    def observe(self, ident, scope, raw, base, returned):
        # The scope includes the verified action-context in the toy. No label
        # for an action's desirability. None is missing, zero is observed zero.
        if scope!=self.scope or ident<=self.last or returned is None:return False
        if not np.isfinite(base) or not np.isfinite(returned):return False
        x=self.feature(raw)
        self.gram+=np.outer(x,x);self.cross+=x*(returned-base)
        self.last=ident;self.count+=1
        return True
    def seal(self):
        if not self.count:raise ValueError("no contacts")
        self.w=np.linalg.solve(self.gram+self.ridge*np.eye(self.width),self.cross)
        return self.w.copy()
    def predict(self, scope, raw, base):
        if scope!=self.scope or self.w is None:return base
        return float(base+np.dot(self.w,self.feature(raw)))
