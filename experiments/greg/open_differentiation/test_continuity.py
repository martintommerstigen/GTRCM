"""Continuity of local sensitivity with ordered contact identity.
Small JSON test, not production G89 integration. No raw archive; latest
normalized trace is operational only, not a record of the stream.
"""
import json,numpy as np
from local_relations import Source,Edge
from ordered_relations import OrderedBank
def snapshot(bank):
    return dict(schema=1,mode=bank.mode,max_sources=bank.max_sources,max_dim=bank.max_dim,
      sources={k:dict(n=s.n,count=s.count,ident=s.ident,mu=s.mu.tolist(),var=s.var.tolist(),last=None if s.last is None else s.last.tolist()) for k,s in bank.sources.items()},
      edges=[dict(a=a,b=b,C=e.C.tolist(),fast=e.fast.tolist(),noise=e.noise,count=e.count,mode=e.mode,last=list(e.last),mobility=e.mobility) for (a,b),e in bank.edges.items()])
def restore(d,gap=False):
    if d['schema']!=1:raise ValueError("schema")
    b=OrderedBank(d['mode'],d['max_sources'],d['max_dim'])
    def arr(x,shape):
        a=np.array(x,float)
        if a.shape!=shape or not np.isfinite(a).all():raise ValueError("shape")
        return a
    for k,v in d['sources'].items():
        s=Source(v['n']);s.count=v['count'];s.ident=v['ident'];s.mu=arr(v['mu'],(s.n,));s.var=arr(v['var'],(s.n,))
        if (s.var<0).any():raise ValueError("variance")
        s.last=None if gap or v['last'] is None else arr(v['last'],(s.n,));b.sources[k]=s
    for v in d['edges']:
        a,c=v['a'],v['b'];l,r=b.sources[a],b.sources[c]
        e=Edge(l.n,r.n,v['mode']);e.C=arr(v['C'],e.C.shape);e.fast=arr(v['fast'],e.C.shape)
        e.noise=float(v['noise']);e.count=v['count'];e.mobility=float(v['mobility'])
        if not np.isfinite(e.noise) or e.noise<0 or not np.isfinite(e.mobility):raise ValueError("stats")
        e.last=(l.ident,r.ident) if gap else tuple(v['last']);b.edges[a,c]=e
    return b
if __name__=='__main__':
    r=np.random.default_rng(500);x=r.normal(size=(500,5));y=x[:,:3]+r.normal(0,.15,(500,3))
    a=OrderedBank()
    for i in range(250):a.contact('a',i,x[i]);a.contact('b',i,y[i])
    d=json.loads(json.dumps(snapshot(a)));b=restore(d);gap=restore(d,gap=True)
    prev=gap.edges['a','b'].count
    gap.contact('a',250,x[250]);assert gap.edges['a','b'].count==prev
    gap.contact('b',250,y[250]);assert gap.edges['a','b'].count==prev+1
    for i in range(250,500):
      for key,v in [('a',x[i]),('b',y[i])]:
        a.contact(key,i,v);b.contact(key,i,v)
    assert snapshot(a)==snapshot(b)
    print(json.dumps(dict(exact=True,contacts_after_restore=500,unknown_gap_no_pair=True,next_real_pair_once=True)))
