"""Physical prequential transfer test with actual saved source dispositions.
All receiver consequences from fresh contained Linux materials, not labels.
"""
import collections,copy,fcntl,importlib.util,json,math,os,random,sys,tempfile,time
from pathlib import Path
H=Path(__file__).parent;Q=Path(sys.argv[1]);sys.path.insert(0,str(Q/'src'))
from contact import Contact
from native_protocol import Native
sys.path.insert(0,str(H/'src'))
import native_worker as nw
from native_transfer import Transfer,components,loss
from greg_whole import Whole
from cell_inquiry import Cell
def q(p):return p[9]/(p[7]+p[9]) if p[7]+p[9] else .5
def br(p,y):return (q(p)-(y==1))**2
def setup(root,cap,n,present,fragment=False):
    c=Contact(root)
    actual=fcntl.fcntl(c.w,fcntl.F_SETPIPE_SZ,cap)
    assert actual==cap,(actual,cap)
    if present:assert c.operate('create')['accepted']
    if fragment:
        assert cap==8192 and n==4096
        assert os.write(c.w,b'x'*4097)==4097
        assert len(os.read(c.r,1))==1
    else:
        left=n
        while left:left-=os.write(c.w,b'x'*min(left,4096))
    return c
def measure(root,act,cap,n,pres,fragment=False):
    c=setup(root,cap,n,pres,fragment)
    try:
        N=Native(c,root/'pause')
        v=N.view({'worker':True})
        k=nw.geometry(v['before'],v['geometry'],act)
        r=N.act(act,{'worker':True},{m:v[m] for m in ('epoch','seq','before','geometry')})
        _,kk,legacy,y=nw.receipt(r)
        assert k==kk
        return k,legacy,y
    finally:
        c.close()
        # Only generated lab material.
        if (root/'material').exists():(root/'material').unlink()
        root.rmdir()
with tempfile.TemporaryDirectory(prefix='transfer-probe-') as td:
    root=Path(td);counter=0
    def get(act,cap,n,pres,fragment=False):
        global counter;counter+=1
        return measure(root/str(counter),act,cap,n,pres,fragment)
    raw=Path(sys.argv[2]).read_bytes();state=json.loads(raw)
    source=state['native_geometry'];source0=copy.deepcopy(source)
    assert len(source)==136
    parsed=[(k,*components(k)) for k in source]
    capset={x[2] for _,_,x in parsed};assert len(capset)==1
    cap=next(iter(capset))
    t=Transfer()
    # No recalled support is credited before real receiver comparisons.
    assert all(t.forecast(source,k)[3]==0 for k in source)
    for epoch in range(3):
        rr=parsed[:];random.Random(20261231+epoch).shuffle(rr)
        for k,act,x in rr:
            f=t.forecast(source,k)
            kk,_,y=get(act,x[2],x[1],x[0]);assert kk==k
            t.encounter(k,f,y)
    assert source==source0
    metrics=collections.defaultdict(lambda:[0,0.,0.,0.])
    hold=[]
    for n in sorted(set((1,2048,4097,12345,cap-4097,cap-1))):
        for pres in (0,1):
            for act in nw.ACTIONS:
                k,legacy,y=get(act,cap,n,pres);assert k not in source
                f=t.forecast(source,k);base,_,p,w,names=f
                hold.append((k,legacy,y,f,act,cap,n,pres))
                if p is not None:
                    z=metrics[act];z[0]+=1;z[1]+=br(p,y);z[2]+=br(base,y);z[3]+=br(nw.uniform(),y)
    summary={a:{'n':v[0],'borrow_brier':v[1]/v[0],'marginal_brier':v[2]/v[0],'blank_brier':v[3]/v[0]} for a,v in metrics.items()}
    assert sum(v[0] for v in metrics.values())>=20,summary
    assert sum(v[1] for v in metrics.values())<sum(v[2] for v in metrics.values()),summary
    # Actual first receiving contact can change the initial new row, while
    # exact older responses are untouched. Compare the next independent contact.
    cell=Cell(709);b=nw.Bridge(Whole(709,root=None),cell,state['native_meta'],geo=source,transfer=t.dump())
    control=nw.Bridge(Whole(709,root=None),Cell(709),state['native_meta'],geo=source)
    errs=collections.Counter();used=0
    for k,legacy,y,f,act,c,n,pres in hold:
        # Freeze same pre-outcome field/transfer from the physical test preparation.
        # Control is a separate actual prior/candidate; no fabricated outcomes.
        if f[2] is None:continue
        kk,ll,yy=get(act,c,n,pres);assert (k,y)==(kk,yy)
        b.learn(k,legacy,y,f)
        control.learn(k,ll,yy,(f[0],{},None,0.,()))
        kk,ll,truth=get(act,c,n,pres);assert kk==k
        errs['candidate']+=br(b.geometry.read(k,nw.uniform()),truth)
        errs['control']+=br(control.geometry.read(k,nw.uniform()),truth)
        used+=1
    assert all(b.geometry.rows[k]==v for k,v in source0.items())
    assert all(control.geometry.rows[k]==v for k,v in source0.items())
    assert errs['candidate']<=errs['control']+1e-8,(dict(errs),b.count)
    # Exact observable equality is insufficient for physical equivalence.
    k1,_,y1=get('write',8192,4096,0)
    k2,_,y2=get('write',8192,4096,0,True)
    assert k1==k2 and (y1,y2)==(1,-1),(k1,k2,y1,y2)
    # No qualified authority for novel capacity absent actual support.
    assert not t.forecast(source,k1)[3]
    restored=Transfer(json.loads(json.dumps(t.dump())))
    assert restored.dump()==t.dump() and restored.forecast(source,hold[0][0])==t.forecast(source,hold[0][0])
    before=copy.deepcopy(t.dump());assert not t.encounter(hold[0][0],hold[0][3],None) and t.dump()==before
    try:Transfer({'create:0':[1000,1,'0'*16,True]})
    except ValueError:pass
    else:raise AssertionError('corrupt representation accepted')
    # Actual existing state migrates without altering legacy or exact fields.
    a=root/'orig.json';a.write_bytes(raw);dest=root/'next.json'
    z=nw.restore(Whole(709,root=None),Cell(709),a);nw.save(z,dest)
    new=json.loads(dest.read_bytes())
    assert all(state[k]==new[k] for k in ('rask','meta','native_meta','native_geometry','native_cursor','native_order','seq'))
    t0=time.process_time()
    for k in list(source)*10:t.forecast(source,k)
    cpu_us=(time.process_time()-t0)*1e6/(len(source)*10)
    print(json.dumps({'physical_contacts':counter,'actual_source_rows':len(source),'support':{k:[round(v[0],4),round(v[1],4),v[3]] for k,v in t.st.items()},'heldout':summary,'independent_second_contact':{k:v/used for k,v in errs.items()},'new_prior_used':b.count.get('transfer_first_used',0),'new_prior_offered':b.count.get('transfer_first_offered',0),'matched_geometry_opposite_results':[y1,y2],'old_exact':True,'unknown_unchanged':True,'roundtrip':True,'mean_cpu_us':cpu_us},sort_keys=True),flush=True)
