"""Revision: keep both ordered histories separately. A->B receipt is distinct
from B->A, and neither is a causal claim. No designated semantic output.
"""
import numpy as np
from local_relations import Bank,Source,Edge
class OrderedBank(Bank):
    def contact(self,key,ident,x):
        if key not in self.sources:
            if len(self.sources)>=self.max_sources or not 0<len(x)<=self.max_dim:raise ValueError("capacity")
            self.sources[key]=Source(len(x))
        a=self.sources[key]
        if not a.receive(ident,x):return 0
        updates=0
        for other,b in self.sources.items():
            if other==key or b.last is None:continue
            # Incoming receipt can complete only an ordered other->key pair.
            k=(other,key)
            if k not in self.edges:
                self.edges[k]=Edge(b.n,a.n,self.mode)
                self.edges[k].last=(b.ident,a.ident);continue
            if b.count<=32 or a.count<=32:continue
            updates+=self.edges[k].observe(b.last,a.last,(b.ident,a.ident))
        return updates
    def direction(self,a,b):
        e=self.edges[(a,b)]
        u,s,v=np.linalg.svd(e.C,full_matrices=False)
        return u[:,0],float(s[0])
    def map(self,a,b,values):
        return self.edges[(a,b)].C.T@self.sources[a].project(values)
