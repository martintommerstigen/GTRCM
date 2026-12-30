"""Bounded OmenOS user-space organism experiment. Single writer; local Unix socket."""
import argparse
import fcntl
import json
import os
from pathlib import Path
import signal
import socket
import stat
import time
from field import ACTIONS,Field,Transition
from contact import Contact,Host
from native_protocol import Native,peer

def serve(base,runtime,endpoint):
    base=Path(base)
    runtime=Path(runtime)
    endpoint=Path(endpoint)
    lock=os.open(base/"state"/"writer.lock",os.O_CREAT|os.O_RDWR|os.O_NOFOLLOW,0o600)
    fcntl.flock(lock,fcntl.LOCK_EX|fcntl.LOCK_NB)
    checkpoint=base/"state"/"field.json"
    # Fail closed if checkpoint corrupted. No silent loss of learned state.
    field=Field.load(checkpoint) if checkpoint.exists() else Field()
    transitions=Transition(field)
    contact=Contact(base/"workspace"/"contact")
    host=Host(runtime,base/"workspace"/"shared.txt")
    native=Native(contact,base/"state"/"pause-native")
    if endpoint.exists():
        if not stat.S_ISSOCK(endpoint.lstat().st_mode):raise ValueError("unexpected socket path")
        endpoint.unlink()
    server=socket.socket(socket.AF_UNIX,socket.SOCK_STREAM)
    server.bind(str(endpoint));os.chmod(endpoint,0o600);server.listen(4)
    server.settimeout(0.25)
    running=True
    def stop(*_):
        nonlocal running
        running=False
    signal.signal(signal.SIGTERM,stop);signal.signal(signal.SIGINT,stop)
    last={}
    last_report=None
    changed=0
    count=0
    last_saved=sum(field.updates.values())
    def sample():
        nonlocal last,changed
        last=host.read()|contact.measure()
        changed=transitions.receive(last)
    def status():
        return {"schema":1,"observed":last,"predictions":{a:round(field.predict(a,last),4) for a in sorted(ACTIONS)},
                "updates":field.updates.copy(),"changes_this_run":changed,
                "action_receipts_this_run":count,"last_receipt":last_report,
                "native_contact":native.view({"worker":False}),"core_connected":False}
    def request(req,caller):
        nonlocal last_report,count
        if req=={"op":"status"}:return status()
        if req=={"op":"native_view"}:return native.view(caller)
        if set(req)=={"op","paused"} and req["op"]=="native_pause" and not caller["worker"]:
            native.toggle(req["paused"])
            return status()
        legacy=set(req)=={"op","action"} and req["op"]=="act" and not caller["worker"]
        motor=set(req)=={"op","action","expected"} and req["op"]=="native_act" and caller["worker"]
        if (legacy or motor) and req["action"] in ACTIONS:
            a=req["action"]
            sample()
            prior=last.copy()
            p=field.predict(a,prior)
            receipt=native.act(a,caller,req.get("expected") if motor else None)
            result=receipt["effect"]
            # The actual effect, not a commanded or presumed result, changes the weights.
            field.adapt(a,prior,float(result["accepted"]))
            count+=1
            sample()
            last_report={"action":a,"prior_prediction":round(p,4),"effect":result,"origin":receipt["origin"]}
            field.save(checkpoint)
            return receipt if motor else status()
        raise ValueError("unsupported contact")
    sample()
    deadline=time.monotonic()
    try:
        while running:
            # Polling cadence only bounds transport cost; adaptation has no time input.
            now=time.monotonic()
            if now>=deadline:
                sample();deadline=now+1
            total=sum(field.updates.values())
            if total-last_saved>=128:
                field.save(checkpoint);last_saved=total
            try:conn,_=server.accept()
            except socket.timeout:continue
            with conn:
                conn.settimeout(0.4)
                try:
                    data=b""
                    while len(data)<1024 and b"\n" not in data:
                        chunk=conn.recv(1024-len(data))
                        if not chunk:break
                        data+=chunk
                    if b"\n" not in data:raise ValueError("incomplete request")
                    req=json.loads(data.split(b"\n",1)[0])
                    if not isinstance(req,dict):raise ValueError("invalid request")
                    response=request(req,peer(conn))
                except (ValueError,TypeError,KeyError,OSError) as e:
                    response={"error":type(e).__name__}
                try:conn.sendall(json.dumps(response,allow_nan=False).encode()+b"\n")
                except OSError:pass
    finally:
        field.save(checkpoint)
        server.close();contact.close();endpoint.unlink(missing_ok=True);os.close(lock)

def call(endpoint,req):
    with socket.socket(socket.AF_UNIX,socket.SOCK_STREAM) as s:
        s.settimeout(2);s.connect(str(endpoint))
        s.sendall(json.dumps(req).encode()+b"\n")
        data=b""
        while b"\n" not in data and len(data)<65536:
            part=s.recv(8192)
            if not part:break
            data+=part
    return json.loads(data)
if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("--base",required=True)
    p.add_argument("--runtime",required=True)
    p.add_argument("--socket",required=True)
    a=p.parse_args()
    os.umask(0o077)
    serve(a.base,a.runtime,a.socket)

