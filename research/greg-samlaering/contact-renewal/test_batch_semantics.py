"""Two simultaneously accessible physical pipe constraints; mixed qualified ecology.
Run in separate processes for control and candidate. No live Greg inputs."""
import os,sys,fcntl,random,json,collections,hashlib
from pathlib import Path
LAB=Path(__file__).parent;G=Path.home()/'.local/share/greg-omen/2026-12-10-live/group-monsterbro'
mode=sys.argv[1];scenario=sys.argv[2]
sys.path[:0]=[str(LAB/('control' if mode=='control' else 'rotation_only' if mode=='rotation' else 'src')),str(G),str(G.parent/'spread')]
from greg_contact_device import Device,EVENT
P,Q,D=14,28,10
d=Device(Q,(P,Q))
rng=random.Random(20261231)
def pipe(bit):
    r,w=os.pipe2(os.O_NONBLOCK)
    cap=fcntl.fcntl(w,fcntl.F_SETPIPE_SZ,65536 if bit else 4096)
    os.write(w,b'\0'*(cap//2))
    return (r,w,cap)
def packet(worker,seq,aa,bb,target,admitted=True):
    a,b=pipe(aa),pipe(bb)
    try:
        x=[0.]*48;x[0]=2*a[2]/65536-1;x[1]=2*b[2]/65536-1
        t=(a,b)[target]
        try:y=int(os.write(t[1],b'x'*4096)==4096)
        except BlockingIOError:y=0
        assert y==(aa,bb)[target]
        return EVENT.pack(worker,seq,*([0.]*48),*x,*x,*([-1.]*9+[float(y) if admitted else -1.]))
    finally:
        for r,w,_ in (a,b):os.close(r);os.close(w)
def pattern():
    return rng.randrange(2),rng.randrange(2)
# Train all other old workers and all new workers from their own independent
# operations. Old workers learn B; new workers learn A or B as a negative control.
qualified=[]
for seq in range(1,257):
    batch=[]
    for w in range(1,Q):
        a,b=pattern();target=1 if w<P or scenario=='unhelpful-new' else 0
        if scenario=='blank' and w>=P:continue
        batch.append(packet(w,seq,a,b,target))
    result=d.step(batch)
    if seq==256:qualified=[(r[0],r[21],r[41]) for r in result]
assert all(max(x,y)>0.2 for _,x,y in qualified),qualified
# Receiver first encounters A: B-qualified old peers are expected to prove
# inadequate despite independent qualification. Actual outcome controls retirement.
last=None;changes=[];first_new=None;retired=[];authority=[];outputs=[]
width=int(sys.argv[3])
packets=[packet(0,seq,*pattern(),0) for seq in range(1,641)]
for i in range(0,len(packets),width):
    for r in d.step(packets[i:i+width]):
        seq=r[1];src=tuple(r[91:93])
        if r[102]:retired.append((seq,r[102]))
        if src!=last:changes.append((seq,src));last=src
        if any(w>=P for w in src):
            if first_new is None:first_new=seq
            authority.append(r[52])
        outputs.append((r[0],r[1],r[11],r[21],r[52],src,r[102]))
        if seq==1:assert all(0<w<P for w in src),src
# A read without an admitted outcome never binds a new relation.
a,b=pattern();q=d.step([packet(0,641,a,b,0,False)])[0]
assert tuple(q[91:93])==last
if scenario=='blank':assert first_new is None
if scenario=='mixed' and mode=='candidate':
    assert first_new is not None and retired and first_new>retired[0][0],(first_new,retired)
if scenario=='unhelpful-new' and mode=='candidate':
    assert first_new is not None
    assert any(seq>first_new and all(w<P for w in s) and any(w>=0 for w in s) for seq,s in changes),changes
print(json.dumps(dict(mode=mode,scenario=scenario,batch_width=width,old_qualified=sum(w<P for w,_,_ in qualified),new_qualified=sum(w>=P for w,_,_ in qualified),first_new=first_new,retirements=retired,changes=changes,peak_authority_with_new=max(authority) if authority else 0.,state_sha256=hashlib.sha256(d.handoff().raw).hexdigest(),output_sha256=hashlib.sha256(repr(outputs).encode()).hexdigest()),sort_keys=True))

