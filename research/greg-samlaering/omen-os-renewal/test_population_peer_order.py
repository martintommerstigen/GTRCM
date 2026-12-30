"""Detached expansion audit using real Greg checkpoints and actual CUDA libraries.
No write to production, no attach to a running GPU process. The layout is a
candidate, NOT a supported live partition schema. Physical tests are mapped
to one isolated test domain in NEW workers only."""
import ctypes as C,hashlib,json,os,struct,sys,tempfile,fcntl,termios
from pathlib import Path
from collections import Counter
H=Path.home()
G=H/'.local/share/greg-omen/2026-12-10-live/group-monsterbro'
NATIVE=H/'claude/hel-greg/omen-os-v0/src'
sys.path.insert(0,str(NATIVE))
from contact import Contact
sys.path[:0]=[str(G),str(G.parent/"spread")]
from greg_population import partition,bounds
from greg_contact_device import Device,EVENT
from greg_relation_checkpoint import Bank,Order,read as read_relation,STRIDE
HEADER=struct.Struct('<QIIII')
P=2500;Q=5000;GROUPS=7;D=10;STATE=2944
def sha(data):return hashlib.sha256(data).hexdigest()
def layout(n0,n):
    # The current group is a retained shared condition, not an arbitrary label.
    # Add another disjoint range to each group; no old ID migration.
    return [tuple((a,b) for a,b in (bounds(n0,g),(n0+g*(n-n0)//GROUPS,n0+(g+1)*(n-n0)//GROUPS)) if a<b) for g in range(GROUPS)]
def membership(ranges,n):
    w=[-1]*n
    for g,spans in enumerate(ranges):
        for a,b in spans:
            for x in range(a,b):
                assert w[x]==-1
                w[x]=g
    assert min(w)>=0
    return w
def physically(root,cap):
    c=Contact(root)
    try:
        c.capacity=fcntl.fcntl(c.w,fcntl.F_SETPIPE_SZ,cap)
        used=c.capacity//2
        rem=used
        while rem:rem-=os.write(c.w,b'\0'*min(4096,rem))
        r=c.measure()
        assert r['pipe_fill']==.5
        out=c.operate('write')
        return c.capacity,used,int(out['accepted']),c.measure()['pipe_fill']
    finally:c.close()
def event(w,turn,sample,admitted=True):
    cap,used,y,after=sample
    # Hypothetical probe encoding for detached new rows, not Greg's live domain.
    # Difference is measured before the action, not the result.
    x=[0.]*24;t=[0.]*24;r=[0.]*48;n=[0.]*48
    r[0]=2*cap/65536-1;r[1]=used/cap
    n[0]=r[0];n[1]=after
    ys=[-1.]*D;ys[9]=float(y) if admitted else -1.
    return EVENT.pack(w,turn,*x,*t,*r,*n,*ys)
def run():
    a=Path('/proc/3714073/cmdline').read_bytes().decode().split('\0')
    assert int(a[a.index('--initial')+1])==P
    root=Path(a[a.index('--learn-state')+1])
    pieces=[partition(root/f'group-{g}.json',bounds(P,g)) for g in range(GROUPS)]
    old={int(w):v for x in pieces for w,v in x['workers'].items()}
    assert set(old)==set(range(P))
    before=membership([(bounds(P,g),) for g in range(GROUPS)],P)
    naive=membership([(bounds(Q,g),) for g in range(GROUPS)],Q)
    new=membership(layout(P,Q),Q)
    relocated=sum(before[w]!=naive[w] for w in range(P))
    assert new[:P]==before
    # Identity and group-local retained organization are both unchanged.
    parts=[{w:v for w,v in old.items() if new[w]==g} for g in range(GROUPS)]
    assert all({str(w):v for w,v in parts[g].items()}==pieces[g]['workers'] for g in range(GROUPS))
    with (root/'contact-gpu-field-v2.bin').open('rb') as f:
        digest=f.read(32);payload=f.read()
    assert hashlib.sha256(payload).digest()==digest
    magic,ver,p,sz,res=HEADER.unpack_from(payload)
    assert (ver,p,sz,res)==(2,P,STATE,0) and len(payload)==HEADER.size+P*D*sz
    oldraw=payload[HEADER.size:]
    grow=HEADER.pack(magic,ver,Q,sz,0)+oldraw+bytes((Q-P)*D*sz)
    d=Device(Q);d.receive_handoff(C.create_string_buffer(grow,len(grow)))
    assert d.handoff().raw==grow
    # independently verify the actual relation-bank device and retained local sequence.
    rel,order,pn,pg=read_relation(root/'relation-gpu-bank-v1.bin',P)
    expanded_rel=rel+bytes((Q-P)*STRIDE)
    expanded_order=Order(Q,order.last+[0]*(Q-P))
    bank=Bank(Q);bank.restore(expanded_rel)
    assert bank.capture()==expanded_rel and expanded_order.last[:P]==order.last
    assert not any(expanded_order.last[P:])
    own=Counter();sources=Counter();turn=Counter()
    with tempfile.TemporaryDirectory() as td:
        base=Path(td);i=0
        def sample(cap):
            nonlocal i
            i+=1
            return physically(base/str(i),cap)
        # One independent physical contact for EACH of the 2500 new logical rows.
        # No duplicated real receipt across multiple workers. Batch only transport.
        for start in range(P,Q,128):
            batch=[]
            for w in range(start,min(Q,start+128)):
                turn[w]+=1;batch.append(event(w,turn[w],sample((65536,4096)[w%2])))
            for r in d.step(batch):
                assert P<=r[0]<Q and r[22]==1
                own[r[0]]+=1
        assert len(own)==Q-P
        # Restore the *detached* starting copy. Give the physically learned
        # source an actual opportunity BEFORE its neighbour's first encounter.
        d.receive_handoff(C.create_string_buffer(grow,len(grow)))
        turn.clear()
        bound=Counter();max_peer={}
        # Adjacent independent workers have repeated actual encounters. Qualified
        # local source can be evaluated by its neighbour; not same-batch labels.
        for w in (3002,3001,3000):
            for j in range(128):
                turn[w]+=1
                r=d.step([event(w,turn[w],sample((65536,4096)[j%2]))])[0]
                k=(w,r[73+2*9],r[73+2*9+1])
                if any(v>=0 for v in k[1:]):bound[k]+=1
                max_peer[w]=max(max_peer.get(w,0.),r[43+9])
                if r[43+9]>0:sources[k]+=1
            own[w]+=128
        # A pure read after an actual probe must not be credited as a measured outcome.
        turn[3000]+=1;r=d.step([event(3000,turn[3000],sample(65536),False)])[0]
        assert r[22]==0
        result=d.handoff().raw
        assert result[HEADER.size:HEADER.size+len(oldraw)]==oldraw
        assert result[HEADER.size+len(oldraw):]!=grow[HEADER.size+len(oldraw):]
        # Exact old relation bank preserved; new contact trials use other device.
        assert bank.capture()==expanded_rel
        print(json.dumps({'old_population':P,'candidate_population':Q,'old_relocated_by_naive_balance':relocated,
         'old_relocated_by_append':0,'candidate_group_sizes':dict(Counter(new)),'group_states_exact':len(old),
         'source_contact_sha256':sha(payload),'source_relation_sha256':sha(rel),'contact_state_before_bytes':len(payload),
         'contact_state_after_bytes':len(grow),'relation_bank_after_bytes':len(expanded_rel),
         'gpu_roundtrip_exact':True,'gpu_old_unchanged_after_new_contacts':True,'new_workers_real_contact':len(own),
         'physical_encounters':i,'trained_contacts':sum(own.values()),'new_peer_authority_examples':[{'worker':k[0],'sources':list(k[1:]),'n':v} for k,v in sources.items()],
         'source_binding_examples':[{'worker':k[0],'sources':list(k[1:]),'n':v} for k,v in bound.items()],'max_peer':max_peer,'unknown_no_credit':True,'relation_restore_exact':True,'prior_order_exact':True},sort_keys=True))
if __name__=='__main__':run()
