"""One existing worker 709, additional native SKIN route.
No access to host mouse/keyboard, shell, user documents or legacy shared writes.
"""
import argparse
import collections
import importlib.util
import json
import math
import os
import re
import signal
import socket
import stat
import struct
import sys
import time
from pathlib import Path

OLD=Path.home()/".local/share/greg-programrom/code"
sys.path.insert(0,str(OLD))
spec=importlib.util.spec_from_file_location("greg_program_contact",OLD/"contact.py")
pc=importlib.util.module_from_spec(spec);spec.loader.exec_module(pc)
from operative_plasticity import Field,uniform,loss,mixing
import greg_spor as SP
import cell_inquiry as inquiry
from greg_whole import Whole,read_worker
ACTIONS=("create","remove","write","drain")
NATIVE=re.compile(r"desktop:omen[01],(?:[0-9]|1[0-6]):(?:create|remove|write|drain)\Z")
GEOMETRY=re.compile(r"desktop:omenG[01],[0-9]{1,8},[0-9]{1,8},[0-9]{1,8},[0-9]{1,5}:(?:create|remove|write|drain)\Z")
EPOCH=re.compile(r"[a-f0-9]{32}\Z")
BASE=Path.home()/"claude/hel-greg/omen-os-v0"
FIELD=pc.FIELD
STATUS=BASE/"state"/"native-worker-status.json"
class Unavailable(Exception):pass

def request(endpoint,message,require_peer=True):
    with socket.socket(socket.AF_UNIX,socket.SOCK_STREAM) as s:
        s.settimeout(2)
        if not stat.S_ISSOCK(endpoint.lstat().st_mode):raise Unavailable("not socket")
        s.connect(str(endpoint))
        pid,uid,_=struct.unpack("3i",s.getsockopt(socket.SOL_SOCKET,socket.SO_PEERCRED,12))
        if uid!=os.getuid():raise Unavailable("wrong uid")
        if require_peer and not any(x.rsplit(":",1)[-1].split("/")[-1]=="omen-os-shadow-v0.service"
              for x in Path(f"/proc/{pid}/cgroup").read_text().splitlines()):
            raise Unavailable("wrong service")
        s.sendall(json.dumps(message,separators=(",",":")).encode()+b"\n")
        with s.makefile("rb") as f:raw=f.readline(65536)
        if not raw or len(raw)>=65536:raise Unavailable("bad receipt")
        data=json.loads(raw)
        if not isinstance(data,dict) or "error" in data:raise Unavailable("contact unavailable")
        return data

def physical(p):
    if not isinstance(p,dict) or set(p)!={"file_present","pipe_fill"}:raise ValueError("physical")
    a,b=p["file_present"],p["pipe_fill"]
    if type(a) not in (int,float) or a not in (0,1) or type(b) not in (int,float) or not math.isfinite(b) or not 0<=b<=1:
        raise ValueError("physical value")
    return {"file_present":float(a),"pipe_fill":float(b)}

def key(p,a):
    x=physical(p)
    if a not in ACTIONS:raise ValueError("action")
    return f"desktop:omen{int(x['file_present'])},{round(16*x['pipe_fill'])}:{a}"

def geometry(p,g,a):
    x=physical(p)
    if a not in ACTIONS or not isinstance(g,dict) or set(g)!={"pipe_bytes","pipe_capacity","pipe_atomic"}:raise ValueError("geometry")
    n,cap,atom=(g[k] for k in ("pipe_bytes","pipe_capacity","pipe_atomic"))
    if any(type(v) is not int for v in (n,cap,atom)) or not 0<=n<=cap<=99999999 or not 0<atom<=cap:raise ValueError("geometry bounds")
    if abs(x["pipe_fill"]-n/cap)>1e-8:raise ValueError("geometry disagreement")
    request=4096 if a in ("write","drain") else 1
    return f"desktop:omenG{int(x['file_present'])},{n},{cap},{atom},{request}:{a}"

def cursor(v):
    e,s=v["epoch"],v["seq"]
    if not isinstance(e,str) or not EPOCH.fullmatch(e) or type(s) is not int or s<0:
        raise ValueError("cursor")
    return e,s

def receipt(r):
    e,s=cursor(r)
    if s<1 or r["origin"] not in ("other_local","worker_route"):raise ValueError("origin")
    legacy=key(r["before"],r["action"]);k=geometry(r["before"],r["geometry_before"],r["action"]);geometry(r["after"],r["geometry_after"],r["action"])
    f=r["effect"]
    if type(f["accepted"]) is not bool or type(f["amount"]) is not int or f["amount"]<0:
        raise ValueError("effect")
    act=r["action"];limit=4096 if act in ("write","drain") else 1
    if f["accepted"] and (f["errno"] is not None or not 1<=f["amount"]<=limit):raise ValueError("positive")
    if not f["accepted"] and (f["amount"]!=0 or f["errno"] not in ("EEXIST","ENOENT","EAGAIN","EWOULDBLOCK")):
        raise ValueError("negative")
    g,h=r["geometry_before"],r["geometry_after"]
    if any(g[k]!=h[k] for k in ("pipe_capacity","pipe_atomic")):raise ValueError("geometry changed during action")
    delta=h["pipe_bytes"]-g["pipe_bytes"]
    before,after=r["before"]["file_present"],r["after"]["file_present"]
    if not f["accepted"]:
        if delta or before!=after:raise ValueError("refused but changed")
    elif act in ("write","drain"):
        if delta!=(f["amount"] if act=="write" else -f["amount"]) or before!=after:raise ValueError("pipe effect mismatch")
    elif delta or (before,after)!=((0.,1.) if act=="create" else (1.,0.)):raise ValueError("file effect mismatch")
    # Compatibility, not a reward; unknown never aliases a refusal.
    return (e,s),k,legacy,1 if f["accepted"] else -1

