"""Independent physical counterexample: identical advertised pipe geometry,
opposite actual effect, and receiver authority withdraws even with frozen source."""
import copy,fcntl,json,os,random,sys,tempfile
from pathlib import Path
Q=Path(sys.argv[1]);H=Path(__file__).parent
sys.path.insert(0,str(Q/'src'))
from contact import Contact
from native_protocol import Native
sys.path.insert(0,str(H/'src'))
from native_transfer import Transfer,components
from native_worker import geometry,receipt
source=json.loads(Path(sys.argv[2]).read_text())['native_geometry']
source0=copy.deepcopy(source)
t=Transfer()
with tempfile.TemporaryDirectory() as td:
    path=Path(td);i=0
    def visit(action,cap,n,present,fragment=False):
        global i;i+=1
        p=path/str(i);c=Contact(p)
        try:
            fcntl.fcntl(c.w,fcntl.F_SETPIPE_SZ,cap)
            if present:c.operate('create')
            if fragment:
                assert n==cap-4096
                assert os.write(c.w,b'x'*(n+1))==n+1
                assert len(os.read(c.r,1))==1
            else:
                left=n
                while left:left-=os.write(c.w,b'x'*min(left,4096))
            m=Native(c,p/'paused');v=m.view({'worker':True})
            k=geometry(v['before'],v['geometry'],action)
            f=t.forecast(source,k)
            r=m.act(action,{'worker':True},{a:v[a] for a in ('epoch','seq','before','geometry')})
            _,k2,_,y=receipt(r);assert k2==k
            t.encounter(k,f,y)
            return k,y,f
        finally:
            c.close()
            if (p/'material').exists():(p/'material').unlink()
            p.rmdir()
    rows=[(action,x) for k in source for action,x in [components(k)] if action=='write']
    cap=rows[0][1][2]
    for repeat in range(5):
        r=rows[:];random.Random(123+repeat).shuffle(r)
        for action,x in r:visit(action,x[2],x[1],x[0])
    key,y,f=visit('write',cap,cap-4096,0);assert y==1 and f[3]>0
    initial=t.st['write:0'][0];first=f[3]
    observations=[]
    for _ in range(96):
        k,y,f=visit('write',cap,cap-4096,0,True)
        assert k==key and y==-1
        observations.append((f[3],t.st['write:0'][0]))
    assert observations[-1][0]==0 and t.st['write:0'][0]<0
    refused=t.st['write:0'][0]
    # Gain is not a permanent ban. Same receiver discovers that access reopens.
    recovered=[]
    for _ in range(192):
        # Include physically distinct write contexts, not only repeated same key.
        for n,pres in [(cap-4096,0),(cap,1)]:
            _,y,f=visit('write',cap,n,pres)
            recovered.append(f[3])
        if t.st['write:0'][0]>0 and max(recovered)>0:break
    assert t.st['write:0'][0]>0 and max(recovered)>0 and t.forecast(source,key)[3]>0
    assert source==source0
    print(json.dumps({'actual_contacts':i,'starting_gain':initial,'starting_authority':first,'after_96_refusals_gain':refused,'after_96_refusals_authority':observations[-1][0],'restored_gain':t.st['write:0'][0],'restored_authority':t.forecast(source,key)[3],'exact_old_source_unchanged':True,'same_geometry_opposite_actual_outcome':True}),flush=True)
