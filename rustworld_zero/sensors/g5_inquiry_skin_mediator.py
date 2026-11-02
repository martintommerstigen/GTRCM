#!/usr/bin/env python3
"""Falkor R70: Skin response to an actual Core-owned, read-only G5 inquiry.

This program can only spool a bounded unverified offer (allow) or refusal
(deny). It NEVER changes Core, creates an inquiry, or grants source authority.
The source witness is HTTPS + locally hash bound, not signed magnetometer data.
"""
import argparse
import json
from pathlib import Path
import subprocess
from contextlib import redirect_stdout
import io
from noaa_g4_skin_proposals import verified_changes

def command(*args):
    p=subprocess.run([str(x) for x in args],capture_output=True,text=True,timeout=18)
    if p.returncode:
        raise ValueError("command rejected: " + p.stderr[-600:])
    return p.stdout

def mediate(exe,world,witness,inbox,key,decision):
    if decision not in ("allow","deny"):
        raise ValueError("decision must be allow or deny")
    state=json.loads(command(exe,"inquiry-status",world))
    if state.get("policy_version")!=5 or not state.get("core_inquiry_active"):
        raise ValueError("no active Core-originated inquiry; Skin does not invent one")
    idx=state.get("core_expected_kp_index")
    if type(idx) is not int or idx<1 or idx>999:
        raise ValueError("Core has no valid pending historical source index")
    cycle=state.get("core_inquiry_opened_cycle")
    if type(cycle) is not int or cycle<1:
        raise ValueError("no Core query epoch")
    pending=inbox/"pending"
    if pending.exists() and any(pending.iterdir()):
        raise ValueError("pending Skin packet: no second message before ingestion")
    if decision=="deny":
        # An explicit refusal must work even when there is NO sensor.
        # It cannot learn a Kp value or claim to have observed one.
        info=command(exe,"identity",world)
        fields=dict(line.split("=",1) for line in info.splitlines() if "=" in line)
        recipient=fields.get("RW0_EFFECTIVE_RECIPIENT_ID")
        if not recipient or len(recipient)!=64:
            raise ValueError("cannot bind denial to a verified local recipient")
        nonce=f"deny_{'0'*24}_{idx:03d}_{cycle}"
        result=command(exe,"queue",inbox,key,recipient,"unverified",
                       "spire_1","kp_decline",0,nonce)
        if not result.startswith("SPOOLED_UNTRUSTED"):
            raise RuntimeError("SKIN denial was not queued as untrusted")
        return {"stage":"SKIN_RESPONSE_ONLY","decision":"deny",
                "observed_kp_change":None,"source_sha256":None,
                "source_access_required":False,
                "expected_index":idx,"inquiry_cycle":cycle,
                "recipient":recipient,"nonce":nonce,
                "core_writes":0,"physical_field_authority":False}
    if witness is None:
        raise ValueError("granting an observation requires a source witness")
    # The verifier prints its own human audit line; keep the Skin reply a single JSON object.
    with redirect_stdout(io.StringIO()):
        receipt,changes=verified_changes(exe,world,witness)
    source="kp_"+receipt["data_sha256"][:24]
    expected=state.get("core_inquiry_stream")
    if expected and expected!=source:
        raise ValueError("Core is already bound to a different observed source")
    if idx>len(changes):
        raise ValueError("requested history not available in frozen witness")
    if changes[idx-1][0]!=idx:
        raise ValueError("non-contiguous source index")
    direction=changes[idx-1][1] if decision=="allow" else 0
    nonce=(f"r63_{receipt['data_sha256'][:24]}_{idx:03d}"
           if decision=="allow" else
           f"deny_{receipt['data_sha256'][:24]}_{idx:03d}_{cycle}")
    channel="kp_change" if decision=="allow" else "kp_decline"
    # source label is a CLAIM, demoted to unverified by the existing SKIN API.
    result=command(exe,"queue",inbox,key,
                   receipt["effective_recipient_id"],"noaa","spire_1",
                   channel,direction,nonce)
    if not result.startswith("SPOOLED_UNTRUSTED"):
        raise RuntimeError("SKIN did not affirm strictly untrusted proposal")
    return {"stage":"SKIN_RESPONSE_ONLY","decision":decision,
            "observed_kp_change":direction if decision=="allow" else None,
            "expected_index":idx,"inquiry_cycle":cycle,
            "source_sha256":receipt["data_sha256"],
            "recipient":receipt["effective_recipient_id"],
            "nonce":nonce,"core_writes":0,
            "physical_field_authority":False}

def main():
    parser=argparse.ArgumentParser()
    parser.add_argument("--exe",type=Path,required=True)
    parser.add_argument("--world",type=Path,required=True)
    parser.add_argument("--witness",type=Path)
    parser.add_argument("--inbox",type=Path,required=True)
    parser.add_argument("--keyfile",type=Path,required=True)
    parser.add_argument("--decision",choices=("allow","deny"),required=True)
    x=parser.parse_args()
    print(json.dumps(mediate(x.exe,x.world,x.witness,x.inbox,
                            x.keyfile,x.decision),sort_keys=True))

if __name__=="__main__":
    main()
