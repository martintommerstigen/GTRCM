#!/usr/bin/env python3
"""R35 black-box replay/holdout check for the GTRCM RustWorld G10 executable.
The hidden synthetic response law is only in this external test driver.
No claim of physically authenticated sensation or generated physics.
"""
from pathlib import Path
import subprocess, tempfile, re, json, os

BASE=Path(__file__).resolve().parents[1]
BIN=Path(os.environ.get("RW0_BIN", str(BASE/"target/debug/rustworld_zero")))
def command(*args,success=True):
    x=subprocess.run([str(BIN),*[str(i) for i in args]],
        capture_output=True,text=True,timeout=20)
    if success and x.returncode:raise AssertionError((args,x.stderr))
    if not success and not x.returncode:raise AssertionError(("expected refusal",args))
    return x.stdout if success else x.stderr

def response(model,probe):
    return (model&1)^sum([((model>>(i+1))&1)&((probe>>i)&1) for i in range(3)])%2

def status(home):
    s=command("active-status",home)
    fields={k:int(re.search(r"\b"+k+r"=(\d+)\b",s).group(1))
        for k in ("live","answers","permissions","denials","min_mismatches")}
    m=re.search(r"pending=Some\((Permission|Observation) \{ seq: (\d+), probe: (\d+) \}\)",s)
    fields["pending"]=None if m is None else (m.group(1),int(m.group(2)),int(m.group(3)))
    return fields

def predict(home,probe):
    txt=command("active-predict",home,probe)
    m=re.search(r"outcome=(Some\((\d)\)|None)",txt)
    assert m,txt
    return None if m.group(2) is None else int(m.group(2))

def trial(root,model,variant="affine"):
    home=root/f"{variant}_{model:02d}"
    command("init-v10",home)
    heldout=False
    observed=set()
    for i in range(24):
        command("step",home,1)
        st=status(home)
        if st["pending"] is None:break
        kind,seq,p=st["pending"]
        if kind=="Permission":
            command("active-permit",home,"deny" if variant=="denied" else "allow")
        else:
            y=response(model,p)
            if variant=="nonlinear":y^=int(bool((p&1) and (p&2)))
            command("active-answer",home,y)
            observed.add(p)
        after=status(home)
        if after["answers"]==4 and not heldout and variant!="denied":
            heldout=True
            unseen=set(range(8))-observed
            assert len(unseen)==4
            if variant=="affine":
                assert all(predict(home,p)==response(model,p) for p in unseen)
            else:
                assert any(predict(home,p)!=(response(model,p)^int(bool((p&1) and (p&2))))
                           for p in unseen)
    st=status(home)
    assert st["pending"] is None
    assert "PASS event_replay=" in command("verify",home)
    if variant=="affine":
        assert heldout and st["answers"]==8 and st["permissions"]==6
        assert st["live"]==1 and st["min_mismatches"]==0
    elif variant=="nonlinear":
        assert heldout and st["answers"]==8 and st["min_mismatches"]>0
    else:
        assert st["answers"]==2 and st["denials"]==6 and st["live"]==4
    return {"variant":variant,"model":model,"answers":st["answers"],
            "permissions":st["permissions"],"denials":st["denials"],
            "live":st["live"],"minimum_model_errors":st["min_mismatches"],
            "journal_replay":"PASS"}

def main():
    assert BIN.exists(),f"Build RustWorld binary first: {BIN}"
    with tempfile.TemporaryDirectory(prefix="r35_core_journal_e2e_") as directory:
        root=Path(directory)
        results=[trial(root,i) for i in range(16)]
        results.append(trial(root,13,"nonlinear"))
        results.append(trial(root,13,"denied"))
    print(json.dumps({"worlds":len(results),"affine_fresh_holdout_successes":16,
        "nonlinear_prior_disconfirmed":True,"denials_preserve_ambiguity":True,
        "all_18_worlds_replay":"PASS","results":results},indent=2))
    print("R35 ALL 18 INDEPENDENT JOURNALED WORLDS PASS")
if __name__=="__main__":main()
