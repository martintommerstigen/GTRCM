#!/usr/bin/env python3
"""R69: queue a pinned, OFFLINE-verifiable NOAA witness into G4 SKIN.

This tool can ONLY spool untrusted offers. It neither writes Core journal
nor calls Core ingest/step. A verified HTTPS publication is not a signed
physical instrument and may NOT acquire field authority.
"""
import argparse
from datetime import datetime, timezone
import json
from pathlib import Path
import subprocess
import noaa_kp_witness as witness_module

CHANNEL = "kp_change"
TARGET = "spire_1"
MAX_BATCH = 1

def parse_t(text):
    t = datetime.fromisoformat(text.replace("Z", "+00:00"))
    if t.tzinfo is None:
        t = t.replace(tzinfo=timezone.utc)
    return t.astimezone(timezone.utc)

def verified_changes(exe, world, witness):
    # Verifies the *raw bytes* against a receipt, plus current recipient ID.
    # It does not fetch any new data or confer physical instrument authority.
    witness_module.verify(witness, exe, world)
    receipt=json.loads((witness/"witness_receipt.json").read_bytes())
    if receipt.get("protocol") != witness_module.PROTOCOL:
        raise ValueError("witness protocol mismatch")
    if receipt.get("source_url") != witness_module.URL:
        raise ValueError("unexpected source URL")
    raw=(witness/"raw_noaa_kp.json").read_bytes()
    if receipt["data_sha256"] != witness_module.hash_bytes(raw):
        raise ValueError("untrusted modified source")
    rows=json.loads(raw)
    if len(rows)<2:
        raise ValueError("no consecutive observations")
    for old,new in zip(rows,rows[1:]):
        if (parse_t(new["time_tag"])-parse_t(old["time_tag"])).total_seconds()!=10800:
            raise ValueError("incomplete or non-adjacent historical observations")
    if any(type(row["Kp"]) not in (float,int) or not 0<=row["Kp"]<=9 for row in rows):
        raise ValueError("invalid source values")
    changes=[]
    for i in range(1,len(rows)):
        before=float(rows[i-1]["Kp"])
        now=float(rows[i]["Kp"])
        changes.append((i, (now>before)-(now<before)))
    return receipt,changes

def queue(exe, world, witness, inbox, keyfile, start, count):
    if not 1<=count<=MAX_BATCH:
        raise ValueError(f"count must be 1..{MAX_BATCH}")
    receipt,changes=verified_changes(exe,world,witness)
    if start<1 or start+count-1>len(changes):
        raise ValueError("selected history is outside this frozen source")
    # The existing inbox orders by content hash, NOT observation time.
    # Permit only one outstanding item; caller must explicitly ingest + tick
    # before asking SKIN to spool the next historical item.
    pending=inbox/"pending"
    if pending.exists() and any(pending.iterdir()):
        raise ValueError("outstanding Skin packets: ingest/step before next historic observation")
    recipient=receipt["effective_recipient_id"]
    digest=receipt["data_sha256"]
    selected=changes[start-1:start-1+count]
    for i,direction in selected:
        nonce=f"r63_{digest[:24]}_{i:03d}"
        cmd=[str(exe),"queue",str(inbox),str(keyfile),recipient,
             "noaa",TARGET,CHANNEL,str(direction),nonce]
        result=subprocess.run(cmd,capture_output=True,text=True,timeout=12)
        if result.returncode:
            raise RuntimeError(f"SKIN queue refused index {i}: {result.stderr.strip()}")
        if not result.stdout.strip().startswith("SPOOLED_UNTRUSTED"):
            raise RuntimeError("unexpected SKIN result")
    return {
       "stage":"R69_UNTRUSTED_SKIN_SPOOLED_ONLY",
       "source_url":receipt["source_url"],
       "source_sha256":digest,
       "recipient":recipient,
       "first_transition_index":selected[0][0],
       "last_transition_index":selected[-1][0],
       "count":len(selected),
       "field_authority":False,
       "core_writes":0,
       "requires_separate_core_ingest_and_step":True,
    }

def main():
    p=argparse.ArgumentParser()
    p.add_argument("mode",choices=["queue","validate"])
    p.add_argument("--exe",type=Path,required=True)
    p.add_argument("--world",type=Path,required=True)
    p.add_argument("--witness",type=Path,required=True)
    p.add_argument("--inbox",type=Path)
    p.add_argument("--keyfile",type=Path)
    p.add_argument("--start",type=int,default=1)
    p.add_argument("--count",type=int,default=1)
    args=p.parse_args()
    if args.mode=="validate":
        receipt,values=verified_changes(args.exe,args.world,args.witness)
        print(json.dumps({"stage":"VALIDATED_NO_CORE_WRITES",
            "source_sha256":receipt["data_sha256"],
            "world_recipient":receipt["effective_recipient_id"],
            "available_changes":len(values),
            "physical_authority":False},sort_keys=True))
        return
    if not args.inbox or not args.keyfile:
        p.error("queue requires --inbox and --keyfile")
    report=queue(args.exe,args.world,args.witness,args.inbox,args.keyfile,args.start,args.count)
    print(json.dumps(report,sort_keys=True))

if __name__=="__main__":
    main()
