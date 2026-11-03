#!/usr/bin/env python3
"""Falkor R72: give a G7 Core a claim from ANOTHER, unchanged source lineage.

Verify the original witness against its ORIGINAL RustWorld lineage; never
pretend that those bytes were acquired by the new G6 identity. This is a
read-only provenance bridge to an explicitly untrusted SKIN proposal.
Only Core can accept/reject/learn when its own pending inquiry is active.
"""
import argparse
from contextlib import redirect_stdout
from datetime import datetime, timezone
from decimal import Decimal
import io
import json
from pathlib import Path
import subprocess

import noaa_kp_witness as noaa

def cmd(*items):
    p=subprocess.run([str(x) for x in items],capture_output=True,text=True,timeout=20)
    if p.returncode:
        raise ValueError(f"required command rejected: {p.stderr[-500:]}")
    return p.stdout

def read_state(exe,target):
    s=json.loads(cmd(exe,"inquiry-status",target))
    if s.get("policy_version")!=7 or not s.get("core_inquiry_active"):
        raise ValueError("target Core has no active G6 inquiry")
    idx=s.get("core_expected_kp_index")
    cycle=s.get("core_inquiry_opened_cycle")
    if type(idx) is not int or type(cycle) is not int or idx<1 or cycle<1:
        raise ValueError("invalid Core inquiry metadata")
    return s

def recipient(exe,target):
    a=cmd(exe,"identity",target)
    fields=dict(x.split("=",1) for x in a.splitlines() if "=" in x)
    result=fields.get("RW0_EFFECTIVE_RECIPIENT_ID")
    if not result or len(result)!=64 or any(c not in "0123456789abcdef" for c in result):
        raise ValueError("invalid target recipient")
    return result

def datetime_epoch(timestamp):
    t=datetime.fromisoformat(timestamp.replace("Z","+00:00"))
    if t.tzinfo is None:t=t.replace(tzinfo=timezone.utc)
    t=t.astimezone(timezone.utc)
    if t.minute!=0 or t.hour%3!=0 or t.second!=0 or t.microsecond!=0:
        raise ValueError("source date is not aligned to UTC 3-hour intervals")
    return int(t.timestamp())

def verified_origin(exe,original_world,witness):
    if original_world is None or witness is None:
        raise ValueError("grant requires complete original witness lineage")
    with redirect_stdout(io.StringIO()):
        noaa.verify(witness,exe,original_world)
    receipt=json.loads((witness/"witness_receipt.json").read_bytes())
    raw=(witness/"raw_noaa_kp.json").read_bytes()
    if receipt["data_sha256"]!=noaa.hash_bytes(raw):
        raise ValueError("changed source bytes")
    if receipt.get("source_url")!=noaa.URL:
        raise ValueError("source URL does not match declared instrument")
    rows=json.loads(raw)
    if not isinstance(rows,list) or len(rows)<2:
        raise ValueError("insufficient published intervals")
    indexed={}
    for row in rows:
        t=datetime_epoch(row["time_tag"])
        v=Decimal(str(row["Kp"]))*100
        if v!=v.to_integral_value() or v<0 or v>900:
            raise ValueError("published Kp not exactly representable in centi units")
        if t in indexed:raise ValueError("duplicate published interval")
        indexed[t]=int(v)
    ordered=sorted(indexed)
    if any(b-a!=10800 for a,b in zip(ordered,ordered[1:])):
        raise ValueError("nonadjacent published intervals")
    return receipt,indexed

def communicate(exe,target,inbox,key,original_world,witness,decision,mode):
    state=read_state(exe,target)
    # Skin cannot silently answer a different question than Core asked.
    expected={"first":"FIRST","append":"NEXT",
              "recheck":"AUDIT"}
    if mode not in expected:
        raise ValueError("unsupported G7 source probe mode")
    if decision=="allow" and state.get("r72_probe_type")!=expected[mode]:
        raise ValueError("source response does not match active Core probe kind")
    pending=inbox/"pending"
    if pending.exists() and any(pending.iterdir()):
        raise ValueError("outstanding SKIN packet; process before new reply")
    to=recipient(exe,target)
    idx=state["core_expected_kp_index"]
    cycle=state["core_inquiry_opened_cycle"]
    if decision=="deny":
        nonce=f"deny_{'0'*24}_{idx:03d}_{cycle}"
        frame=cmd(exe,"queue",inbox,key,to,"unverified","spire_1","kp_decline",0,nonce)
        if not frame.startswith("SPOOLED_UNTRUSTED"):raise RuntimeError("SKIN refusal failed")
        return {"stage":"R72_SKIN_REFUSAL_NO_SOURCE","recipient":to,
                "source_sha256":None,"observed_centi_kp":None,
                "core_writes":0,"decision":"deny","inquiry_cycle":cycle}
    if decision!="allow":raise ValueError("decision is allow or deny")
    receipt,indexed=verified_origin(exe,original_world,witness)
    latest=state["r71_last_epoch"]
    if mode=="first":
        if state["r71_epochs"]!=0:raise ValueError("first allowed only on new G6 ledger")
        epoch=min(indexed)
    elif mode=="append":
        if not latest:raise ValueError("append requires a known prior epoch")
        epoch=latest+10800
    elif mode=="recheck":
        if not latest:raise ValueError("recheck requires a known prior epoch")
        epoch=latest
    else:raise ValueError("mode must be first, append, or recheck")
    if mode!="first" and epoch!=state.get("r72_probe_epoch"):
        raise ValueError("source answer targets wrong Core-selected interval")
    if epoch not in indexed:
        raise ValueError("requested physical interval missing from original published witness")
    value=indexed[epoch]
    nonce=f"r71_{receipt['data_sha256'][:24]}_{epoch:010d}"
    frame=cmd(exe,"queue",inbox,key,to,"noaa","spire_1","kp_level",value,nonce)
    if not frame.startswith("SPOOLED_UNTRUSTED"):
        raise RuntimeError("SKIN never affirmed limited, untrusted proposal")
    return {"stage":"R72_CROSS_LINEAGE_SOURCE_EVIDENCE_SPOOLED",
            "decision":"allow","mode":mode,"recipient":to,
            "original_lineage":receipt["effective_recipient_id"],
            "source_url":receipt["source_url"],"source_sha256":receipt["data_sha256"],
            "observed_unix_start":epoch,"observed_centi_kp":value,
            "snapshot_nonce":nonce,"inquiry_cycle":cycle,
            "has_instrument_attestation":False,"core_writes":0}

def main():
    parser=argparse.ArgumentParser()
    parser.add_argument("--exe",type=Path,required=True)
    parser.add_argument("--target-world",type=Path,required=True)
    parser.add_argument("--origin-world",type=Path)
    parser.add_argument("--witness",type=Path)
    parser.add_argument("--inbox",type=Path,required=True)
    parser.add_argument("--keyfile",type=Path,required=True)
    parser.add_argument("--decision",choices=["allow","deny"],required=True)
    parser.add_argument("--mode",choices=["first","append","recheck"],default="append")
    args=parser.parse_args()
    out=communicate(args.exe,args.target_world,args.inbox,args.keyfile,
                    args.origin_world,args.witness,args.decision,args.mode)
    print(json.dumps(out,sort_keys=True))
if __name__=="__main__":
    main()
