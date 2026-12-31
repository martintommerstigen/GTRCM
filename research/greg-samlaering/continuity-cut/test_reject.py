"""Negative: corrupted operative file must not be promoted or overwritten."""
import hashlib,json,shutil,socket,sys,threading
from pathlib import Path
from greg_population import preflight
from greg_contact_device import monitor as contact,EVENT
from greg_relation_observer import monitor as relation
from greg_relation_checkpoint import WIRE
root=Path(sys.argv[1]);out=Path(sys.argv[2]);out.mkdir()
layout=preflight(root,5000);w=2501;g=layout.owner[w]
def pair():
    a,b=socket.socketpair(socket.AF_UNIX,socket.SOCK_DGRAM)
    a.setblocking(False);b.setblocking(False);return a,b
def corrupt(name):
    p=out/name;shutil.copyfile(root/name,p)
    with p.open('r+b') as f:
        f.seek(-1,2);x=f.read(1);f.seek(-1,2);f.write(bytes([x[0]^1]))
    return p,hashlib.sha256(p.read_bytes()).hexdigest()
def check(p,digest,report):
    status=json.loads(report.read_text())
    assert status['shutdown_drained'] is True
    assert status['shutdown_unprocessed_rows']==1 and status['checkpoint_restore']=='rejected' and status['checkpoint_error']
    assert hashlib.sha256(p.read_bytes()).hexdigest()==digest
    print(report.name,'rejected, unprocessed counted, original damaged file untouched',flush=True)
stop=threading.Event();stop.set()
p,h=corrupt('contact-gpu-field-v2.bin');pairs=[pair() for _ in layout.groups]
pairs[g][0].send(EVENT.pack(w,1,*([0.]*144),*([-1.]*10)))
contact([x[1] for x in pairs],stop,out/'contact.json',5000,p,layout=layout);check(p,h,out/'contact.json')
p,h=corrupt('relation-gpu-bank-v1.bin');rx,tx=pair();boxes=[pair() for _ in layout.groups]
tx.send(WIRE.pack(w,1,1,0,*([0]*6),-1,0))
relation(rx,stop,out/'relation.json',boxes,5000,p,layout=layout);check(p,h,out/'relation.json')