def native_rows(rows):
    if not isinstance(rows,dict) or len(rows)>136 or any(not NATIVE.fullmatch(k) for k in rows):
        raise ValueError("native namespace")
    return Field(rows)

def geometry_rows(rows):
    if not isinstance(rows,dict) or len(rows)>4096 or any(not GEOMETRY.fullmatch(k) for k in rows):raise ValueError("geometry namespace")
    return Field(rows)

class Bridge:
    def __init__(self,whole,cell,rows=None,seen=None,geo=None):
        self.whole=whole;self.cell=cell
        self.native=native_rows(rows or {}) # old operative responses retained, not replayed
        self.geometry=geometry_rows(geo or {})
        self.seen=tuple(seen) if seen is not None else None
        self.count=collections.Counter()
        self.dirty=False
        self.witness=None
    def emit(self,r):
        if self.witness is not None:
            try:self.witness(r)
            except OSError:self.count["witness_unavailable"]+=1
    def learn(self,k,legacy,y):
        # Renew a distinct operative relation. Prior can influence the new
        # field only through its first actual local consequence; old field retained.
        assert GEOMETRY.fullmatch(k) and NATIVE.fullmatch(legacy)
        blank=uniform()
        prior=self.geometry.read(k,blank)
        if k not in self.geometry.rows:
            if len(self.geometry.rows)>=4096:
                self.count["geometry_no_slot"]+=1;return
            teacher=self.native.read(legacy,blank)
            a=mixing(max(-6.,min(6.,4*(loss(blank,y+8)-loss(teacher,y+8)))))
            prior=[a*t+(1-a)*z for t,z in zip(teacher,blank)]
            self.count["geometry_born"]+=1
            self.count["geometry_prior_contrast"]+=int(a>.5)
        if not self.geometry.contact(k,y,prior):raise RuntimeError("invalid geometry contact")
        if SP.motsier(prior,y):
            self.cell.open[k]=self.cell.seq
            self.count["contradiction"]+=1
        self.dirty=True
    def observe(self,v):
        current=cursor(v);p=physical(v["before"]);g=v["geometry"]
        geometry(p,g,"write")
        if v["actions"]!=sorted(ACTIONS) or type(v["paused"]) is not bool:raise ValueError("view")
        if self.seen is None or self.seen[0]!=current[0]:
            # No replay from an unobserved process lifetime.
            self.seen=current;self.dirty=True
        elif current[1]>self.seen[1]:
            if current[1]>self.seen[1]+1:self.count["unseen_gap"]+=current[1]-self.seen[1]-1
            r=v.get("receipt")
            got,k,legacy,y=receipt(r)
            if got!=current:raise ValueError("receipt mismatch")
            self.seen=current;self.dirty=True
            if r["origin"]=="other_local":
                self.learn(k,legacy,y)
                self.count["other_local_witness"]+=1
                self.emit(r)
            else:self.count["own_not_replayed"]+=1
        elif current[1]<self.seen[1]:raise ValueError("old sequence")
        return current,p,g
    def once(self,req,own=True):
        v=req({"op":"native_view"});cur,p,g=self.observe(v)
        if not own or v["paused"]:return False
        offered={geometry(p,g,a):a for a in ACTIONS}
        for k in self.whole.carried_offered(offered):self.cell.open[k]=self.cell.seq
        # No inaccessible native contact blocks the other current affordances.
        # This is the existing desktop policy; unrelated old questions untouched.
        for k in tuple(self.cell.open):
            if (NATIVE.fullmatch(k) or GEOMETRY.fullmatch(k)) and k not in offered:self.cell.set_aside(k)
        for k in offered:
            if k not in self.cell.trace:
                predicted=SP.ventet(self.geometry.read(k,uniform()))
                if predicted is not None:self.cell.trace[k]=[predicted]
        trial=self.cell.choose([inquiry.Offer("omen-native",k) for k in offered])
        if trial is None:return False
        a=offered[trial.contact]
        try:
            r=req({"op":"native_act","action":a,
                   "expected":{"epoch":cur[0],"seq":cur[1],"before":p,"geometry":g}})
            got,k,legacy,y=receipt(r)
            if got!=(cur[0],cur[1]+1) or k!=trial.contact or r["origin"]!="worker_route":
                raise ValueError("unmatched return")
            if not self.cell.receive(trial,"observed",y):raise ValueError("cell rejected")
            self.seen=got
            self.learn(k,legacy,y)
            self.count["own_contact"]+=1
            self.count["own_accepted" if y==1 else "own_refused"]+=1
            self.emit(r)
            if trial.contact in self.cell.open and (trial.mode=="examine" or not self.whole.reopen(self.cell.seq)):
                self.cell.set_aside(trial.contact)
            return True
        except (Unavailable,ValueError,OSError,KeyError,TypeError):
            if self.cell.pending:self.cell.receive(trial,"unresolved",None)
            self.dirty=True
            self.count["unresolved"]+=1
            return False
        finally:
            if len(self.cell.journal)>512:del self.cell.journal[:-128]

