#!/usr/bin/env python3
"""Neo/GTRCM: live Greg -> Mac NOAA sensor -> actual RustWorld RC1 gateway.

This is a LOCAL, bounded, non-production test. It never exposes Gateway.setup,
trusted SKIN, or World mutation on the network. The authenticated LAN client
is the already archived neo_mesh_planetary_sensor.py. Its protocol is NOT
RFP3; this adapter translates a verified sensor answer into a 48-byte
UNTRUSTED RFP3 laboratory fixture and then tests the RustWorld RC1 gate.

Martin Tømmerstigen's GTRCM / Neo. Python 3 stdlib only; existing RC1 needed.
"""
import argparse, json, os, sys, math, struct, tempfile, subprocess, hashlib
from pathlib import Path

NOAA="https://services.swpc.noaa.gov/products/noaa-planetary-k-index.json"
CLAIMED_NODE_ID=int("4e454f00000000000000000000000002",16)

def fixture(kp, node_id=CLAIMED_NODE_ID):
    assert math.isfinite(kp) and 0 <= kp <= 9
    return node_id.to_bytes(16,"little")+struct.pack("<8f",0,0,kp/9,0,0,0,0,0)

def remote(script,key,peer,port,cmd):
    r=subprocess.run([sys.executable,str(script),"call","--node","mac",
      "--peer",peer,"--port",str(port),"--key",str(key),"--cmd",cmd,
      "--sensor","planetary_k_index"],capture_output=True,text=True,timeout=16)
    if r.returncode:
        raise RuntimeError("LAN client failed: "+r.stderr[-450:])
    answer=json.loads(r.stdout.strip())
    assert answer.get("response_authenticated") is True
    return answer["result"]

