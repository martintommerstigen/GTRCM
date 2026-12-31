"""Physical tie-saturation counterexample and actual local field read-only roundtrip."""
import collections, importlib.util, json, sys, tempfile
from pathlib import Path
Q=Path(sys.argv[1]);H=Path(__file__).parent
sys.path.insert(0,str(Q/'src'))
from contact import Contact
from native_protocol import Native
def load(name,path):
    s=importlib.util.spec_from_file_location(name,path)
    m=importlib.util.module_from_spec(s);s.loader.exec_module(m);return m
old=load('original',H/'native/native_worker.original.py')
new=load('candidate',H/'native/native_worker.py')
from greg_whole import Whole
from cell_inquiry import Cell
def physical_test(module,root):
    c=Contact(root/'material-root');n=Native(c,root/'pause')
    assert c.operate('create')['accepted']
    cell=Cell(709);b=module.Bridge(Whole(709,root=None),cell)
    # Saturate each trace by observing eight actual operations at precisely
    # the same resource geometry. Reset physical state between training
    # encounters, by actual inverse operation, not a fabricated label.
    for a in module.ACTIONS:
        for _ in range(8):
            v=n.view({'worker':True})
            assert v['before']=={'file_present':1.,'pipe_fill':0.}
            r=n.act(a,{'worker':True},{k:v[k] for k in ('epoch','seq','before','geometry')})
            _,k,legacy,y=module.receipt(r)
            cell.trace.setdefault(k,[]).append(y);b.learn(k,legacy,y)
            if y==1:
                assert c.operate({'remove':'create','write':'drain'}[a])['accepted']
    cell.open.clear();b.seen=module.cursor(n.view({'worker':True}))
    actions=[];effects=[]
    def req(m):
        if m['op']=='native_view':return n.view({'worker':True})
        r=n.act(m['action'],{'worker':True},m['expected'])
        actions.append(r['action']);effects.append(r['effect']['accepted']);return r
    try:
        for _ in range(96):assert b.once(req)
        order=getattr(b,'order',None)
        result={'actions':dict(collections.Counter(actions)),'actual_changes':sum(effects),'first_8':actions[:8],'order':order}
        return result
    finally:c.close()
with tempfile.TemporaryDirectory() as tmp:
    root=Path(tmp)
    (root/'old').mkdir();(root/'new').mkdir()
    a=physical_test(old,root/'old');b=physical_test(new,root/'new')
    assert a['actions']=={'create':96} and a['actual_changes']==0,a
    assert len(b['actions'])==4 and b['actual_changes']>0,b
    # Do not advance accessibility after unknown transport result.
    z=new.Bridge(Whole(709,root=None),Cell(709))
    c=Contact(root/'unknown');n=Native(c,root/'pause-unknown')
    def unavailable(m):
        if m['op']=='native_view':return n.view({'worker':True})
        raise new.Unavailable('deliberately absent return')
    before=z.order[:];assert not z.once(unavailable) and z.order==before
    c.close()
    # Existing live checkpoint is read once; no live write, replay or sensor capture.
    live=Path(sys.argv[2]);raw=live.read_bytes();src=root/'live-copy.json';src.write_bytes(raw)
    dest=root/'next.json';w=Whole(709,root=None);cell=Cell(709)
    br=new.restore(w,cell,src);new.save(br,dest)
    v,j=json.loads(raw),json.loads(dest.read_bytes())
    assert all(v[k]==j[k] for k in ('rask','meta','native_meta','native_geometry','native_cursor','seq'))
    re=new.restore(Whole(709,root=None),Cell(709),dest);assert re.order==br.order and re.cell.seq==br.cell.seq
    print(json.dumps({'control':a,'candidate':b,'unknown_did_not_rotate':True,'actual_existing_field_exact':True,'legacy_rows':len(j['meta']),'geometry_rows':len(j['native_geometry'])}),flush=True)
