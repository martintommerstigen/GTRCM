"""Two simultaneously accessible physical pipe constraints; mixed qualified ecology.
Run in separate processes for control and candidate. No live Greg inputs."""
import os,sys,fcntl,random,json,collections,hashlib,struct
from pathlib import Path
LAB=Path(__file__).parent;G=Path.home()/'.local/share/greg-omen/2026-12-10-live/group-monsterbro'
mode=sys.argv[1];scenario=sys.argv[2]
sys.path[:0]=[str(LAB/('control' if mode=='control' else 'src')),str(G),str(G.parent/'spread')]
from greg_contact_device import Device,EVENT
P=int(sys.argv[4]) if len(sys.argv)>4 else 14;Q=2*P;D=10
seed=int(sys.argv[3]) if len(sys.argv)>3 else 20261231
shift=(P+6)//7
workers=sorted(set(range(1,min(P,66)))|set(range(shift,min(P,shift+65)))|set(range(P,min(Q,P+66)))|set(range(P+shift,min(Q,P+shift+65))))
d=Device(Q,(P,Q))
rng=random.Random(seed)
def pipe(bit):
    r,w=os.pipe2(os.O_NONBLOCK)
    cap=fcntl.fcntl(w,fcntl.F_SETPIPE_SZ,65536 if bit else 4096)
    os.write(w,b'\0'*(cap//2))
    return (r,w,cap)
def packet(worker,seq,aa,bb,target,admitted=True,cc=None):
    a,b=pipe(aa),pipe(bb);c=pipe(cc) if cc is not None else None
    try:
        x=[0.]*48;x[0]=2*a[2]/65536-1;x[1]=2*b[2]/65536-1
        t=(a,b,c)[target]
        try:y=int(os.write(t[1],b'x'*4096)==4096)
        except BlockingIOError:y=0
        assert y==(aa,bb,cc)[target]
        return EVENT.pack(worker,seq,*([0.]*48),*x,*x,*([-1.]*9+[float(y) if admitted else -1.]))
    finally:
        for r,w,_ in ((a,b,c) if c is not None else (a,b)):os.close(r);os.close(w)
def pattern():
    return rng.randrange(2),rng.randrange(2)
# Train all other old workers and all new workers from their own independent
# operations. Old workers learn B; new workers learn A or B as a negative control.
qualified=[]
for seq in range(1,257):
    batch=[]
    for w in workers:
        a,b=pattern();target=1 if w<P or scenario=='unhelpful-new' else 0
        if scenario=='blank' and w>=P:continue
        batch.append(packet(w,seq,a,b,target))
    result=d.step(batch)
    if seq==256:qualified=[(r[0],r[21],r[41]) for r in result]
assert all(max(x,y)>0.2 for _,x,y in qualified),qualified
# Receiver first encounters A: B-qualified old peers are expected to prove
# inadequate despite independent qualification. Actual outcome controls retirement.
last=None;changes=[];first_new=None;retired=[];authority=[];outputs=[];loss=[]
for seq in range(1,641):
    a,b=pattern()
    # In this counterfactual the accessible pre-features A/B initially cannot
    # distinguish C, a third physical condition. After actual observed failure,
    # the test protocol exposes A as the receiver task. No target sign enters routing.
    if seq<=96:
        r=d.step([packet(0,seq*2,a,b,2,cc=rng.randrange(2))])[0]
    else:
        actual=packet(0,seq*2,a,b,0)
        # Evaluate BEFORE the actual receipt is admitted. This is a diagnostic
        # of how the bounded attention offset tracks the binary outcome, not
        # a claim that Greg uses this proxy as its own objective or probability.
        if seq<=160:
            raw=d.handoff().raw;stride=struct.unpack_from('<QIIII',raw)[3]
            base=struct.unpack_from('<f',raw,24+9*stride)[0]
            read=bytearray(actual);struct.pack_into('<i',read,4,seq*2-1);struct.pack_into('<f',read,EVENT.size-4,-1.)
            probe=d.step([bytes(read)])[0]
            outcome=struct.unpack_from('<f',actual,EVENT.size-4)[0]
            pred=lambda delta:max(0.,min(1.,base+delta/.45))
            loss.append(((pred(probe[72])-outcome)**2,(pred(probe[11])-outcome)**2))
        r=d.step([actual])[0]
    src=tuple(r[91:93])
    if r[102]:retired.append((seq,r[102]))
    if src!=last:changes.append((seq,src));last=src
    if any(w>=P for w in src):
        if first_new is None:first_new=seq
        authority.append(r[52])
    outputs.append((r[0],r[1],r[11],r[21],r[52],src,r[102]))
    if seq==1:assert all(0<w<P for w in src),src
# A read without an admitted outcome never binds a new relation.
a,b=pattern();q=d.step([packet(0,1281,a,b,0,False)])[0]
assert tuple(q[91:93])==last
if scenario=='blank':assert first_new is None
if scenario=='mixed' and mode=='candidate':
    assert first_new is not None and retired and first_new>retired[0][0],(first_new,retired)
    # Counterexamples are valid results; record authority even if zero.
if scenario=='unhelpful-new' and mode=='candidate':
    assert first_new is not None
    assert any(seq>first_new and all(w<P for w in s) and any(w>=0 for w in s) for seq,s in changes),changes
print(json.dumps(dict(mode=mode,scenario=scenario,population=Q,seed=seed,old_qualified=sum(w<P for w,_,_ in qualified),new_qualified=sum(w>=P for w,_,_ in qualified),first_new=first_new,retirements=retired,changes=changes,peak_authority_with_new=max(authority) if authority else 0.,pre_outcome_probe_n=len(loss),local_proxy_brier=sum(a for a,b in loss)/len(loss),full_proxy_brier=sum(b for a,b in loss)/len(loss),output_sha256=hashlib.sha256(repr(outputs).encode()).hexdigest()),sort_keys=True))

