#!/usr/bin/env python3
"""R36 independent negative controls of the source -> Core G11 proof boundary.

Tests the *successful* real NOAA experiment's frozen raw witness against
tampering; Core deliberately accepts a plausible forged digest string,
so the independent audit MUST reject its mismatch. No user's live world
is modified: all mutated trials use temporary copies / fresh Core worlds.
"""
from pathlib import Path
import argparse
import copy
import json
import shutil
import tempfile
import subprocess
import r36_noaa_core_inquiry as bridge

def refuse(exe,*args):
    p=subprocess.run([str(exe),*map(str,args)],text=True,capture_output=True,timeout=20)
    assert p.returncode!=0,(args,p.stdout)
    return p.stderr

def main():
    ap=argparse.ArgumentParser()
    ap.add_argument("--exe",required=True,type=Path)
    ap.add_argument("--world",required=True,type=Path)
    ap.add_argument("--output",required=True,type=Path)
    args=ap.parse_args()
    assert bridge.audit(args.exe,args.world,args.output)["replay"]=="PASS"
    passed=[]
    with tempfile.TemporaryDirectory(prefix="r36_source_negative_") as td:
        t=Path(td)
        # A mutated raw byte MUST defeat the frozen receipt digest.
        trial=t/"mutated_raw";shutil.copytree(args.output,trial)
        p=trial/"raw_noaa_kp.json"
        b=bytearray(p.read_bytes())
        b[-5]^=1
        p.write_bytes(b)
        try:bridge.audit(args.exe,args.world,trial)
        except AssertionError as exc:
            assert "raw NOAA bytes" in str(exc),exc
            passed.append("tampered_noaa_raw_rejected")
        else:raise AssertionError("raw tampering escaped audit")
        # A forged answer in the audit sidecar MUST be caught against
        # what is actually inside the Core's checked-replay journal.
        trial=t/"forged_report";shutil.copytree(args.output,trial)
        p=trial/"bridge_result.json"
        report=json.loads(p.read_bytes())
        report["accepted_links"][0]["answer"]^=1
        p.write_text(json.dumps(report)+"\n")
        try:bridge.audit(args.exe,args.world,trial)
        except AssertionError as exc:
            assert "Core and outside witness trace differ" in str(exc),exc
            passed.append("forged_sidecar_answer_rejected")
        else:raise AssertionError("sidecar tampering escaped audit")
        # A G11 Core refuses answers unless a question was opened.
        unborn=t/"new_world"
        bridge.invoke(args.exe,"init-v11",unborn)
        bad=refuse(args.exe,"witness-answer",unborn,1,"0"*64,
                   "20261103T150000Z")
        assert "no Core-originated observation request" in bad
        passed.append("unsolicited_core_answer_rejected")
        # But a *plausibly formatted* fake checksum can be submitted to a
        # pending Core request. This is the explicit limit of the claim
        # ledger, NOT a trust breach falsely described as attestation.
        bridge.invoke(args.exe,"step",unborn,1)
        bridge.invoke(args.exe,"witness-answer",unborn,0,
                      "0"*64,"20261103T150000Z")
        log=bridge.invoke(args.exe,"witness-log",unborn)
        assert "sha256="+"0"*64 in log
        assert "PASS event_replay=" in bridge.invoke(args.exe,"verify",unborn)
        passed.append("well_formed_forgery_can_enter_unverified_core_claim_ledger")
        # Old G10 history cannot accept the G11-only event.
        old=t/"old_world"
        bridge.invoke(args.exe,"init-v10",old)
        bridge.invoke(args.exe,"step",old,1)
        refuse(args.exe,"witness-answer",old,0,
               "0"*64,
               "20261103T150000Z")
        passed.append("old_core_policy_wont_accept_G11_claim")
        # An existing witness directory cannot be silently overwritten.
        try:bridge.acquire(args.exe,t/"unused",args.output)
        except FileExistsError:passed.append("immutable_capture_no_overwrite")
        else:raise AssertionError("witness directory unexpectedly overwritten")
    print(json.dumps({"negative_controls_pass":len(passed),"checks":passed,
        "meaning":"Counterfeit but well-formed SHA is NOT authenticated by Core; only independent raw-byte witness comparison can detect the mismatch."},indent=2))
    print("R36 ALL NEGATIVE PROVENANCE CONTROLS PASS")
if __name__=="__main__":main()
