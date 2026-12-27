from pathlib import Path
from tempfile import TemporaryDirectory
import json,os,time
import numpy as np
import g94_organ as G4
import g95_organ as G5
from g95_sources import Extra,keys,pose
root=Path(os.environ.get('G95_TEST_G89_ROOT',str(Path.home()/'Dokumenter/rustworld-grunn-2026-12-03/evidence/attention-continuity-20261205/state/greg-felt-v1/g89-generations')))
old=None
if (root/'CURRENT.json').is_file():
 for e in json.loads((root/'CURRENT.json').read_text())['history']:
    q=json.loads((root/e['id']/'runtime.json').read_text()).get('g94',{})
    if q.get('schema')==1:old=q;break
if old is None:
    # Portable mathematical control, labelled as synthetic; never claim it is Greg.
    with TemporaryDirectory() as fixture:
        a=G4.Joint(Path(fixture),Path(fixture)/'arm')
        r=np.random.default_rng(95);a.W[:]=r.normal(0,.001,a.W.shape);a.C[:]=r.normal(0,.001,a.C.shape)
        a.count['frames']=123
        old=a.state()
    print('Synthetic schema-1 fixture (no available old checkpoint)')
else:print('Actual schema-1 checkpoint')
assert old['schema']==1
rng=np.random.default_rng(95)
w=np.asarray(old['W'],np.float32);c=np.asarray(old['C'],np.float32)
w2=G5.migrate_matrix(w,109,G5.D,G5.D);c2=G5.migrate_matrix(c,29,29,18)
err=[]
for i in range(500):
 v=rng.uniform(-1,2,109);v[rng.random(109)<.15+i%8*.1]=np.nan;a=rng.random(109)
 x=G4.features(v,a);xx=G5.features(np.r_[v,np.full(G5.D-109,np.nan)],np.r_[a,np.ones(G5.D-109)])
 err.append(np.max(np.abs((w*x).sum(axis=1)-(w2[:109]*xx).sum(axis=1))))
 err.append(np.max(np.abs((c*G4.features(v[:29],a[:29])).sum(axis=1)-(c2*G5.features(v[:29],a[:29])).sum(axis=1))))
print('migration old checkpoint, max response delta',float(max(err)),'max coefficient',float(np.max(abs(w2))))
assert max(err)<5e-6
assert np.max(np.abs(w2))<2.
assert np.all(w2[109:]==0)
assert G5.features(np.full(G5.D,np.nan),np.ones(G5.D)).sum()==1.
assert abs(float(np.square(G5.features(np.r_[np.full(109,np.nan),np.zeros(128),np.full(G5.D-237,np.nan)],np.ones(G5.D))).sum())-3.)<1e-5
with TemporaryDirectory() as tmp:
 p=Path(tmp);(p/'greg-visual').mkdir()
 arm=p/'arm';j=G5.Joint(p,arm,state=old)
 assert j.count['frames']==old['count']['frames'] and not j.evals
 assert j.hub.last==old['hub']['last']
 r=json.loads(json.dumps(j.state(),allow_nan=False));q=G5.Joint(p,arm,state=r)
 assert np.array_equal(j.W,q.W);assert np.array_equal(j.C,q.C)
 assert q.hub.last==j.hub.last
 # Source adapter receives actual snapshot with two simultaneous notes, not mean pitch.
 j.hub.extra.dtx=p/'dtx-not-present.json'
 s=p/'greg-visual/oxygen-notes.json'
 t=time.time_ns()
 def put(path,data,stamp):
    path.write_text(json.dumps(data));os.utime(path,ns=(stamp,stamp))
 put(s,[True,[[60,100,1,True],[72,50,10,True]]],t-1000)
 j.hub.extra.poll(j.hub);t=time.time_ns()+G5.DT
 v,f,a=j.hub.frame(t);sl=G5.SL['keyboard'];l=sl.start-29
 assert v[l+60]>v[l+72]>0 and not f[l:l+128].any()
 # A new state becomes an actual distinct target; context-only samples do not.
 time.sleep(.12);t=time.time_ns();put(s,[True,[[60,100,100,False],[72,50,110,True]]],t)
 j.hub.extra.poll(j.hub);t=time.time_ns()+G5.DT
 # frame sequence continuity (advance frames without fabricated target).
 j.hub.frame_end=t-G5.DT
 v,f,a=j.hub.frame(t)
 assert v[l+60]<0 and v[l+72]>0 and f[l:l+128].all()
 time.sleep(.55);t=time.time_ns();put(s,[True,[[60,100,600,False],[72,50,610,True]]],t)
 j.hub.extra.poll(j.hub);t=time.time_ns()+G5.DT;j.hub.frame_end=t-G5.DT
 v,f,a=j.hub.frame(t);assert v[l+60]<0 and not f[l:l+128].any()
 time.sleep(.12);t=time.time_ns();put(s,[False,[]],t)
 j.hub.extra.poll(j.hub);t=time.time_ns()+G5.DT;j.hub.frame_end=t-G5.DT
 v,f,a=j.hub.frame(t);assert not np.isfinite(v[l:l+128]).any() and not f[l:l+128].any()
 assert v[G5.SL['keyboard_link'].start-29]==0
 assert not np.isfinite(v[G5.SL['house_self'].start-29:G5.SL['house_self'].stop-29]).any()
 # DTX: startup old hit skipped, distinct seq follows once, disconnected unknown.
 dtx=p/'dtx.json';j.hub.extra.dtx=dtx
 time.sleep(.12);t=time.time_ns();put(dtx,dict(connected=True,last_seq=10,hits=[dict(seq=10,at=t,note=42,velocity=90)]),t)
 j.hub.extra.poll(j.hub);assert j.hub.last['_dtx_seq']==10 and not j.hub.count['dtx_hit_received']
 time.sleep(.12);t=time.time_ns();put(dtx,dict(connected=True,last_seq=11,hits=[dict(seq=10,at=t-1,note=42,velocity=90),dict(seq=11,at=t,note=10,velocity=100)]),t)
 j.hub.extra.poll(j.hub);assert j.hub.count['dtx_hit_received']==1
 time.sleep(.12);j.hub.extra.poll(j.hub);assert j.hub.count['dtx_hit_received']==1
 # Relation to other avatar only if both fresh in same room.
 time.sleep(.12);t=time.time_ns()
 put(p/'atelier-house-greg.json',dict(at=t/1e9,room='one',x=100,y=0,z=20,yaw=90),t)
 put(p/'atelier-house-martin.json',dict(at=t/1e9,room='one',x=300,y=0,z=20,yaw=0),t)
 j.hub.extra.poll(j.hub);t=time.time_ns()+G5.DT;j.hub.frame_end=t-G5.DT
 v,f,a=j.hub.frame(t)
 assert v[G5.SL['house_self'].start-29]==100/1600
 k=G5.SL['house_relation'].start-29;assert v[k]==1 and abs(v[k+1]-.125)<1e-9
 print('PASS migration, layout, contextual keyboard snapshots, DTX dedup, own/other avatar identity, restored state')
