"""OmenOS v0: local plasticity, no episode database, no unknown->zero.
Transport supplies measurements; only this object changes its parameters.
"""
import hashlib
import json
import math
import os
from pathlib import Path

SCHEMA = 1
FEATURES = frozenset({
    "cpu_busy","memory_available","disk_available","pressure_cpu","pressure_mem",
    "pressure_io","gpu_load","gpu_temp","ear_left","ear_right","eye_motion",
    "eye2_motion","file_present","pipe_fill","atelier","aux","document_present",
    "document_extent"
})
ACTIONS = frozenset({"create","remove","write","drain"})
TARGETS = ACTIONS | frozenset("next:"+x for x in FEATURES)
MAX_WEIGHT = 10.0

def finite(x):
    return isinstance(x,(int,float)) and math.isfinite(x)

def observed(values):
    # Absence is not a value. Neither NaN nor arbitrary input becomes a feature.
    return {k:float(v) for k,v in values.items()
            if k in FEATURES and finite(v) and 0.0 <= v <= 1.0}

def basis(values):
    # Each observed channel has local, continuous support. The 1 and 0
    # endpoints carry different weights; an unobserved endpoint carries neither.
    out={"bias":1.0}
    for k,v in observed(values).items():
        out[k+":low"]=1-v
        out[k+":high"]=v
    # Pair terms only where both endpoints actually coexist.
    keys=sorted(observed(values))
    for i,k in enumerate(keys):
        for j in keys[i+1:]:
            v,w=values[k],values[j]
            out[k+"|"+j]=(2*v-1)*(2*w-1)
    return {k:v for k,v in out.items() if v!=0}

class Field:
    def __init__(self,rate=0.35):
        self.rate=rate
        self.weights={}
        self.updates={}
    def predict(self,target,values):
        if target not in TARGETS: raise ValueError("unknown target")
        b=basis(values)
        w=self.weights.get(target,{})
        score=sum(w.get(k,0)*v for k,v in b.items())
        return 1/(1+math.exp(-max(-30,min(30,score))))
    def adapt(self,target,values,outcome):
        if not finite(outcome) or not 0<=outcome<=1: raise ValueError("bad outcome")
        b=basis(values)
        p=self.predict(target,values)
        err=outcome-p
        w=self.weights.setdefault(target,{})
        # Normalize plasticity by actual participating contacts, not elapsed time.
        scale=self.rate/max(1.0,math.sqrt(sum(v*v for v in b.values())))
        for k,v in b.items():
            w[k]=max(-MAX_WEIGHT,min(MAX_WEIGHT,w.get(k,0)+scale*err*v))
        self.updates[target]=self.updates.get(target,0)+1
        return p
    def export(self):
        return {"schema":SCHEMA,"rate":self.rate,"weights":self.weights,"updates":self.updates}
    def save(self,path):
        path=Path(path)
        payload=json.dumps(self.export(),sort_keys=True,separators=(",",":"),allow_nan=False).encode()
        envelope={"sha256":hashlib.sha256(payload).hexdigest(),"state":json.loads(payload)}
        data=json.dumps(envelope,sort_keys=True,separators=(",",":"),allow_nan=False).encode()
        temp=path.with_name(path.name+".new")
        fd=os.open(temp,os.O_WRONLY|os.O_CREAT|os.O_TRUNC|os.O_NOFOLLOW,0o600)
        with os.fdopen(fd,"wb") as f:
            f.write(data); f.flush(); os.fsync(f.fileno())
        os.replace(temp,path)
        d=os.open(path.parent,os.O_RDONLY|os.O_DIRECTORY)
        try: os.fsync(d)
        finally: os.close(d)
    @classmethod
    def load(cls,path):
        env=json.loads(Path(path).read_text())
        state=env["state"]
        payload=json.dumps(state,sort_keys=True,separators=(",",":"),allow_nan=False).encode()
        if hashlib.sha256(payload).hexdigest()!=env["sha256"] or state["schema"]!=SCHEMA:
            raise ValueError("checkpoint invalid")
        r=state["rate"]
        if not finite(r) or not 0<r<=1: raise ValueError("bad rate")
        f=cls(r)
        valid=set(basis({k:0.25 for k in FEATURES}))
        for t,ws in state["weights"].items():
            if t not in TARGETS or not isinstance(ws,dict): raise ValueError("bad target")
            if any(k not in valid or not finite(v) or abs(v)>MAX_WEIGHT for k,v in ws.items()):
                raise ValueError("bad weights")
        for t,n in state["updates"].items():
            if t not in TARGETS or type(n) is not int or n<0: raise ValueError("bad updates")
        f.weights=state["weights"];f.updates=state["updates"]
        return f

class Transition:
    """Only adjacent available contacts: previous frame is volatile, never saved."""
    def __init__(self,field):
        self.field=field
        self.previous={}
        self.changes=0
    def receive(self,values):
        v=observed(values)
        common=v.keys() & self.previous.keys()
        if any(v[k]!=self.previous[k] for k in common):
            self.changes+=1
            # Missing target is not a negative result. Do not update across gaps.
            for k in common:
                self.field.adapt("next:"+k,self.previous,v[k])
        self.previous=v
        return self.changes

