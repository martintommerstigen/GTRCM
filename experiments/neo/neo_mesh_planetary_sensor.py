#!/usr/bin/env python3
"""Neo/GTRCM LAN experiment v2: two independently consenting measurement nodes.

No OS mutation, no arbitrary shell execution, no persistent daemon, no Internet listener.
Nodes expose allowlisted CPU load, UTC timestamp and NOAA planetary Kp via a short-lived LAN socket.
Mutual message authentication: HMAC-SHA256 with a one-time shared key. Not encrypted.
This is an operational distributed-sensing toy, NOT ChatGPT-wide self-modification.
Standard Python 3 library only. Written for Martin Tømmerstigen's GTRCM programme.
"""
import argparse, datetime, hashlib, hmac, json, os, secrets, socket, sys, time
from pathlib import Path

MAX_MESSAGE = 8192
SENSORS = {"cpu_load_1m", "utc_timestamp", "planetary_k_index"}
def canonical(d):
    return json.dumps(d, sort_keys=True, separators=(",",":"), ensure_ascii=False).encode()
def sign(key, d):
    return hmac.new(key, canonical(d), hashlib.sha256).hexdigest()
def read_key(path):
    k = bytes.fromhex(Path(path).read_text().strip())
    if len(k) != 32: raise ValueError("Expected 32-byte key")
    return k
def receive(sock):
    b = b""
    while len(b) < MAX_MESSAGE:
        c = sock.recv(4096)
        if not c: break
        b += c
        if b"\n" in b: break
    if len(b) >= MAX_MESSAGE: raise ValueError("message too long")
    return json.loads(b.split(b"\n",1)[0])
def transmit(sock, data):
    sock.sendall(canonical(data)+b"\n")
def sensor_value(name):
    if name == "cpu_load_1m": return round(os.getloadavg()[0], 5)
    if name == "utc_timestamp": return datetime.datetime.now(datetime.timezone.utc).isoformat()
    if name == "planetary_k_index":
        # Explicit fixed HTTPS source; never accept remote-specified URLs.
        import urllib.request
        url = "https://services.swpc.noaa.gov/products/noaa-planetary-k-index.json"
        request = urllib.request.Request(url, headers={"User-Agent":"GTRCM-Neo-Sensor/0.2"})
        with urllib.request.urlopen(request, timeout=8) as response:
            raw = response.read(16000)
        obs = json.loads(raw)
        if not isinstance(obs,list) or not obs or not isinstance(obs[-1],dict):
            raise ValueError("unexpected NOAA data")
        row = obs[-1]; kp = float(row["Kp"])
        if not (0 <= kp <= 9): raise ValueError("invalid Kp")
        return {"source":"NOAA SWPC","source_url":url,
                "reported_time_utc":row["time_tag"], "kp":kp,
                "station_count":row.get("station_count"),
                "dataset_sha256":hashlib.sha256(raw).hexdigest(),
                "retrieved_at_utc":datetime.datetime.now(datetime.timezone.utc).isoformat()}
    raise ValueError("sensor denied")
