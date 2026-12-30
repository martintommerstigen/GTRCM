import sys,os,json,hashlib,tempfile,time,copy
from pathlib import Path
H=Path.home();base=H/'claude/hel-greg'; O=base/'ytre/oeyeblikk'
sys.path[:0]=[str(Path(__file__).resolve().parent),str(O),str(O/'g94'),str(base/'omen-os-v0/src')]
import g95_organ as g
from contact import Contact
from native_protocol import Native
import native_worker as w
import numpy as np
def digest(p):
    with p.open('rb') as f:return hashlib.file_digest(f,'sha256').hexdigest()
def run():
    root=H/'Dokumenter/rustworld-grunn-2026-12-03/evidence/attention-continuity-20261205/state/greg-felt-v1/g89-generations'
    ptr=json.loads((root/'CURRENT.json').read_text())['history'][0]
    basep=root/ptr['id'];mp=basep/'manifest.json'
    assert digest(mp)==ptr['manifest_sha']
    m=json.loads(mp.read_text())
    raw=(basep/'runtime.json').read_bytes()
    assert hashlib.sha256(raw).hexdigest()==m['files']['runtime.json']['sha256']
    state=json.loads(raw)['g94'];assert state['schema']==7
    old=np.array(state['W'],np.float32);d=old.shape[0];assert d==447 and g.D==458
    with tempfile.TemporaryDirectory() as td:
        p=Path(td);(p/'greg-visual').mkdir()
        j=g.Joint(p,p/'no-arm',state=state)
        assert np.array_equal(old[:,0],j.W[:d,0])
        for i in range(3):
            assert np.array_equal(old[:,1+i*d:1+(i+1)*d],j.W[:d,1+i*g.D:1+i*g.D+d])
            assert not j.W[:d,1+i*g.D+d:1+(i+1)*g.D].any()
        assert not j.W[d:].any() and np.array_equal(j.C,np.array(state['C'],np.float32))
        assert j.state()['schema']==8
        rr=g.Joint(p,p/'no-arm',state=j.state())
        assert np.array_equal(j.W,rr.W)
        # No live field or motor: one copy of actual mature worker and independent pipe/file.
        cp=p/'worker.json';cp.write_bytes(w.FIELD.read_bytes())
        prior=json.loads(cp.read_text())
        whole=w.Whole(709,root=None);cell=w.inquiry.Cell(709);whole.restore_cell(cell)
        b=w.restore(whole,cell,cp)
        c=Contact(p/'contact');n=Native(c,p/'pause');human={'worker':False};motor={'worker':True}
        records=[]
        b.witness=lambda r:records.append({'v':1,'at_ns':time.time_ns(),'receipt':copy.deepcopy(r)})
        def req(m):
            if m['op']=='native_view':return n.view(motor)
            return n.act(m['action'],motor,m['expected'])
        try:
            b.observe(n.view(motor));n.act('create',human)
            assert b.once(req,own=False)==False and len(records)==1
            assert g.native_body_features(records[0])[2][0]==0.
            b.once(req,own=False);assert len(records)==1
            for _ in range(12):b.once(req)
            assert len(records)==13 and all(g.native_body_features(r)[2][0]==1. for r in records[1:])
            assert any(g.native_body_features(r)[2][-2]==0. for r in records)
            assert j.hub.last.get('_native_body_cursor') is None
            out=p/'greg-visual/native-body.json';out.write_text(json.dumps(records[0]))
            j.hub.poll()
            assert j.hub.count['native_body_received']==1
            j.hub.poll();assert j.hub.count['native_body_received']==1
            bad=copy.deepcopy(records[-1]);bad['receipt']['effect']['accepted']='yes'
            assert g.native_body_features(bad)==(None,None,None)
            out.write_text(json.dumps(bad));j.hub.poll();assert j.hub.count['native_body_received']==1
            # A skipped return is not fabricated; newest actual received one.
            out.write_text(json.dumps(records[-1]));j.hub.poll()
            assert j.hub.count['native_body_received']==2 and j.hub.count['native_body_unseen_gap']==11
            # Same current cursor with a changed timestamp is still not a new contact.
            fresh=copy.deepcopy(records[-1]);fresh['at_ns']=time.time_ns()
            out.write_text(json.dumps(fresh));j.hub.poll();assert j.hub.count['native_body_received']==2
            # Exercise actual joint update with known physical targets, never use live weights.
            # Frame 1 is an observed situation; frame 2 has only one fresh real receipt.
            j.hub.pending['native_body'].clear();j.hub.held.clear()
            start=time.time_ns()+50_000_000
            _,_,vals0=g.native_body_features(records[0]);_,_,vals1=g.native_body_features(records[1])
            j.hub.put('native_body',start,vals0,start);j.observe(start,np.zeros(9),np.zeros(9),False,np.zeros(11),np.zeros(11,bool))
            j.hub.put('native_body',start+g.DT,vals1,start+g.DT);j.observe(start+g.DT,np.zeros(9),np.zeros(9),False,np.zeros(11),np.zeros(11,bool))
            assert j.count['native_body_trained_targets']>=11 and j.W[d:].any()
            w.save(b,cp);a=json.loads(cp.read_text());assert prior['meta']==a['meta'] and prior['rask']==a['rask']
            print(json.dumps({'generation':ptr['id'],'schema':8,'dim_before':d,'dim_after':g.D,'weights_exact':True,'old_core_C_exact':True,'own_witnesses':12,'other_witnesses':1,'dedup':True,'invalid_unknown':True,'unseen_gap':11,'native_targets':j.count['native_body_trained_targets'],'native_rows_changed':int(np.any(j.W[d:]!=0,axis=1).sum()),'old_worker_field_preserved':True},sort_keys=True))
        finally:c.close()
if __name__=='__main__':run()
