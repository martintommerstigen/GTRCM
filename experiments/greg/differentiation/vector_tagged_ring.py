"""Vectorized implementation of TaggedRing.ingest, same reference semantics.
Still requires genuine source sample indices and producer contract.
"""
import numpy as np
from tagged_ring import TaggedRing

class VectorTaggedRing(TaggedRing):
    def ingest(self,start,samples,available):
        if type(start) is not int or type(available) is not int or start<0 or available<0:
            raise ValueError("source identity/availability")
        x=np.asarray(samples)
        if x.ndim!=1 or x.dtype!=np.int16:raise ValueError("expected int16 source samples")
        result=dict(fresh=0,held=0,conflict=0,expired=0)
        if not len(x):return result
        end=start+len(x)-1
        if end>np.iinfo(np.int64).max or available>np.iinfo(np.int64).max:
            raise ValueError("index overflow")
        self.latest=max(self.latest,end)
        first=max(start,self.latest-self.n+1)
        if first>end:
            result["expired"]=len(x);return result
        result["expired"]=first-start
        # At most N retained distinct absolute ids -> no repeated modulo slots.
        ix=np.arange(first,end+1,dtype=np.int64)
        j=ix%self.n;v=x[first-start:]
        old=self.tag[j];same=old==ix
        held=same & self.valid[j] & (self.data[j]==v)
        clash=same & ~held
        fresh=old<ix
        too_old=old>ix
        self.valid[j[clash]]=False
        jf=j[fresh]
        self.tag[jf]=ix[fresh];self.data[jf]=v[fresh]
        self.available[jf]=available;self.valid[jf]=True
        result["fresh"]=int(fresh.sum());result["held"]=int(held.sum())
        result["conflict"]=int(clash.sum());result["expired"]+=int(too_old.sum())
        return result
