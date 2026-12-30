"""A later cohort may become consequential only after real local outcomes."""
import ctypes as C,sys,os,fcntl,array,termios,json
from pathlib import Path
G=Path.home()/'.local/share/greg-omen/2026-12-10-live/group-monsterbro'
sys.path[:0]=[str(Path(__file__).parent/'src'),str(G),str(G.parent/'spread')]
from greg_contact_device import Device,EVENT
P,Q,D=2500,5000,10
d=Device(Q,(P,Q))
def sample(cap):
    r,w=os.pipe2(os.O_NONBLOCK)
    try:
        cap=fcntl.fcntl(w,fcntl.F_SETPIPE_SZ,cap)
        half=cap//2;os.write(w,b'\0'*half)
        try:y=int(os.write(w,b'x'*4096)==4096)
        except BlockingIOError:y=0
        fill=array.array('i',[0]);fcntl.ioctl(r,termios.FIONREAD,fill,True)
        return cap,half,fill[0],y
    finally:os.close(w);os.close(r)
def packet(w,seq,cap,admitted=True):
    cap,used,after,y=sample(cap)
    r=[0.]*48;n=[0.]*48
    r[0]=2*cap/65536-1;r[1]=used/cap;n[0]=r[0];n[1]=after/cap
    return EVENT.pack(w,seq,*([0.]*48),*r,*n,*([-1.]*9+[float(y) if admitted else -1.]))
def sources(r):return r[91:93]
# old 0 search cursor advances on real outcomes, not on missing outcome.
r=d.step([packet(0,1,4096,False)])[0]
assert r[22]==0 and sources(r)==(-1,-1),sources(r)
initial=d.handoff().raw
r=d.step([packet(0,2,65536)])[0]
assert r[22]==1 and sources(r)==(-1,-1),sources(r)
# restore detached baseline; develop new source from independent pipe contacts.
d.receive_handoff(C.create_string_buffer(initial,len(initial)))
for j in range(256):d.step([packet(P+1,j+1,(65536,4096)[j%2])])
r=d.step([packet(0,2,65536,False)])[0]
assert r[22]==0 and sources(r)==(-1,-1),sources(r)
r=d.step([packet(0,3,65536)])[0]
assert r[22]==1 and P+1 in sources(r),sources(r)
first=sources(r);authority=[]
for seq in range(4,260):
    r=d.step([packet(0,seq,(65536,4096)[seq%2])])[0]
    authority.append(r[52])
assert max(authority)>0,max(authority)
print(json.dumps(dict(old_worker=0,new_worker=P+1,independent_learning_contacts=256,untrained_source_not_bound=True,no_outcome_not_bound=True,first_witnessed_binding=first,max_earned_peer_authority=max(authority),old_worker_observations=len(authority)+1)))

# Checkpoint recovery restores learned cross-cohort state and rejects wrong geometry.
from greg_contact_device import save_checkpoint,restore_checkpoint
import tempfile,hashlib
with tempfile.TemporaryDirectory(dir=Path(__file__).parent) as td:
    p=Path(td)/'field.bin'
    before=d.handoff().raw
    save_checkpoint(p,d)
    d.step([packet(0,260,65536)])
    assert restore_checkpoint(p,d) and d.handoff().raw==before
    d.generations=(2000,5000) # wrong declared geometry, not a change to device itself
    try:restore_checkpoint(p,d)
    except ValueError:pass
    else:raise AssertionError('wrong geometry accepted')
    assert d.handoff().raw==before
    d.generations=(2500,5000)
    legacy=Path(td)/'legacy.bin';legacy.write_bytes(hashlib.sha256(before).digest()+before)
    try:restore_checkpoint(legacy,d)
    except ValueError:pass
    else:raise AssertionError('untagged expanded field accepted')
    print(json.dumps(dict(geometry_bound_checkpoint=True,exact_recovery=True,wrong_geometry_rejected=True,untagged_expanded_state_rejected=True)))
