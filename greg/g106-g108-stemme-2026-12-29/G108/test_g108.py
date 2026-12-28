import json, sys, importlib.util
from pathlib import Path
import numpy as np
from g108_partial import apply_partial
base=[.7,.5,.1,.1,.1,.1,.2,.2,.2]
h=[list(base) for _ in range(7)]
f={'t0':1000000000,'g108_voice':[None]*40}
f['g108_voice'][2]=[.1,.02,-.02,0,0,0,0,0]
f['g108_voice'][4]=[-.1,0,0,0,0,0,0,0]
a,n=apply_partial(f,f['t0'],h)
assert n==2
for i,(x,y) in enumerate(zip(a,h)):
 if i not in (2,4):assert x==y
 assert x[0]==y[0] and abs(sum(x[2:])-sum(y[2:]))<1e-9
assert apply_partial(f,f['t0']+40*20000000,h)==(None,0)
assert apply_partial(f,f['t0']-10*20000000,h)==(None,0)
assert apply_partial(f,f['t0']-2*20000000,h)[1]==2
sil=[[0]+r[1:] for r in h];assert apply_partial(f,f['t0'],sil)==(None,0)
f['g108_voice'][2]=[float('nan')]*8;assert apply_partial(f,f['t0'],h)[1]==1
live=Path.home()/'claude/hel-greg/ytre/oeyeblikk';sys.path[:0]=[str(live),str(live/'g94')]
spec=importlib.util.spec_from_file_location('candidate', 'candidate-joint.py')
m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m)
r=Path.home()/'Dokumenter/rustworld-grunn-2026-12-03/evidence/attention-continuity-20261205/state/greg-felt-v1/g89-generations'
g=r/json.loads((r/'CURRENT.json').read_text())['history'][0]['id']
s=json.loads((g/'runtime.json').read_text())['g94']
from tempfile import TemporaryDirectory
with TemporaryDirectory() as t:
 j=m.Joint(Path(t),Path(t)/'absent',state=s)
 assert j.voice_authority.state()==s['g106_voice']
 j.voice_authority.a[:]=0
 j.voice_authority.a[[2,4],:,0]=2
 j.voice_authority.a[[2,4],:,1]=1
 j.voice_authority.a[[2,4],:,2]=.5
 w=np.zeros((2,40));w[1,[2,4]]=.5
 j.influence.weights=lambda:w
 H=np.full((40,9),.2);W=H.copy()
 j.cached=(10,np.full((40,18),.3));j.cached_known=True
 a,b,c,d=j.publish_cached(10,H,W)
 assert d==0 and np.array_equal(a,H) and np.array_equal(b,W)
 q=j.partial(10)
 assert [i for i,x in enumerate(q) if x is not None]==[2,4]
 assert j.partial(11) is None
 j.cached_known=False;j.publish_cached(10,H,W)
 assert not any(x is not None for x in j.partial(10))
 print('Pass: persisted G106 state; scattered known rows; non-overlap; energy preserved; legacy predictions unchanged.')
