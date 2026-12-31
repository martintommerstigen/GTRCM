"""Actual CUDA monitor test using detached state and a real nonblocking pipe.
Stop is already requested at entry; queued admitted receipts must be handled.
The pipe result is a test witness, not experience attributed to live Greg."""
import array, fcntl, hashlib, json, os, shutil, socket, struct, sys, termios, threading
from pathlib import Path
from greg_population import preflight
from greg_contact_device import monitor as contact,EVENT,RESULT,geometry_prefix
from greg_relation_observer import monitor as relation
from greg_relation_checkpoint import read,WIRE
from types import SimpleNamespace
P,Q=2500,5000
root=Path(sys.argv[1]);runs=Path(sys.argv[2]);runs.mkdir()
layout=preflight(root,Q)
def sockets():
    pair=socket.socketpair(socket.AF_UNIX,socket.SOCK_DGRAM)
    for s in pair:s.setblocking(False)
    return pair
r,w=os.pipe2(os.O_NONBLOCK)
try:
    capacity=fcntl.fcntl(w,fcntl.F_SETPIPE_SZ,4096)
    os.write(w,b'0'*(capacity//2))
    try:outcome=int(os.write(w,b'x'*4096)==4096)
    except BlockingIOError:outcome=0
    after=array.array('i',[0]);fcntl.ioctl(r,termios.FIONREAD,after,True)
finally:os.close(r);os.close(w)
worker=P+1;group=layout.owner[worker];stop=threading.Event();stop.set()
con=runs/'contact.bin';shutil.copyfile(root/'contact-gpu-field-v2.bin',con)
prefix=geometry_prefix(SimpleNamespace(generations=layout.generations));start=con.read_bytes();initial=start[32+len(prefix):]
pairs=[sockets() for _ in layout.groups]
x=[0.]*48;y=[0.]*48;x[0]=capacity/65536;x[1]=.5;y[0]=x[0];y[1]=after[0]/capacity
pairs[group][0].send(EVENT.pack(worker,1,*([0.]*48),*x,*y,*([-1.]*9+[float(outcome)])))
contact([p[1] for p in pairs],stop,runs/'contact.json',Q,con,layout=layout)
a=json.loads((runs/'contact.json').read_text())
assert a['checkpoint_restore']=='restored' and a['gpu_rows']==1 and a['checkpoint_rows']==1 and not a['checkpoint_dirty'],a
ret=RESULT.unpack(pairs[group][0].recv(65536));assert ret[:2]==(worker,1)
new=con.read_bytes();assert new[:32]==hashlib.sha256(new[32:]).digest()
old_size=struct.unpack_from('<I',initial,16)[0]*P*10
assert new[32+len(prefix):32+len(prefix)+24+old_size]==initial[:24+old_size]
for pair in pairs:
    for s in pair:s.close()
# In a separate process/device context this other bank is restored in full.
rel=runs/'relation.bin';shutil.copyfile(root/'relation-gpu-bank-v1.bin',rel)
old,o,pn,pg=read(rel,Q)
rx,tx=sockets();boxes=[sockets() for _ in layout.groups]
tx.send(WIRE.pack(worker,1,1,outcome,*([0]*6),-1,0))
relation(rx,stop,runs/'relation.json',boxes,Q,rel,layout=layout)
b=json.loads((runs/'relation.json').read_text())
assert b['checkpoint_restore']=='restored' and b['gpu_rows']==1 and b['checkpoint_rows']==1 and not b['checkpoint_dirty'],b
data,new_order,_,_=read(rel,Q)
assert new_order.last[:P]==o.last[:P] and new_order.last[worker]==1
assert data[:P*1676]==old[:P*1676]
print(json.dumps(dict(physical_outcome=outcome,contact_rows=a['gpu_rows'],relation_rows=b['gpu_rows'],both_restored=True,both_saved=True,old_gpu_rows_exact=True,worker=worker,queued_before_stop=True)),flush=True)
