"""Continuity test for new normalization and composite relation variants.
No production state/format integration. Explicit family and operating traces."""
import json,numpy as np
from test_continuity import snapshot,restore
from adaptive_normalization import NormBank,AdaptiveSource
from composition_revision import CompositeBank
def export(b):
    s=snapshot(b)
    if isinstance(b,NormBank):
        s['family']='adaptive_normalization'
        s['normalization']={k:dict(fm=v.fm.tolist(),fv=v.fv.tolist(),eta=v.eta.tolist()) for k,v in b.sources.items()}
    elif isinstance(b,CompositeBank):
        s['family']='normalized_composites'
        s['orig']={k:[i,x.tolist()] for k,(i,x) in b.orig.items()}
        s['cursors']=[[list(k),list(v)] for k,v in b.cursors.items()]
        s['composite_ids']=[[list(k),v] for k,v in b.composite_ids.items()]
    else:raise ValueError("family")
    return s
def bring(s,gap=False):
    b=restore(s,gap)
    if s['family']=='adaptive_normalization':
        r=NormBank()
        for k,v in b.sources.items():
            a=AdaptiveSource(v.n);a.__dict__.update(v.__dict__)
            for f in ['fm','fv','eta']:
                w=np.array(s['normalization'][k][f],float)
                if w.shape!=(v.n,) or not np.isfinite(w).all():raise ValueError("normalization")
                setattr(a,f,w)
            b.sources[k]=a
        r.__dict__.update(b.__dict__)
    elif s['family']=='normalized_composites':
        r=CompositeBank();r.__dict__.update(b.__dict__)
        r.composite_ids={tuple(k):v for k,v in s['composite_ids']}
        r.orig={} if gap else {k:(i,np.array(x,float)) for k,(i,x) in s['orig'].items()}
        r.cursors={} if gap else {tuple(k):tuple(v) for k,v in s['cursors']}
    else:raise ValueError("family")
    return r
def test(cls):
    rng=np.random.default_rng(1000);x=rng.choice([-1.,1.],300);z=rng.choice([-1.,1.],300);y=x*z+.1*rng.normal(size=300)
    a=cls()
    def feed(bank,i):
        fn=bank.receive if isinstance(bank,CompositeBank) else bank.contact
        for k,v in [('a',x[i]),('c',z[i]),('b',y[i])]:fn(k,i,[v])
    for i in range(150):feed(a,i)
    b=bring(json.loads(json.dumps(export(a))))
    for i in range(150,300):feed(a,i);feed(b,i)
    assert export(a)==export(b)
    g=bring(export(a),gap=True)
    assert all(s.last is None for s in g.sources.values())
    if isinstance(g,CompositeBank):assert not g.orig and not g.cursors
    return True
if __name__=='__main__':
    print(json.dumps(dict(norm_exact=test(NormBank),composite_exact=test(CompositeBank),contacts_per_variant=450,unknown_gap_discards_pairing=True)))
