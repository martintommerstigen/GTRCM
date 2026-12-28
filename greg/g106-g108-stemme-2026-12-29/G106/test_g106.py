import json, hashlib, tempfile, sys, importlib.util, os
from pathlib import Path
import numpy as np
from g106_voice import Receipts,VoiceAuthority,fingerprint
P=Path(__file__).parent
ROOT=Path.home()/'Dokumenter/rustworld-grunn-2026-12-03/evidence/attention-continuity-20261205/state/greg-felt-v1/g89-generations'
LIVE=Path.home()/'claude/hel-greg/ytre/oeyeblikk'
def meta(raw,windows=()):
    return dict(fp=fingerprint(raw),contact='test',windows=list(windows))
def ring():
    r=Receipts('/unused');raw=np.zeros(5120,dtype='<i2').tobytes()
    assert not r.admit(raw,dict(fp='bad'),10**12,(10**12,1,10240))
    assert r.window(0,160)==(None,False)
    end=100000; stamp=end*125000
    v=dict(key=[1000,0,3],index=100,offset=0)
    assert r.admit(raw,meta(raw,[v]),stamp,(stamp,2,10240))
    start=end-5119
    a,b=r.window(start+100,160);assert b and np.all(a==0)
    assert not r.window(start+99,160)[1] and r.window(start+99,160)[0] is not None
    assert r.window(start-1,160)==(None,False)
    assert not r.admit(raw,meta(raw),stamp,(stamp,2,10240))
    end2=end+7000;s2=end2*125000
    assert r.admit(raw,meta(raw),s2,(s2,3,10240))
    assert r.window(end+1,160)==(None,False)
    assert r.window(end2-159,160)[0] is not None
    assert not r.admit(raw,meta(raw),stamp,(stamp,2,10240))
    print('receipt: unknown, fingerprint, actual zero, full vocal window, duplicate, gap, old PASS')
def authority():
    a=VoiceAuthority();e=np.ones((2,40,4));mix=np.full((2,40),.5);v=np.zeros(40,bool);v[:3]=True
    w=np.ones(40);assert a.prefix(0,w,True)==0
    a.observe(e,mix,v);assert a.prefix(0,w,True)==0
    a.observe(e,mix,v);assert a.prefix(0,w,True)==3
    assert a.prefix(0,w,False)==0 and a.prefix(4,w,True)==4
    q=w.copy();q[1]=0;assert a.prefix(0,q,True)==1
    before=a.a.copy();a.observe(e,mix,np.zeros(40,bool));np.testing.assert_array_equal(a.a,before)
    a.observe(e,np.full((2,40),np.nan),v);np.testing.assert_array_equal(a.a,before)
    state=a.state();aa=VoiceAuthority(state);np.testing.assert_array_equal(a.a,aa.a)
    vv=np.zeros(40,bool);vv[1]=True;a.observe(e,np.full((2,40),2.),vv);assert a.prefix(0,w,True)==1
    print('authority: cold, one, local, source unknown, evidence hole, negative, state PASS')
def verified():
    e=json.loads((ROOT/'CURRENT.json').read_text())['history'][0];g=ROOT/e['id'];raw=(g/'manifest.json').read_bytes()
    assert hashlib.sha256(raw).hexdigest()==e['manifest_sha']
    for k,v in json.loads(raw)['files'].items():
        with (g/k).open('rb') as f: assert hashlib.file_digest(f,'sha256').hexdigest()==v['sha256']
    return e['id'],json.loads((g/'runtime.json').read_bytes())['g94']
def instance():
    sys.path.extend([str(LIVE),str(LIVE/'g94')])
    spec=importlib.util.spec_from_file_location('test_joint',P/'candidate-joint.py');m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m)
    ident,s=verified()
    with tempfile.TemporaryDirectory() as td:
        j=m.Joint(td,Path(td)/'absent',state=s)
        np.testing.assert_array_equal(j.W,np.asarray(s['W'],np.float32))
        np.testing.assert_array_equal(j.C,np.asarray(s['C'],np.float32))
        assert j.influence.state()==s['local_influence']
        assert not j.voice_authority.support().any()
        # Same published old behavior when new source has no own evidence.
        H=np.full((40,9),.15);W=np.full((40,9),.3);J=np.full((40,18),.6)
        j.cached=(100,J);j.cached_known=True
        gH,gW,_,gw=j.publish_cached(100,H,W,2,0)
        eh,ew=j.influence.blend(H,W,J,2,0);np.testing.assert_array_equal(gH,eh);np.testing.assert_array_equal(gW,ew);assert gw==0
        # Actual subclass call observes only identified later voice, not missing samples.
        j.hub.frame=lambda t:(np.full(m.D-29,np.nan),np.zeros(m.D-29,bool),np.zeros(m.D-29))
        t=1000000000;DT=m.DT
        pp=np.full((4,40,18),.9);mp=np.full((40,18),.3)
        def q0(t):
            return dict(t=t,p=pp,e=np.full((2,40,4),np.nan),w_known=True,mix_p=mp,mix_e=np.full((2,40),np.nan),g106_vocal=np.zeros(40,bool))
        for k in range(2):
            j.pending.append(q0(t))
            for z in range(1,41):
                j.observe(t+z*DT,np.full(9,.3),np.full(9,.3),True,np.zeros(11),np.ones(11,bool),voice_verified=(z<=3))
            t+=40*DT
        assert j.voice_authority.prefix(0,np.ones(40),True)==3
        j.cached=(t,J);j.cached_known=True
        H2,W2,_,g=j.publish_cached(t,H,W,2,0)
        assert g==3 and np.any(W2[:3]!=W[:3]) and np.array_equal(W2[3:],W[3:])
        np.testing.assert_array_equal(H2,j.influence.blend(H,W,J,2,0)[0])
        assert m.Joint(td,Path(td)/'absent',state=j.state()).voice_authority.state()==j.voice_authority.state()
        print('verified real checkpoint',ident,': W/C/history preserved, isolated complete witness+publication+restore PASS')
if __name__=='__main__':ring();authority();instance()