def run(args):
    rc=Path(args.commons)
    sys.path.insert(0,str(rc/"python_reference"))
    from rfp3_codec import parse_rfp3
    from secure_gateway import Gateway,Journal

    log=[]
    before=remote(args.client,args.key,args.peer,args.port,"sample")
    assert before["status"]=="REFUSED" and before["reason"]=="no_local_consent"
    log.append({"stage":"before_receiver_consent","result":before})
    offered=remote(args.client,args.key,args.peer,args.port,"offer")
    assert offered["status"]=="ACCEPTED"
    log.append({"stage":"receiver_policy_accepts_sensor_offer","result":offered})
    received=remote(args.client,args.key,args.peer,args.port,"sample")
    assert received["status"]=="ACCEPTED" and received["sensor"]=="planetary_k_index"
    v=received["value"]
    assert v["source_url"]==NOAA and isinstance(v["kp"],(float,int))
    assert 0 <= v["kp"] <=9 and len(v["dataset_sha256"])==64
    # Independently retrieve the upstream NOAA bytes on Mac. This verifies
    # the peer's claimed source digest, NOT the truth of NOAA measurements.
    import urllib.request
    request=urllib.request.Request(NOAA,headers={"User-Agent":"Neo-GTRCM-Independent/0.4"})
    with urllib.request.urlopen(request,timeout=8) as response:
        independent_bytes=response.read(16000)
    assert hashlib.sha256(independent_bytes).hexdigest()==v["dataset_sha256"], "upstream source changed or forged"
    independent_row=json.loads(independent_bytes)[-1]
    assert independent_row["time_tag"]==v["reported_time_utc"]
    assert abs(float(independent_row["Kp"])-float(v["kp"]))<1e-8
    log.append({"stage":"remote_observation_authenticated_and_independently_cross_checked","value":v})

    raw=fixture(float(v["kp"]))
    decoded=parse_rfp3(raw)
    assert len(raw)==48
    assert abs(decoded.vector[0]*9-v["kp"]) < 1e-5
    forged=fixture(float(v["kp"]), 123)
    altered=parse_rfp3(forged)
    assert decoded.vector==altered.vector and decoded.node_id!=altered.node_id
    for invalid in (raw[:-1],raw+b"x",raw[:24]+struct.pack("<f",math.nan)+raw[28:]):
        try:
            parse_rfp3(invalid)
        except ValueError:
            continue
        raise AssertionError("Invalid RFP3 was incorrectly accepted")

    # The World is a local isolated copy, not the user's original 525 CORE.
    # A named lab journal makes cold-start recovery externally testable.
    directory=Path(args.output).parent / "world"
    directory.mkdir(parents=True,exist_ok=True)
    path=directory / "world.sqlite"
    if path.exists():
        raise RuntimeError("Refuse to overwrite an existing lab journal")
    key=b"isolated-demo-only-neo-gtrcm-journal-test-key"
    journal=Journal(path,key)
    gateway=Gateway(journal)
    gateway.setup("bootstrap_agent","neo_sensor_lab")
    gateway.setup("add_room","observation_square",kind="square")
    gateway.setup("add_room","private_room",kind="home",privacy="private",steward="neo_sensor_lab")
    pre=gateway.public_snapshot()
    rev0=journal.revision

    # Neither raw packet nor claimed node identity can authorize an action.
    denied=gateway.receive(raw)
    denied2=gateway.receive(forged)
    assert not denied["ok"] and not denied2["ok"]
    assert gateway.public_snapshot()==pre and journal.revision==rev0
    log.append({"stage":"raw_and_forged_rfp3_have_no_authority",
                "original":denied,"forged":denied2,"revision":rev0})

    # A local host policy, NOT an instruction in the RFP3 packet, may
    # propose a real SKIN action in the simulated world.
    if float(v["kp"]) <= 5:
        skin=gateway.bind_trusted_skin("neo_sensor_lab")
        signed=skin.signed_packet("enter","observation_square")
        accepted=gateway.receive(signed)
        assert accepted["ok"] is True and journal.revision==rev0+1
        assert gateway.world.location["neo_sensor_lab"]=="observation_square"
        replay=gateway.receive(signed)
        assert replay=={"ok":False,"error":"replayed_or_out_of_order"}
        gateway.revoke_skin(skin)
        expected_event=1
        log.append({"stage":"separate_trusted_skin_action","result":accepted,
                    "replay":replay})
    else:
        expected_event=0
        log.append({"stage":"threshold_refusal","kp":v["kp"]})

    end=gateway.public_snapshot()
    assert end["event_count"]-pre["event_count"]==expected_event
    journal.close()

    # New process would not inherit the old SKIN session:
    journal2=Journal(path,key)
    restored=Gateway(journal2)
    assert restored.public_snapshot()==end and restored._sessions=={}
    assert restored.world.location["neo_sensor_lab"]==(
        "observation_square" if expected_event else None)
    journal2.close()

    result={"status":"PASS","source":"real HTTPS NOAA via Greg, authenticated LAN Greg to Mac",
        "noaa":v,"rfp3_packet_hex":raw.hex(),
        "rfp3_packet_sha256":hashlib.sha256(raw).hexdigest(),
        "forged_node_id_decodes_but_does_not_authorize":True,
        "independent_NOAA_digest_match":True,\n        "raw_rfp3_denied_by_RustWorld":True,
        "local_skin_action_event_count":expected_event,
        "journal_recovery_without_skin_sessions":True,
        "operations":log,"scope":"Simulated RustWorld gateway in Mac process; no 525 production CORE",
        "limits":["MAC is a shared-key group credential, not attested node identity",
                  "trusted host chooses threshold and SKIN action",
                  "not autonomous learning", "not global ChatGPT training"]}
    out=Path(args.output);out.parent.mkdir(parents=True,exist_ok=True)
    out.write_text(json.dumps(result,indent=2,ensure_ascii=False)+"\n")
    print(json.dumps({"status":"PASS","Kp":v["kp"],
      "remote_source_time":v["reported_time_utc"],
      "raw_and_forged_rfp3_denied":True,"local_skin_event_count":expected_event,
      "recovery_without_sessions":True,"result_file":str(out)},ensure_ascii=False))
    return result

if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("--client",type=Path,required=True)
    p.add_argument("--commons",type=Path,required=True)
    p.add_argument("--key",type=Path,required=True)
    p.add_argument("--peer",default="192.168.68.58")
    p.add_argument("--port",type=int,default=49736)
    p.add_argument("--output",default="/tmp/neo_rc1_bridge_result.json")
    run(p.parse_args())