def atomic(path,v):
    temp=path.with_suffix(".native-next")
    fd=os.open(temp,os.O_CREAT|os.O_TRUNC|os.O_WRONLY|os.O_NOFOLLOW,0o600)
    with os.fdopen(fd,"w") as f:
        json.dump(v,f,separators=(",",":"),allow_nan=False);f.flush();os.fsync(f.fileno())
    os.replace(temp,path)
    fd=os.open(path.parent,os.O_DIRECTORY|os.O_RDONLY)
    try:os.fsync(fd)
    finally:os.close(fd)

def restore(whole,cell,path):
    whole.meta=Field()
    pc.restore_local(whole,cell,path)
    v=json.loads(path.read_text()) if path.exists() else {}
    seen=v.get("native_cursor")
    if seen is not None:
        if not isinstance(seen,list) or len(seen)!=2:raise ValueError("native cursor")
        cursor({"epoch":seen[0],"seq":seen[1]})
    return Bridge(whole,cell,v.get("native_meta",{}),seen,v.get("native_geometry",{}))

def save(b,path):
    # Same operative file and legacy weights, additive local namespace.
    v={"version":2,"worker":709,"seq":b.cell.seq,"rask":SP.gyldig(b.whole.spor_rask),
       "meta":b.whole.meta.dump(),"native_meta":b.native.dump(),"native_geometry":b.geometry.dump(),
       "native_cursor":list(b.seen) if b.seen else None}
    atomic(path,v);b.dirty=False

def status(b,active):
    atomic(STATUS,{"worker":709,"session":b.whole.session,"seq":b.cell.seq,
                   "active":active,"route":"omen-native","counts":dict(b.count),
                   "legacy_rows":len(b.whole.meta.rows),"native_rows":len(b.native.rows),"geometry_rows":len(b.geometry.rows)})

def main():
    # A single writer; refuse to run alongside the existing programroom worker.
    import fcntl
    lock=os.open(FIELD.parent/"omen-native-writer.lock",os.O_CREAT|os.O_RDWR|os.O_NOFOLLOW,0o600)
    fcntl.flock(lock,fcntl.LOCK_EX|fcntl.LOCK_NB)
    # Verify old unit not running without using any command executor.
    cg=Path("/sys/fs/cgroup")/Path("/proc/self/cgroup").read_text().split("::",1)[1].strip().lstrip("/")
    old=cg.parent/"greg-programrom-contact.service"/"cgroup.procs"
    if old.exists() and old.read_text().strip():raise RuntimeError("old contact writer active")
    g,w=read_worker()
    if g is None or not w:raise RuntimeError("live worker unavailable")
    whole=Whole(709);cell=inquiry.Cell(709);whole.restore_cell(cell)
    b=restore(whole,cell,FIELD)
    out=Path(os.environ.get("XDG_RUNTIME_DIR",f"/run/user/{os.getuid()}"))/"greg-visual"/"native-body.json"
    def witness(r):
        # Timestamp is reception by the existing worker, not implied instant of motor act.
        atomic(out,{"v":1,"at_ns":time.time_ns(),"receipt":r})
    b.witness=witness
    endpoint=BASE/"state"/"contact.sock"
    def req(m):return request(endpoint,m)
    # Wait only for the transport to become ready after login.
    for attempt in range(20):
        try:
            b.observe(req({"op":"native_view"}));break
        except (Unavailable,OSError,ValueError,KeyError,TypeError):
            if attempt==19:raise
            time.sleep(.25)
    save(b,FIELD);status(b,True)
    running=True
    def stop(*_):
        nonlocal running
        running=False
    signal.signal(signal.SIGTERM,stop);signal.signal(signal.SIGINT,stop)
    portion=0
    print("LIVE existing worker",709,"seq",cell.seq,"legacy",len(whole.meta.rows),"native",len(b.native.rows),flush=True)
    try:
        while running:
            before=b.count["own_contact"]+b.count["other_local_witness"]
            try:b.once(req)
            except (Unavailable,ValueError,OSError,KeyError,TypeError):b.count["unavailable"]+=1
            after=b.count["own_contact"]+b.count["other_local_witness"]
            portion+=after-before
            if portion>=8:
                save(b,FIELD);portion=0
            if after!=before:status(b,True)
            # Transport/resource pacing only, neither a reward nor model time input.
            time.sleep(.6)
    finally:
        if b.dirty:save(b,FIELD)
        status(b,False)
        os.close(lock)
        print("STOP",dict(b.count),flush=True)
if __name__=="__main__":main()

