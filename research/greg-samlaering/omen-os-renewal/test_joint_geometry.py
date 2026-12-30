"""G95 schema 8 -> 9 on verified actual checkpoint, detached physical probes."""
import sys,os,json,hashlib,tempfile,time,copy,fcntl
from pathlib import Path
import numpy as np
H=Path.home();L=Path(__file__).resolve().parent;O=H/'claude/hel-greg/ytre/oeyeblikk'
sys.path[:0]=[str(L),str(O),str(O/'g94')]
import g95_organ as g
from contact import Contact
from native_protocol import Native
R=H/'Dokumenter/rustworld-grunn-2026-12-03/evidence/attention-continuity-20261205/state/greg-felt-v1/g89-generations'
def digest(p):
    with p.open('rb') as f:return hashlib.file_digest(f,'sha256').hexdigest()
def checkpoint():
    ptr=json.loads((R/'CURRENT.json').read_text())['history'][0];p=R/ptr['id']
    assert digest(p/'manifest.json')==ptr['manifest_sha']
    m=json.loads((p/'manifest.json').read_text())
    assert set(m['files'])=={'meta.json','projection.npy','runtime.json','runtime.npz','spor.json','weights.npy'}
    for n,v in m['files'].items():assert (p/n).stat().st_size==v['size'] and digest(p/n)==v['sha256']
    return ptr,m,json.loads((p/'runtime.json').read_text())['g94']
def exact(state,j):
    old=np.asarray(state['W'],np.float32);d=old.shape[0]
    assert d==458 and g.D==462 and np.array_equal(old[:,0],j.W[:d,0])
    for i in range(3):
        assert np.array_equal(old[:,1+i*d:1+(i+1)*d],j.W[:d,1+i*g.D:1+i*g.D+d])
        assert not j.W[:d,1+i*g.D+d:1+(i+1)*g.D].any()
    assert not j.W[d:].any() and np.array_equal(j.C,np.asarray(state['C'],np.float32))
    assert j.state()['schema']==9 and j.influence.state()==state['local_influence']
    assert j.voice_authority.state()==state['g106_voice'] and dict(j.count)['migration_native_geometry']==1
def record(p,cap,used,action):
    c=Contact(p)
    try:
        assert fcntl.fcntl(c.w,fcntl.F_SETPIPE_SZ,cap)==cap
        while used:used-=os.write(c.w,b'\0'*min(used,4096))
        n=Native(c,p.parent/'pause')
        return {'v':1,'at_ns':time.time_ns(),'receipt':n.act(action,{'worker':False})}
    finally:c.close()
def run():
    ptr,m,state=checkpoint();assert state['schema']==8
    with tempfile.TemporaryDirectory() as td:
        p=Path(td);(p/'greg-visual').mkdir();j=g.Joint(p,p/'no-arm',state=state);exact(state,j)
        again=g.Joint(p,p/'no-arm',state=j.state());assert np.array_equal(again.W,j.W) and np.array_equal(again.C,j.C)
        r0=record(p/'large',65536,32768,'write');r1=record(p/'small',4096,2048,'write')
        assert r0['receipt']['before']==r1['receipt']['before']
        assert r0['receipt']['effect']['accepted'] and not r1['receipt']['effect']['accepted']
        geo0=g.native_geometry_features(r0);geo1=g.native_geometry_features(r1)
        assert len(geo0)==len(geo1)==4 and geo0!=geo1
        short=record(p/'partial',4096,2048,'drain')
        assert short['receipt']['effect']['amount']==2048 and g.native_body_features(short)[2][-1]==.5
        assert g.native_geometry_features(short) is not None
        bad=copy.deepcopy(short);bad['receipt']['effect']['amount']=4096
        assert g.native_body_features(bad)==(None,None,None) and g.native_geometry_features(bad) is None
        old=copy.deepcopy(r0)
        del old['receipt']['geometry_before'];del old['receipt']['geometry_after']
        assert g.native_body_features(old)[2] and g.native_geometry_features(old) is None
        out=p/'greg-visual/native-body.json'
        r0['at_ns']=time.time_ns();out.write_text(json.dumps(r0))
        j.hub.poll();n0=j.hub.count['native_geometry_received'];assert n0==1
        j.hub.poll();assert j.hub.count['native_geometry_received']==n0
        dup=copy.deepcopy(r0);dup['at_ns']=time.time_ns();out.write_text(json.dumps(dup));j.hub.poll();assert j.hub.count['native_geometry_received']==n0
        j.hub.pending['native_body'].clear();j.hub.pending['native_geometry'].clear();j.hub.held.clear()
        start=time.time_ns()+50_000_000
        for i,r in enumerate((r0,r1,short)):
            t=start+i*g.DT
            j.hub.put('native_body',t,g.native_body_features(r)[2],t);j.hub.put('native_geometry',t,g.native_geometry_features(r),t)
            # Detached zero acoustic inputs only; measured physical targets.
            j.observe(t,np.zeros(9),np.zeros(9),False,np.zeros(11),np.zeros(11,bool))
        assert j.count['native_geometry_trained_targets']==8 and np.any(j.W[458:]!=0)
        assert j.geometry_compare['physical_n']>0
        assert j.count['native_geometry_context_frames']==2
        print(json.dumps({'generation':ptr['id'],'manifest':ptr['manifest_sha'],'verified_payloads':6,
          'field_n':m['n'],'spor_n':m['spor_n'],'old_schema':8,'new_schema':9,'old_dim':458,'new_dim':462,
          'old_W_C_exact':True,'prior_influence_and_voice_exact':True,'roundtrip_exact':True,'same_ratio_distinct':True,
          'partial_verified':True,'invalid_and_legacy_unknown':True,'dedup':True,
          'fresh_geometry_targets':j.count['native_geometry_trained_targets'],'geometry_context_frames':j.count['native_geometry_context_frames'],
          'new_rows_changed':int(np.sum(np.any(j.W[458:]!=0,axis=1)))},sort_keys=True))
if __name__=='__main__':run()