def server(args):
    if not args.bind.startswith(("192.168.", "10.", "172.")): raise ValueError("Private LAN only")
    key = read_key(args.key)
    home = Path(args.home); home.mkdir(parents=True, exist_ok=True)
    audit = home/"events.jsonl"; lease = home/"local_sensor_lease.json"
    seen = set(); stop_at=time.monotonic()+args.lifetime
    bound = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    bound.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    bound.bind((args.bind,args.port)); bound.listen(3); bound.settimeout(1)
    print(json.dumps({"phase":"LISTENING","node":args.node,"bind":args.bind,"port":args.port,"expires_seconds":args.lifetime}),flush=True)
    should_stop=False
    while time.monotonic()<stop_at and not should_stop:
        try: conn,_=bound.accept()
        except socket.timeout: continue
        with conn:
            conn.settimeout(4)
            try:
                d=receive(conn); sig=d.pop("sig","")
                valid=hmac.compare_digest(sign(key,d),sig)
                recent=abs(time.time()-float(d.get("t",0)))<120
                nonce=d.get("nonce","")
                fresh=isinstance(nonce,str) and len(nonce)>=12 and nonce not in seen
                if not (valid and recent and fresh):
                    res={"status":"REFUSED","reason":"auth_freshness_or_replay"}
                else:
                    seen.add(nonce)
                    cmd=d.get("cmd"); sensor=d.get("sensor")
                    if cmd=="ping":
                        res={"status":"ACCEPTED","operation":"ping","from":args.node}
                    elif cmd=="offer":
                        if sensor not in SENSORS:
                            res={"status":"REFUSED","reason":"not_in_local_policy","sensor":str(sensor)}
                        else:
                            lease.write_text(json.dumps({"sensor":sensor,"authorized_by":args.node,"peer":d.get("from"),"at":time.time()}))
                            res={"status":"ACCEPTED","operation":"offer","sensor":sensor,"authorized_by":args.node}
                    elif cmd=="sample":
                        permitted = json.loads(lease.read_text())["sensor"] if lease.exists() else None
                        if permitted!=sensor:
                            res={"status":"REFUSED","reason":"no_local_consent","sensor":str(sensor)}
                        else:
                            try:
                                value = sensor_value(sensor)
                                res={"status":"ACCEPTED","operation":"sample","sensor":sensor,"value":value,"from":args.node}
                            except Exception as e:
                                res={"status":"REFUSED","reason":"sensor_unavailable","error_type":type(e).__name__}
                    elif cmd=="shutdown":
                        should_stop=True
                        res={"status":"ACCEPTED","operation":"shutdown"}
                    else:
                        res={"status":"REFUSED","reason":"unknown_command"}
                event={"utc":datetime.datetime.now(datetime.timezone.utc).isoformat(),"node":args.node,"source":str(d.get("from"))[:48],"cmd":str(d.get("cmd"))[:24],"sensor":str(d.get("sensor"))[:32],"status":res["status"],"reason":res.get("reason")}
                with audit.open("a") as f: f.write(json.dumps(event)+"\n")
                out={"data":res,"t":time.time(),"nonce":secrets.token_hex(12),"node":args.node}
                out["sig"]=sign(key,out); transmit(conn,out)
            except Exception as e:
                print(json.dumps({"phase":"REQUEST_ERROR","node":args.node,"type":type(e).__name__}),flush=True)
    bound.close()
    print(json.dumps({"phase":"STOPPED","node":args.node,"events":len(seen)}),flush=True)
def client(args):
    key=read_key(args.key)
    payload={"cmd":args.cmd,"from":args.node,"nonce":secrets.token_hex(12),"t":time.time()}
    if args.sensor: payload["sensor"]=args.sensor
    payload["sig"]=sign(key,payload)
    def exchange(obj):
        with socket.create_connection((args.peer,args.port),timeout=4) as sock:
            sock.settimeout(4); transmit(sock,obj); return receive(sock)
    reply=exchange(payload)
    sig=reply.pop("sig","")
    assert hmac.compare_digest(sig,sign(key,reply)), "unauthenticated server reply"
    print(json.dumps({"peer":args.peer,"request":args.cmd,"result":reply["data"],"response_authenticated":True}),flush=True)
    if args.cmd=="replay":
        reply2=exchange(payload); sig2=reply2.pop("sig","")
        assert hmac.compare_digest(sig2,sign(key,reply2))
        assert reply2["data"]["status"]=="REFUSED"
        print(json.dumps({"replay_result":reply2["data"],"response_authenticated":True}),flush=True)
def main():
    p=argparse.ArgumentParser()
    p.add_argument("role",choices=["serve","call"])
    p.add_argument("--node",required=True);p.add_argument("--key",required=True)
    p.add_argument("--bind",default="127.0.0.1");p.add_argument("--peer")
    p.add_argument("--port",type=int,default=49724);p.add_argument("--home",default="/tmp/neo_mesh_20261102")
    p.add_argument("--lifetime",type=int,default=90);p.add_argument("--sensor",default="")
    p.add_argument("--cmd",default="ping",choices=["ping","offer","sample","shutdown","replay"])
    args=p.parse_args()
    if args.role=="serve":server(args)
    else:
        if not args.peer:raise ValueError("--peer required")
        if args.cmd=="replay":
            # Client wants to check that a previously seen ping cannot be accepted twice.
            args.cmd="ping"
            key=read_key(args.key)
            d={"cmd":"ping","from":args.node,"nonce":secrets.token_hex(12),"t":time.time()}
            d["sig"]=sign(key,d)
            def exch():
                with socket.create_connection((args.peer,args.port),timeout=4) as s:
                    s.settimeout(4);transmit(s,d);return receive(s)
            a,b=exch(),exch()
            for m in (a,b):
                sig=m.pop("sig","");assert hmac.compare_digest(sig,sign(key,m))
            assert a["data"]["status"]=="ACCEPTED" and b["data"]["status"]=="REFUSED"
            print(json.dumps({"replay_first":a["data"],"replay_second":b["data"],"authenticated":True}),flush=True)
        else:client(args)
if __name__=="__main__":main()
