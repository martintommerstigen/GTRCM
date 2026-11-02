#!/usr/bin/env python3
"""Cold-start, distinct-process audit of Neo/GTRCM's RustWorld sensor bridge.

This is not agent autonomy. A predeclared policy chooses not to repeat a
world action if the independent prior process already left the agent there.
Original RustWorld Commons code is imported without editing its sources.
"""
import argparse,json,sys,hashlib
from pathlib import Path

def main():
    p=argparse.ArgumentParser()
    p.add_argument("--commons",required=True)
    p.add_argument("--previous-result",required=True)
    args=p.parse_args()
    root=Path(args.previous_result).parent
    report=json.loads(Path(args.previous_result).read_text())
    db=root/"world"/"world.sqlite"
    if not db.exists(): raise RuntimeError("persisted world missing")
    sys.path.insert(0,str(Path(args.commons)/"python_reference"))
    from secure_gateway import Journal,Gateway
    from rfp3_codec import parse_rfp3
    key=b"isolated-demo-only-neo-gtrcm-journal-test-key"
    journal=Journal(db,key)
    gateway=Gateway(journal)
    snapshot=gateway.public_snapshot()
    assert snapshot["event_count"]==1
    assert gateway.world.location["neo_sensor_lab"]=="observation_square"
    assert gateway._sessions=={}
    revision=journal.revision
    raw=bytes.fromhex(report["rfp3_packet_hex"])
    original=parse_rfp3(raw)
    altered=(123).to_bytes(16,"little")+raw[16:]
    forged=parse_rfp3(altered)
    assert original.node_id != forged.node_id
    for untrusted in (raw,altered):
        denied=gateway.receive(untrusted)
        assert denied["ok"] is False
    assert journal.revision==revision
    assert gateway.public_snapshot()==snapshot
    # The next action depends on a retained world consequence,
    # not on the old SKIN session or the author's prompt.
    next_step="NO_REPEAT_ENTER" if gateway.world.location["neo_sensor_lab"]=="observation_square" else "WOULD_ENTER"
    assert next_step=="NO_REPEAT_ENTER"
    journal.close()
    result={"status":"PASS","verified_in_new_OS_process":True,
            "prior_observation_sha256":report["noaa"]["dataset_sha256"],
            "world_event_count":snapshot["event_count"],
            "journal_revision":revision,
            "old_skin_sessions_after_restart":0,
            "forged_and_original_RFP3_still_untrusted":True,
            "next_step_from_retained_state":next_step,
            "limit":"No new autonomous learning; host policy reads persistent state"}
    print(json.dumps(result,ensure_ascii=False))
    (root/"coldstart_result.json").write_text(json.dumps(result,indent=2,ensure_ascii=False)+"\n")

if __name__=="__main__":main()
