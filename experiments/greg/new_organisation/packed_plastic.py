"""Packed A4: local recruitment and release, bounded sparse research probe."""
import numpy as np
import json,time,resource,gc
from packed import Packed

class Plastic(Packed):
    def __init__(self,n):
        super().__init__(n)
        shape=self.w.shape
        self.active=np.zeros(shape,np.bool_)
        self.xy=np.zeros(shape,np.float32);self.xx=np.zeros(shape,np.float32);self.yy=np.zeros(shape,np.float32)
        self.npair=np.zeros(shape,np.uint16);self.credit=np.zeros(shape,np.uint8)
        self.peak=np.zeros(shape,np.float32);self.dormant=np.zeros(shape,np.float32)
        self.renewals=np.zeros(n,np.uint16);self.recruited=np.zeros(n,np.uint16)
        if self.bytes>400_000_000:raise ValueError('budget')
    @property
    def bytes(self):
        return sum(v.nbytes for v in vars(self).values() if isinstance(v,np.ndarray))
    def meet(self,rows,seq,y):
        fresh=seq>self.target_seen[rows];rows=rows[fresh];y=y[fresh]
        self.target_seen[rows]=seq
        if not len(rows):return
        s=self.src[rows];act=self.active[rows];known=self.known[s];keys=self.seen[s]
        # Consume contact positions if part of an established model is unknown;
        # neither residual nor evidence masquerades as an observation of it.
        ready=(known|~act).all(axis=1)
        bad=rows[~ready]
        self.pair[bad]=np.maximum(self.pair[bad],keys[~ready])
        rows=rows[ready];y=y[ready];s=s[ready];act=act[ready];known=known[ready];keys=keys[ready]
        if not len(rows):return
        pair=self.pair[rows];new=(keys>pair)&known;w=self.w[rows];x=self.val[s]
        x=np.where(known,x,0.)
        err=y-np.sum(w*x,axis=1)
        # Pre-update signal: active partial response or inactive residual.
        resp=err[:,None]+np.where(act,w*x,0.)
        rate=np.where(act,np.float32(.02),np.float32(.06))*new
        xy=self.xy[rows]*(1-rate)+rate*x*resp
        xx=self.xx[rows]*(1-rate)+rate*x*x
        yy=self.yy[rows]*(1-rate)+rate*resp*resp
        ns=np.minimum(self.npair[rows].astype(np.uint32)+new,65535).astype(np.uint16)
        strength=xy/np.sqrt(np.maximum(1e-12,xx*yy))
        evidence=act&new
        credit=np.clip(self.credit[rows].astype(np.int16)+np.where(evidence,np.where((ns>=64)&(np.abs(strength)<=.20),1,-2),0),0,64).astype(np.uint8)
        active_new=act&new
        norm=.05+np.sum(x*x*active_new,axis=1)
        w=np.clip(w+.12*(err/norm)[:,None]*x*active_new,-4,4)
        peak=np.maximum(self.peak[rows],np.abs(w))
        dormant=self.dormant[rows]
        # Candidate has measured history; locality is selected by the topology.
        eligible=(~act)&(ns>=24)&(np.abs(strength)>=.70)&known
        weakness=act&(credit>=32)
        full=act.sum(axis=1)>=2
        choice=eligible.any(axis=1)&(~full|weakness.any(axis=1))
        chosen=np.nonzero(choice)[0]
        if len(chosen):
            newcol=np.argmax(np.where(eligible,np.abs(strength),-1),axis=1)[chosen]
            replacing=chosen[full[chosen]]
            if len(replacing):
                oldcol=np.argmax(np.where(weakness,credit.astype(np.int16),-1),axis=1)[replacing]
                dormant[replacing,oldcol]=w[replacing,oldcol]
                act[replacing,oldcol]=False;w[replacing,oldcol]=0.
                for a in (xy,xx,yy,ns,credit):a[replacing,oldcol]=0
                self.renewals[rows[replacing]]+=1
            act[chosen,newcol]=True;w[chosen,newcol]=0.
            for a in (xy,xx,yy,ns,credit):a[chosen,newcol]=0
            self.recruited[rows[chosen]]+=1
        self.w[rows]=w;self.active[rows]=act
        self.xy[rows]=xy;self.xx[rows]=xx;self.yy[rows]=yy
        self.npair[rows]=ns;self.credit[rows]=credit;self.peak[rows]=peak;self.dormant[rows]=dormant
        self.pair[rows]=np.maximum(pair,keys);self.edges_updated+=int(active_new.sum())

def test(n,stride):
    st=time.perf_counter()
    f=Plastic(n);rows=np.arange(0,n,stride,dtype=np.uint32);ids=np.unique(f.src[rows].ravel())
    rng=np.random.default_rng(10000+n);seq=0;phases=[]
    for idx in (3,6,3):
        for _ in range(600):
            seq+=1;f.offer(ids,seq,rng.uniform(-1,1,len(ids)).astype(np.float32))
            x=f.val[f.src[rows]]
            y=1.2*x[:,0]+.85*x[:,idx]
            f.meet(rows,seq,y)
        exact=np.mean(f.active[rows,0]&f.active[rows,idx]&(f.active[rows].sum(axis=1)==2))
        seq+=1;f.offer(ids,seq,rng.uniform(-1,1,len(ids)).astype(np.float32))
        x=f.val[f.src[rows]];y=1.2*x[:,0]+.85*x[:,idx]
        pred,known=f.predict(rows);mse=float(np.mean((pred-y)**2));zero=float(np.mean(y*y))
        phases.append({'phase':idx,'exact_fraction':float(exact),'mse':mse,'zero_holdout':zero})
        # Report before assertion, so negative cases survive.
        print(json.dumps({'n':n,**phases[-1]}),flush=True)
        assert exact>=.95 and mse<.15*zero
        f.meet(rows,seq,y)
    snapshot=[a[rows].copy() for a in (f.w,f.active,f.xy,f.pair,f.npair,f.credit,f.recruited,f.renewals)]
    f.meet(rows,seq,y)
    assert all(np.array_equal(x,a[rows]) for x,a in zip(snapshot,(f.w,f.active,f.xy,f.pair,f.npair,f.credit,f.recruited,f.renewals)))
    row=rows[:1];ss=f.src[row][0,np.nonzero(f.active[row][0])[0][:1]]
    assert len(ss)==1
    seq+=1;f.offer(ss,seq,np.zeros(1,np.float32),False);w=f.w[row].copy();c=f.credit[row].copy();k=f.npair[row].copy()
    f.meet(row,seq,np.ones(1,np.float32));assert np.array_equal(w,f.w[row]) and np.array_equal(c,f.credit[row]) and np.array_equal(k,f.npair[row])
    assert np.count_nonzero(f.recruited)==len(rows)
    assert np.count_nonzero(np.any(f.active,axis=1))==len(rows)
    assert np.count_nonzero(np.any(f.npair>0,axis=1))==len(rows)
    result={'units':n,'active_cells':len(rows),'candidate_edges':n*8,'bytes':f.bytes,
        'maxrss_kib':resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,
        'runtime_s':time.perf_counter()-st,'recruits':int(f.recruited.sum()),'renewals':int(f.renewals.sum()),'active_edge_updates':f.edges_updated,'phases':phases}
    del f;gc.collect();return result

if __name__=='__main__':
    for n,stride in ((9001,100),(1000000,1000)):
        with open('/proc/meminfo') as h:
            free=int(next(x for x in h if x.startswith('MemAvailable:')).split()[1])
        if free<3*1024*1024:raise SystemExit('memory guard')
        print(json.dumps(test(n,stride)),flush=True)
