"""A3: packed, sparse, CPU-only bounded cost measurement; not production Greg."""
import numpy as np
import json,resource,time,gc,sys

class Packed:
    def __init__(self,n,fan=8):
        if n<=fan or n>1_000_000 or fan!=8:raise ValueError('bounded probe')
        self.n=n;self.fan=fan
        self.src=np.empty((n,fan),np.uint32)
        for lo in range(0,n,16384):
            hi=min(n,lo+16384)
            self.src[lo:hi]=(np.arange(lo,hi,dtype=np.uint32)[:,None]+np.arange(1,fan+1,dtype=np.uint32))%n
        self.w=np.zeros((n,fan),np.float32)
        self.pair=np.zeros((n,fan),np.uint32)
        self.val=np.zeros(n,np.float32)
        self.seen=np.zeros(n,np.uint32)
        self.known=np.zeros(n,np.bool_)
        self.target_seen=np.zeros(n,np.uint32)
        self.edges_updated=0
    @property
    def bytes(self):
        return sum(a.nbytes for a in (self.src,self.w,self.pair,self.val,self.seen,self.known,self.target_seen))
    def offer(self,ids,seq,x,known=True):
        fresh=seq>self.seen[ids];rows=ids[fresh]
        self.seen[rows]=seq
        self.val[rows]=x[fresh];self.known[rows]=np.broadcast_to(known,ids.shape)[fresh]
    def predict(self,rows):
        s=self.src[rows];w=self.w[rows]
        return np.sum(w*self.val[s],axis=1),self.known[s].all(axis=1)
    def meet(self,rows,seq,y):
        fresh=seq>self.target_seen[rows]
        rows=rows[fresh];y=y[fresh]
        self.target_seen[rows]=seq
        s=self.src[rows];ready=self.known[s].all(axis=1)
        rows=rows[ready];y=y[ready];s=s[ready]
        key=self.seen[s];w=self.w[rows]
        x=self.val[s];eligible=key>self.pair[rows]
        err=y-np.sum(w*x,axis=1)
        den=.05+np.sum(x*x*eligible,axis=1)
        dw=.20*(err/den)[:,None]*x*eligible
        self.w[rows]=np.clip(w+dw,-4,4)
        self.pair[rows]=np.maximum(self.pair[rows],key)
        self.edges_updated+=int(eligible.sum())
def probe(n):
    start=time.perf_counter();f=Packed(n);alloc=time.perf_counter()-start
    active=np.arange(0,n,100,dtype=np.uint32)
    ids=np.unique(f.src[active].ravel())
    rng=np.random.default_rng(801+n)
    def new(seq):
        x=rng.uniform(-1,1,len(ids)).astype(np.float32)
        f.offer(ids,seq,x)
        z=f.val[f.src[active]]
        return .65*z[:,0]-.45*z[:,3]
    y=new(1)
    before=float(np.mean((f.predict(active)[0]-y)**2))
    train=time.perf_counter()
    for seq in range(1,73):
        y=new(seq) if seq>1 else y
        f.meet(active,seq,y)
    training=time.perf_counter()-train
    yy=new(73);pred,ready=f.predict(active);final=float(np.mean((pred-yy)**2))
    assert ready.all() and final<.15*before
    f.meet(active,73,yy);a=f.w[active].copy();p=f.pair[active].copy();count=f.edges_updated
    f.meet(active,73,yy)
    assert np.array_equal(f.w[active],a) and np.array_equal(f.pair[active],p) and count==f.edges_updated
    # Only designated target rows were changed (independent verification).
    assert int(np.count_nonzero(np.any(f.w!=0,axis=1)))==len(active)
    row=active[:1];s=f.src[row][0,0:1];a=f.w[row].copy()
    f.offer(s,74,np.zeros(1,np.float32),False);f.meet(row,74,np.ones(1,np.float32))
    assert np.array_equal(f.w[row],a)
    result=dict(units=n,edges=n*f.fan,active=len(active),array_bytes=f.bytes,
        maxrss_kib=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,allocation_s=alloc,training_s=training,
        before_mse=before,third_holdout_mse=final,edge_updates=f.edges_updated,
        edge_updates_per_second=(72*len(active)*f.fan)/training)
    del f;gc.collect()
    return result
if __name__=='__main__':
    for n in (9001,100000,1000000):
        with open('/proc/meminfo') as f:
            free=int(next(x for x in f if x.startswith('MemAvailable:')).split()[1])
        if free<2*1024*1024:raise SystemExit('memory guard')
        print(json.dumps(probe(n)),flush=True)
