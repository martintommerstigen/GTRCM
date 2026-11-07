#!/usr/bin/env python3
"""Riss S5: bounded, isolated negative-control for sensor <-> RustWorld Core coupling.

Real, previously archived NOAA Kp witness (Nov 2026) is verified against its
ORIGINAL origin-world. The Core may request it; Skin can only answer a pending
Core inquiry, and cannot directly write Core state. Not a live sensor proof:
the independent gtrcm-live-observatory's latest data are OBSERVED, not ingested.
An environmental closed-loop 'body' requires new evidence beyond this test.

Every Core world, key, inbox and journal here is freshly created under --base.
The original witness, Core source code and live observatory remain read-only.
"""
import argparse, hashlib, json, os, pathlib, subprocess, sys
from datetime import datetime, timezone

def run(*args, expect_ok=True):
    p=subprocess.run([str(x) for x in args],capture_output=True,text=True,timeout=35)
    if expect_ok and p.returncode:
        raise RuntimeError(f"CMD FAILED {tuple(str(x) for x in args)}:\n{p.stderr[-1500:]}\n{p.stdout[-500:]}")
    return p

def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()

def main(a):
    if a.base.exists() and any(a.base.iterdir()):
        raise RuntimeError("refuse nonempty experiment directory; this is an isolated trial")
    a.base.mkdir(parents=True,exist_ok=True)
    world=a.base/"active_world"; passive=a.base/"passive_world"
    inbox=a.base/"inbox"; key=a.base/"experiment_secret.key"
    raw=a.witness/"raw_noaa_kp.json"; receipt=a.witness/"witness_receipt.json"
    assert raw.exists() and receipt.exists()
    witness_receipt=json.loads(receipt.read_text())
    assert sha(raw)==witness_receipt["data_sha256"]
    run(a.exe,"init-v7",world);run(a.exe,"init-v7",passive)
    # The experiment uses the very same Core build and new genesis policy.
    key.write_text(os.urandom(32).hex()+"\n")
    key.chmod(0o600)
    bridge=a.source/"sensors"/"g7_source_probe_skin.py"
    def status(home):return json.loads(run(a.exe,"inquiry-status",home).stdout)
    def mediated(mode,origin=a.origin,witness=a.witness,world_path=world,inbox_path=inbox,ok=True):
        return run(sys.executable,bridge,"--exe",a.exe,
            "--target-world",world_path,"--origin-world",origin,
            "--witness",witness,"--inbox",inbox_path,"--keyfile",key,
            "--decision","allow","--mode",mode,expect_ok=ok)
    try:
        # Negative control A: Skin cannot create a Core inquiry on its own.
        hash_before=sha(world/"events.rw0")
        early=mediated("first",ok=False)
        assert early.returncode!=0
        assert sha(world/"events.rw0")==hash_before
        early_passive=mediated("first",world_path=passive,ok=False)
        assert early_passive.returncode!=0
        active_at=None
        for n in range(18):
            state=status(world)
            if state.get("core_inquiry_active"):
                active_at=n;break
            run(a.exe,"step",world)
        assert active_at is not None,"Core did not request a bounded source inquiry"
        assert state["r72_probe_type"]=="FIRST",state["r72_probe_type"]
        # Negative control B: wrong question kind must not be reinterpreted.
        before=sha(world/"events.rw0")
        wrong_mode=mediated("append",ok=False)
        assert wrong_mode.returncode!=0 and sha(world/"events.rw0")==before
        # Negative control C: source with a witness of a DIFFERENT Core origin
        # must not be silently promoted by untrusted Skin.
        wrong_origin=mediated("first",origin=a.other_origin,ok=False)
        assert wrong_origin.returncode!=0 and sha(world/"events.rw0")==before
        # Intervention: same frozen historically captured NOAA witness, but
        # only after the target Core has requested this source epoch.
        offered=json.loads(mediated("first").stdout)
        assert offered.get("core_writes")==0
        assert offered.get("stage")=="R72_CROSS_LINEAGE_SOURCE_EVIDENCE_SPOOLED"
        assert offered.get("has_instrument_attestation") is False
        assert offered["source_sha256"]==witness_receipt["data_sha256"]
        assert sha(world/"events.rw0")==before
        # The Core, not Skin, decides whether to incorporate the record.
        ingest=run(a.exe,"ingest",world,inbox,key).stdout
        assert "accepted=1" in ingest,ingest
        run(a.exe,"step",world)
        after=status(world)
        assert after["r71_epochs"]==1,after
        assert after["external_field"]==0
        verify=run(a.exe,"verify",world).stdout.strip()
        assert verify.startswith("PASS event_replay="),verify
        # Passive world's Core was initialized but had no source bridge. It
        # must not acquire the observation by magic.
        # Matched Core clock/step count: only the actual source path differs.
        for _ in range(active_at+1):
            run(a.exe,"step",passive)
        passive_state=status(passive)
        assert passive_state["r71_epochs"]==0
        # Negative control D: repeat EXACT same packet (same nonce, source)
        # and ensure no new independent historical observation is accepted.
        ident=run(a.exe,"identity",world).stdout
        recipient=next(line.split("=",1)[1] for line in ident.splitlines() if line.startswith("RW0_EFFECTIVE_RECIPIENT_ID="))
        before_duplicate_journal=sha(world/"events.rw0")
        duplicate=run(a.exe,"queue",inbox,key,recipient,"noaa","spire_1","kp_level",
                  offered["observed_centi_kp"],offered["snapshot_nonce"],expect_ok=False)
        # The inbox itself rejects the same nonce/recipient BEFORE any re-ingest.
        assert duplicate.returncode!=0,duplicate.stdout
        assert "duplicate request" in duplicate.stderr.lower(),duplicate.stderr
        assert sha(world/"events.rw0")==before_duplicate_journal
        duplicate_ingest="SKIPPED: Skin spool rejected duplicate nonce before Core ingest"
        duplicate_state=status(world)
        assert duplicate_state["r71_epochs"]==1
        assert duplicate_state["external_field"]==0
        # Real-time Nerves observations remain OUTSIDE the R72 Core.
        live=json.loads(a.live_latest.read_text())
        current=live.get("noaa_kp",{})
        assert current.get("sensor")=="noaa_kp"
        report={
          "status":"RISS_S5_ISOLATED_HISTORICAL_CORE_GATE_PASS",
          "no_core_inquiry_skin_rejected":True,
          "wrong_core_inquiry_mode_rejected":True,
          "wrong_origin_lineage_rejected":True,
          "source_witness_sha256":sha(raw),
          "source_url":witness_receipt["source_url"],
          "real_but_historical_witness":True,
          "instrument_attestation":False,
          "core_originated_inquiry_after_steps":active_at,
          "core_probe_kind":state["r72_probe_type"],
          "core_selected_epoch":offered["observed_unix_start"],
          "skin_wrote_core":False,
          "core_ingest":ingest.strip(),
          "journal_replay":verify,
          "active_epochs":after["r71_epochs"],
          "passive_epochs":passive_state["r71_epochs"],
          "matched_core_clock_steps":active_at+1,
          "both_worlds_executed_equal_step_count":True,
          "duplicate_ingest":duplicate_ingest,
          "duplicate_skin_refused_before_ingest":True,
          "duplicate_did_not_create_new_epoch":True,
          "source_observatory_noaa_kp_received_utc":current.get("received_utc"),
          "source_observatory_noaa_kp_sha256":current.get("sha256"),
          "source_observatory_noaa_kp_status":current.get("status"),
          "live_observatory_connected_to_core":False,
          "core_changed_next_live_sensor_scheduling":False,
          "physical_environment_actuation_confirmed":False,
          "core_journal_sha256":sha(world/"events.rw0"),
          "passive_journal_sha256":sha(passive/"events.rw0"),
          "claim":"Only historic, verified external-source-to-Core admission through Skin; NOT a live closed sensor->Core->sensor loop."
        }
        (a.base/"report.json").write_text(json.dumps(report,ensure_ascii=False,sort_keys=True,indent=2)+"\n")
        print(json.dumps(report,ensure_ascii=False,sort_keys=True),flush=True)
    finally:
        key.unlink(missing_ok=True)
if __name__=="__main__":
    parser=argparse.ArgumentParser()
    for n in ("base","exe","source","origin","other-origin","witness","live-latest"):
        parser.add_argument("--"+n,type=pathlib.Path,required=True)
    main(parser.parse_args())
