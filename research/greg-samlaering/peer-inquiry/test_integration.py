"""Exercise the actual candidate Bridge with a copied live 709 field and real kernel materials."""
import sys,os,copy,json,tempfile,fcntl,importlib.util
from pathlib import Path
H=Path(__file__).parent;O=Path.home()/'claude/hel-greg/omen-os-v0/src'
sys.path.insert(0,str(O))
from contact import Contact
from native_protocol import Native
spec=importlib.util.spec_from_file_location('paircandidate',H/'native_worker.py')
n=importlib.util.module_from_spec(spec);spec.loader.exec_module(n)
from greg_whole import Whole
from cell_inquiry import Cell
from native_transfer import components
def snapshot(b):
    return json.dumps(b.geometry.dump(),sort_keys=True)
with tempfile.TemporaryDirectory(prefix='peer-integration-') as td:
    root=Path(td);f=root/'709.json';p=root/'710.json'
    # Only read live 709; any paths written below are newly created in the lab.
    raw=n.FIELD.read_bytes();f.write_bytes(raw);v=json.loads(raw)
    b=n.restore(Whole(709,root=None),Cell(709),f)
    c=n.peer_restore(b,Whole(710,root=None),Cell(710),p)
    assert len(c.geometry.rows)==0 and not c.peer_relation.state
    assert len(b.geometry.rows)==len(v['native_geometry']) and b.cell.seq==v['seq']
    mat=Contact(root/'body')
    cap=next(iter({components(k)[1][2] for k in b.geometry.rows}))
    assert fcntl.fcntl(mat.w,fcntl.F_SETPIPE_SZ,cap)==cap
    s=Native(mat,root/'paused')
    def req(m):
        if m['op']=='native_view':return s.view({'worker':True})
        return s.act(m['action'],{'worker':True},m['expected'])
    try:
        view=req({'op':'native_view'});b.observe(view);c.observe(view)
        n.save(b,f);n.peer_save(b,p)
        assert all(json.loads(f.read_text())[k]==v[k] for k in ('meta','rask','native_meta','native_geometry','native_order','native_transfer','seq'))
        assert json.loads(p.read_text())['native_geometry']=={}
        for i in range(500):
            x,other=(b,c) if i%2==0 else (c,b)
            before=snapshot(other);relation=copy.deepcopy(other.peer_relation.dump())
            assert x.once(req)
            assert snapshot(other)==before and other.peer_relation.dump()==relation
        assert b.count['own_contact']==c.count['own_contact']==250
        assert c.count['peer_compared']>0 and c.peer_relation.state
        assert b.count['peer_compared']>0
        counted=b.count['peer_inquiry_changed']+c.count['peer_inquiry_changed']
        # Paused route and other-local receipt never grant peer authority.
        s.toggle(True)
        state=copy.deepcopy(c.peer_relation.dump());before=s.seq
        assert not c.once(req) and s.seq==before and c.peer_relation.dump()==state
        s.toggle(False)
        s.act('create',{'worker':False})
        b.observe(req({'op':'native_view'}));c.observe(req({'op':'native_view'}))
        assert c.peer_relation.dump()==state and b.count['other_local_witness']>=1 and c.count['other_local_witness']>=1
        n.save(b,f);n.peer_save(b,p)
        a=n.restore(Whole(709,root=None),Cell(709),f)
        d=n.peer_restore(a,Whole(710,root=None),Cell(710),p)
        assert a.geometry.dump()==b.geometry.dump() and d.geometry.dump()==c.geometry.dump()
        assert a.peer_relation.dump()==b.peer_relation.dump() and d.peer_relation.dump()==c.peer_relation.dump()
        assert a.cell.seq==b.cell.seq and d.cell.seq==c.cell.seq and d.seen==c.seen
        # Deactivation with the exact old native worker never touches separate peer checkpoint.
        oldhash=p.read_bytes()
        spec2=importlib.util.spec_from_file_location('pairrollback',H/'native_worker.original.py')
        old=importlib.util.module_from_spec(spec2);spec2.loader.exec_module(old)
        z=old.restore(Whole(709,root=None),Cell(709),f);old.save(z,f)
        assert p.read_bytes()==oldhash and z.geometry.dump()==b.geometry.dump()
        print(json.dumps({'physical_worker_contacts':500,'geometry_capacity':cap,'peer_inquiry_changes':counted,'worker709':dict(b.count),'worker710':dict(c.count),'peer_summary':n.peer_summary(b),'no_cross_write':True,'pause_verified':True,'other_local_not_peer_support':True,'exact_restore':True,'rollback_keeps_peer':True},sort_keys=True),flush=True)
    finally:mat.close()
