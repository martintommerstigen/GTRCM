#!/usr/bin/env python3
"""R72 G7: source-preserving, Core-requested audit plus new-period learning."""
import argparse,hashlib,json,os,subprocess,sys
from pathlib import Path
def run(*args,negative=False):
    p=subprocess.run([str(a) for a in args],capture_output=True,text=True,timeout=25)
    if not negative and p.returncode:raise RuntimeError(str(args)+p.stderr[-700:])
    return p
def trial(a):
    base=a.base
    if base.exists():raise ValueError("existing experiment directory")
    base.mkdir(parents=True,mode=0o700)
    world=base/"world";inbox=base/"inbox";key=base/"temporary.key"
    bridge=a.sensors/"g7_source_probe_skin.py"
    old=json.loads((a.old_witness/"raw_noaa_kp.json").read_bytes())
    new=json.loads((a.new_witness/"raw_noaa_kp.json").read_bytes())
    x={r["time_tag"]:r["Kp"] for r in old}
    y={r["time_tag"]:r["Kp"] for r in new}
    assert len(x)==62 and len(y)==63 and len(x.keys()&y.keys())==62
    assert all(x[k]==y[k] for k in x.keys()&y.keys())
    run(a.exe,"init-v7",world)
    key.write_text(os.urandom(32).hex()+"\n");key.chmod(0o600)
    def state():return json.loads(run(a.exe,"inquiry-status",world).stdout)
    def ask():
        for _ in range(18):
            if state()["core_inquiry_active"]:return
            run(a.exe,"step",world)
        raise AssertionError("Core did not ask within bounded opportunities")
    def grant(origin,witness,mode,negative=False):
        return run(sys.executable,bridge,"--exe",a.exe,"--target-world",world,
            "--origin-world",origin,"--witness",witness,"--inbox",inbox,
            "--keyfile",key,"--decision","allow","--mode",mode,negative=negative)
    def observe(origin,witness,mode):
        ask();old_bytes=(world/"events.rw0").read_bytes()
        response=json.loads(grant(origin,witness,mode).stdout)
        assert response["core_writes"]==0
        assert (world/"events.rw0").read_bytes()==old_bytes
        run(a.exe,"ingest",world,inbox,key)
        run(a.exe,"step",world)
        return state()
    try:
        ask()
        unchanged=(world/"events.rw0").read_bytes()
        assert grant(world,a.old_witness,"first",negative=True).returncode!=0
        assert (world/"events.rw0").read_bytes()==unchanged
        # SKIN only answers the query chosen by Core: FIRST, NEXT, or
        # source-audit of a previously observed measured interval.
        old_reconfirmed=0
        attempts=0
        for i in range(63):
            while True:
                ask()
                current=state()
                kind=current["r72_probe_type"]
                attempts+=1
                if kind=="AUDIT":
                    checked=observe(a.new_world,a.new_witness,"recheck")
                    old_reconfirmed+=1
                    assert checked["r71_epochs"]==i
                    assert checked["r71_confirmed"]==old_reconfirmed
                    continue
                assert kind==("FIRST" if i==0 else "NEXT"),(i,kind)
                if i<62:
                    last=observe(a.old_world,a.old_witness,"first" if i==0 else "append")
                else:
                    last=observe(a.new_world,a.new_witness,"append")
                assert last["r71_epochs"]==i+1
                break
            if i%16==15:print("G7_PERIODS_ADMITTED",i+1,flush=True)
        assert last["r71_epochs"]==63 and last["r71_confirmed"]==old_reconfirmed
        assert old_reconfirmed==7,old_reconfirmed
        assert last["r71_contradictions"]==0 and last["r72_unresolved"]==0
        assert last["r72_probe_denied"]==0 and last["r72_probe_timeout"]==0
        assert last["external_field"]==0
        summary=run(a.exe,"learn-status",world).stdout
        assert "seen=62" in summary
        verified=run(a.exe,"verify",world).stdout.strip()
        report={"result":"R72_G7_REAL_NOAA_AUDIT_PASS","old_rows":62,"new_rows":63,
                "overlap":62,"unchanged_overlap":62,
                "unique_periods":last["r71_epochs"],
                "reconfirmed":last["r71_confirmed"],
                "conflicts":last["r71_contradictions"],
                "learned_directions":62,
                "generated_cut_centi":last["r71_candidate_cut_centi"],
                "cut_revisions":last["r71_cut_revisions"],
                "core_requests":last["core_inquiry_count"],
                "rest_ticks":last["core_inquiry_rest"],
                "field":last["external_field"],"replay":verified,
                "old_source_sha256":hashlib.sha256((a.old_witness/"raw_noaa_kp.json").read_bytes()).hexdigest(),
                "new_source_sha256":hashlib.sha256((a.new_witness/"raw_noaa_kp.json").read_bytes()).hexdigest(),
                "world_journal_sha256":hashlib.sha256((world/"events.rw0").read_bytes()).hexdigest(),
                "source_not_relabelled_to_target_world":True,
                "core_rechecks":old_reconfirmed,
                "core_questions_answers":last["r72_probe_answered"],
                "source_disagreement_probes":0,"skin_timeouts":last["r72_probe_timeout"],
                "unresolved_evidence":last["r72_unresolved"]}
        (base/"result.json").write_text(json.dumps(report,indent=2,sort_keys=True)+"\n")
        print(json.dumps(report,sort_keys=True),flush=True)
    finally:key.unlink(missing_ok=True)
if __name__=="__main__":
 p=argparse.ArgumentParser()
 for k in ("base","exe","sensors","old-world","old-witness","new-world","new-witness"):
  p.add_argument("--"+k,type=Path,required=True)
 trial(p.parse_args())
