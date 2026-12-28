"""G105: read-only checkpoint test, synthetic cues, never load the live process."""
import json, hashlib
from pathlib import Path
import numpy as np

ROOT=Path.home()/'Dokumenter/rustworld-grunn-2026-12-03/evidence/attention-continuity-20261205/state/greg-felt-v1/g89-generations'
ENTRIES=[
('g-9710018-ace8f661305747a68ed49d81b0fc6696','d55526b8924d2c6bca3a8c4f1ba2b86d9b1bb306e7945caa0c39b92565bb7d4f'),
('g-9719451-a6663927e7784ecdac91c6ba39e3a5f6','dc1fd0147abe1669cf5ace1a69741a9b4ef1685196789dc952f34ebcd39a3305'),
('g-9749446-f09da8d3475140a4b8d5b7c2823fceec','5c5468fce71161e6a70f942c6b121ff5923ca048e4f7db850d9c465559502f35')]
def read(ident,digest):
    p=ROOT/ident
    raw=(p/'manifest.json').read_bytes()
    assert hashlib.sha256(raw).hexdigest()==digest
    for k,v in json.loads(raw)['files'].items():
        with (p/k).open('rb') as f:
            assert hashlib.file_digest(f,'sha256').hexdigest()==v['sha256'],k
    return json.loads((p/'runtime.json').read_bytes())
def cues():
    # G101 geometry, one linked stroke per receipt; same context, reverse direction.
    for y in (.125,.375,.625,.875):
        for plane in (0,4,8):
            for p,q in [((.125,y),(.875,y)),((y,.125),(y,.875))]:
                def c(a,b):
                    grid=np.zeros((4,4))
                    for u in np.linspace(0,1,17):
                        x,z=np.asarray(a)*u+np.asarray(b)*(1-u)
                        grid[min(3,int(z*4)),min(3,int(x*4))]=1
                    d=np.asarray(a)-b
                    return np.r_[grid.ravel(),a,[0,0],d,np.abs(d),plane/8]
                yield c(p,q),c(q,p)
def source_block(w,sl):
    d=w.shape[0]
    return np.concatenate([w[:18,1+i*d+sl.start:1+i*d+sl.stop] for i in range(3)],1)
def measure(r):
    s=r['g94'];w=np.asarray(s['W'],np.float32);d=w.shape[0]
    assert s['schema']==5 and w.shape==(319,958)
    cursor=29;sl={}
    for k,n in s['layout']:
        sl[k]=slice(cursor,cursor+n);cursor+=n
    assert cursor==d and sl['surface_other'].stop-sl['surface_other'].start==25
    stats={}
    for name in ('surface_other','surface_own'):
        x=source_block(w,sl[name])
        # Equal knownness and age cancel. Difference = W_value (a-b), before clipping.
        V=x[:,:25]
        diffs=np.array([V@(a-b) for a,b in cues()])
        assert np.max(np.abs(V@(np.ones(25)-np.ones(25))))==0
        assert np.max(np.abs(V@np.zeros(25)))==0
        assert np.max(np.abs(diffs+np.array([V@(b-a) for a,b in cues()])))<1e-12
        stats[name]=dict(nonzero=[int(np.count_nonzero(x[:9])),int(np.count_nonzero(x[9:]))],
          norm=[float(np.linalg.norm(x[:9])),float(np.linalg.norm(x[9:]))],
          reverse_pairs_distinguished=[int(np.count_nonzero(np.linalg.norm(diffs[:,:9],axis=1)>1e-12)),int(np.count_nonzero(np.linalg.norm(diffs[:,9:],axis=1)>1e-12))],
          reverse_pairs_total=len(diffs),median_l2=[float(np.median(np.linalg.norm(diffs[:,:9],axis=1))),float(np.median(np.linalg.norm(diffs[:,9:],axis=1)))])
    return dict(frames=s['count']['frames'],other=s['hub']['counts'].get('surface_other_consumed',0),other_marks=s['hub']['counts'].get('surface_other_marks',0),
           published=s['local_influence']['published'],gyldig_w=r['gyldig_w'],stats=stats)
if __name__=='__main__':
    out=[]
    for ident,digest in ENTRIES:
        out.append(dict(id=ident,**measure(read(ident,digest))))
    assert out[0]['stats']['surface_other']['nonzero']==[0,0]
    assert out[0]['stats']['surface_other']['reverse_pairs_distinguished']==[0,0]
    print(json.dumps(out,indent=2))
