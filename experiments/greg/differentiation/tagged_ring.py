"""Tagged bounded sample ring (candidate, no device I/O).
Source must provide a genuine absolute sample identity; file mtime is not proof.
A source discontinuity is handled by a new ring/epoch, not by reusing ids.
Only latest horizon is retained. Unknown or overwritten is None, not zero.
"""
import numpy as np

class TaggedRing:
    def __init__(self,n):
        if n<=0:raise ValueError("capacity")
        self.n=n;self.data=np.zeros(n,dtype=np.int16)
        self.tag=np.full(n,-1,dtype=np.int64)
        self.available=np.full(n,-1,dtype=np.int64)
        self.valid=np.zeros(n,dtype=bool);self.latest=-1
    def ingest(self,start,samples,available):
        if type(start) is not int or type(available) is not int or start<0 or available<0:
            raise ValueError("source identity/availability")
        x=np.asarray(samples)
        if x.ndim!=1 or x.dtype!=np.int16:raise ValueError("expected int16 source samples")
        if not len(x):return dict(fresh=0,held=0,conflict=0,expired=0)
        end=start+len(x)-1
        if end>np.iinfo(np.int64).max or available>np.iinfo(np.int64).max:
            raise ValueError("index overflow")
        self.latest=max(self.latest,end)
        receipt=dict(fresh=0,held=0,conflict=0,expired=0)
        for i,v in enumerate(x,start):
            if i<=self.latest-self.n:
                receipt["expired"]+=1;continue
            j=i%self.n
            if self.tag[j]==i:
                if self.valid[j] and self.data[j]==v:
                    receipt["held"]+=1
                    # repeat doesn't move first availability backwards
                elif self.valid[j]:
                    self.valid[j]=False;receipt["conflict"]+=1
                else:receipt["conflict"]+=1  # cannot silently restore conflicted contact
            elif self.tag[j]>i:
                receipt["expired"]+=1
            else:
                self.data[j]=v;self.tag[j]=i;self.available[j]=available
                self.valid[j]=True;receipt["fresh"]+=1
        return receipt
    def window(self,start,end,at):
        """Exclusive end; returns None if any sample is unknown.
        'at' is local availability boundary, not a universal clock.
        No historical reconstruction after conflicting/lost contacts."""
        if not (0<=start<=end and end-start<=self.n):raise ValueError("window")
        ix=np.arange(start,end,dtype=np.int64)
        j=ix%self.n
        ok=(self.tag[j]==ix)&self.valid[j]&(self.available[j]<=at)&(ix>self.latest-self.n)
        if not np.all(ok):return None
        return self.data[j].copy()
    def known(self,start,end,at):
        if not (0<=start<=end and end-start<=self.n):raise ValueError("window")
        ix=np.arange(start,end,dtype=np.int64);j=ix%self.n
        return (self.tag[j]==ix)&self.valid[j]&(self.available[j]<=at)&(ix>self.latest-self.n)
