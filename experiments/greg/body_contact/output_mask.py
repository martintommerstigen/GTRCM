"""Revision candidate G88: independent masks with the existing felt_learn ABI.
No live side effects/imports. NumPy float32. A caller must use exactly the raw
felt_query output corresponding to felt_learn's last active group.
A masked target is a zero residual, not a zero observation. Each masked
channel has its own normalization coordinate. Existing shared mass is kept
for all unmasked channels (legacy behavior). Historical signed mass is NOT
a receipt count; migration preserves, but does not validate, that history.
"""
from dataclasses import dataclass
import numpy as np

@dataclass(frozen=True)
class OutputLayout:
    outputs: int
    masked: tuple
    eps: float = 1e-3

    def __post_init__(self):
        if self.outputs <= 0 or self.eps <= 0 or not np.isfinite(self.eps):
            raise ValueError("layout")
        if tuple(sorted(set(self.masked))) != self.masked or any(
                type(j) is not int or not 0 <= j < self.outputs for j in self.masked):
            raise ValueError("masked layout must be ordered, unique, in range")

    @property
    def columns(self):
        return self.outputs+1+len(self.masked)

    @property
    def denominators(self):
        d=np.full(self.outputs,self.outputs,dtype=np.intp)
        for k,j in enumerate(self.masked):d[j]=self.outputs+1+k
        return d

    def migrate_legacy(self, weights):
        """Input shape (M, outputs+1), float32; return new C-contiguous state.
        Copy all historical cells, including signed shared normalization.
        Deliberately no zero reset or fabricated new contact."""
        a=np.asarray(weights)
        if a.ndim!=2 or a.shape[1]!=self.outputs+1 or a.dtype!=np.float32:
            raise ValueError("legacy shape/dtype")
        if not np.isfinite(a).all():raise ValueError("nonfinite legacy")
        b=np.empty((len(a),self.columns),dtype=np.float32)
        b[:,:self.outputs+1]=a
        b[:,self.outputs+1:]=a[:,self.outputs,None]
        return b

    def _check_raw(self, raw):
        r=np.asarray(raw)
        if r.shape!=(self.columns,) or r.dtype!=np.float32 or not np.isfinite(r).all():
            raise ValueError("invalid raw query; do not learn")
        return r

    def decode(self, raw):
        """Values and known mask. np.nan is NOT a usable sensory coordinate."""
        r=self._check_raw(raw)
        d=r[self.denominators]; known=d>self.eps
        y=np.full(self.outputs,np.nan,dtype=np.float32)
        with np.errstate(over='ignore',invalid='ignore'):
            np.divide(r[:self.outputs],d,out=y,where=known)
        known &= np.isfinite(y)
        y[~known]=np.nan
        return y,known

    def make_target(self, raw, values, fresh):
        """Build target in raw ABI coordinates. Held/missing values must NOT
        be marked fresh. Caller is responsible for causal source identity.
        Unknown for an unmasked channel is rejected (no pretend observation).
        Must not issue another felt_query between raw and felt_learn.
        """
        r=self._check_raw(raw)
        v=np.asarray(values,dtype=np.float32)
        f=np.asarray(fresh)
        if v.shape!=(self.outputs,) or f.shape!=(self.outputs,) or f.dtype!=np.bool_:
            raise ValueError("target/mask shape or dtype")
        unmasked=self.denominators==self.outputs
        if not np.all(f[unmasked]) or not np.isfinite(v[f]).all():
            raise ValueError("unknown unmasked target or nonfinite observation")
        t=r.copy()
        t[:self.outputs][f]=v[f]
        t[self.outputs]=1.
        for k,j in enumerate(self.masked):
            if f[j]: t[self.outputs+1+k]=1.
        return t

# G87: [18 acoustic, 13 body, 2 start/offer, 2 error, 1 shared mass].
# Inherited semantics for nonbody channels, including start/offer.
G87_BODY_LAYOUT=OutputLayout(35,tuple(range(18,31)))
