"""G88 field-side source context: bounded operational receipts, not archives."""
import math,json,time
import numpy as np
from source_ledger import SourceLedger
SPECS=(
 ('cpu',0,2,0,'at',1,lambda a:[a['cpu_c']/100,a['psi_cpu']/100]),
 ('gpu',2,5,0,'gpu_at',1,lambda a:[a['gpu_w']/200,a['gpu_c']/100,a['gpu_bruk']/100]),
 ('atelier',5,10,1,'at',1e9,lambda a:[.5+a['x']/4000,.5+a['y']/4000,.5+a['z']/4000,(math.sin(math.radians(a['yaw']))+1)/2,(math.cos(math.radians(a['yaw']))+1)/2]),
 ('ink',10,11,2,'at',1,lambda a:[math.log1p(max(0.,float(a['fresh_marks'])))/math.log1p(5000.)]))
class BodySources:
    def __init__(self,state=None):
        self.sources={k:SourceLedger(b-a,k) for k,a,b,*_ in SPECS}
        self.gap_drops=0
        if state:
            if set(state)!=set(self.sources):raise ValueError("body source schema")
            self.sources={k:SourceLedger.restore(v) for k,v in state.items()}
            self.gap_drops=sum(q.unknown_gap() for q in self.sources.values())
    def poll(self,paths):
        records=[]
        for p in paths:
            try:a=json.loads(p.read_text())
            except (OSError,ValueError,TypeError):a={}
            records.append((a,time.time_ns()))
        for k,l,r,index,field,factor,fn in SPECS:
            data,at=records[index]
            try:
                measured=int(data[field]*factor)
                v=np.clip(np.array(fn(data),float),0.,2.)
            except (ValueError,KeyError,TypeError,OverflowError):
                measured=-1;v=[]
            self.sources[k].ingest(k,measured,at,v)
    def frame(self,t):
        values=np.full(11,np.nan);mask=np.zeros(11,bool);counts={}
        for k,a,b,*_ in SPECS:
            f=self.sources[k].frame(t-20_000_000,t)
            if f.context is not None:values[a:b]=f.context
            mask[a:b]=len(f.receipts)==1 and not f.degraded
            counts[k]=(len(f.receipts),int(mask[a]),len(f.synchronous),int(f.degraded))
        return values,mask,counts
    def context_at(self,t,previous):
        """Forecast bridge into already heard time; do not consume receipts."""
        out=previous.copy()
        for k,a,b,*_ in SPECS:
            q=self.sources[k]
            candidates=[r for r in q.pending if r.available<=t]
            if candidates:out[a:b]=candidates[-1].values
        return out
    def state(self):return {k:q.state() for k,q in self.sources.items()}
