#!/usr/bin/env python3
"""R72 genuine RustWorld E2E negative: active dispute probe never becomes truth.

All values intentionally SYNTHETIC. A valid Skin signature is *not* a
physical NOAA attestation. Each CLI invocation replays the persisted Core.
No original source, previously established World, or Core history is edited.
"""
import argparse,json,os,subprocess
from pathlib import Path

def invoke(*args,fail=False):
    p=subprocess.run([str(v) for v in args],capture_output=True,text=True,timeout=25)
    if p.returncode and not fail:raise RuntimeError(str(args)+p.stderr[-700:])
    return p
def experiment(exe,root):
    if root.exists():raise ValueError("refuse to reuse any world")
    root.mkdir(parents=True,mode=0o700)
    world=root/"world";inbox=root/"skin";secret=root/"secret.key"
    invoke(exe,"init-v7",world)
    secret.write_text(os.urandom(32).hex()+"\n");secret.chmod(0o600)
    def state():return json.loads(invoke(exe,"inquiry-status",world).stdout)
    def await_probe(kind):
        for _ in range(20):
            status=state()
            if status["core_inquiry_active"]:
                assert status["r72_probe_type"]==kind,(kind,status["r72_probe_type"])
                return status
            invoke(exe,"step",world)
        raise AssertionError("Core did not issue "+kind)
    lineage=dict(line.split("=",1) for line in invoke(exe,"identity",world).stdout.splitlines() if "=" in line)
    recipient=lineage["RW0_EFFECTIVE_RECIPIENT_ID"]
    t=1_793_001_600-(1_793_001_600%10800)
    snapshots=["0123456789abcdef01234567","fedcba9876543210fedcba98",
               "aaaaaaaaaaaaaaaaaaaaaaaa","bbbbbbbbbbbbbbbbbbbbbbbb"]
    def offer(c,v,epoch,snapshot):
        nonce=f"r71_{snapshot}_{epoch:010d}"
        invoke(exe,"queue",inbox,secret,recipient,"noaa","spire_1",c,v,nonce)
        invoke(exe,"ingest",world,inbox,secret)
        invoke(exe,"step",world)
    def deny(s):
        idx=s["core_expected_kp_index"]
        cycle=s["core_inquiry_opened_cycle"]
        nonce=f"deny_{'0'*24}_{idx:03d}_{cycle}"
        invoke(exe,"queue",inbox,secret,recipient,"unverified","spire_1","kp_decline",0,nonce)
        invoke(exe,"ingest",world,inbox,secret)
        invoke(exe,"step",world)
    try:
        for i in range(8):
            expected="FIRST" if i==0 else "NEXT"
            await_probe(expected)
            offer("kp_level",100+i*10,t+i*10800,snapshots[0])
        audit=await_probe("AUDIT")
        target=t+7*10800
        assert audit["r72_probe_epoch"]==target
        # Different claim for same measured interval: 170 vs 300.
        offer("kp_level",300,target,snapshots[1])
        current=await_probe("DISCRIMINATE")
        assert current["r72_probe_epoch"]==target
        assert current["r72_unresolved"]==1
        # Off-target answer from another timestamp must not enter ledger.
        pre=state()["r71_epochs"]
        offer("kp_level",600,t,snapshots[2])
        assert state()["r71_epochs"]==pre
        assert state()["r72_probe_type"]=="DISCRIMINATE"
        # Skin refusal is not a contradictory measurement or a truth vote.
        deny(state())
        assert state()["r71_epochs"]==8 and state()["r71_contradictions"]==1
        assert state()["r72_probe_denied"]==1
        # A second report matching one alternative cannot erase the other.
        again=await_probe("DISCRIMINATE")
        offer("kp_level",300,target,snapshots[3])
        now=await_probe("NEXT")
        assert now["r72_unresolved"]==1
        assert now["r71_epochs"]==8
        assert now["r72_probe_answered"]>=9
        assert now["r72_abstentions"]>=1
        assert now["external_field"]==0
        assert now["r72_probe_denied"]==1
        assert invoke(exe,"verify",world).stdout.startswith("PASS")
        output={"result":"R72_G7_DISCRIMINATING_INQUIRY_UNRESOLVED_PASS",
             "data":"synthetic_only","unique_intervals":now["r71_epochs"],
             "mutually_incompatible_reports":now["r71_contradictions"],
             "still_disputed":now["r72_unresolved"],
             "discriminating_questions_asked":2,
             "skin_denial_without_false_measurement":True,
             "off_target_source_refused":True,
             "declined":now["r72_probe_denied"],
             "answered":now["r72_probe_answered"],
             "unresolved_decisions":now["r72_abstentions"],
             "next_probe":now["r72_probe_type"],
             "external_field":now["external_field"],
             "journal_event_count":now["event_count"],
             "replay":"PASS"}
        (root/"result.json").write_text(json.dumps(output,indent=2,sort_keys=True)+"\n")
        print(json.dumps(output,sort_keys=True))
    finally:secret.unlink(missing_ok=True)
if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("--exe",required=True,type=Path)
    p.add_argument("--base",required=True,type=Path)
    a=p.parse_args()
    experiment(a.exe,a.base)
