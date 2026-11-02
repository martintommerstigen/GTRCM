#!/usr/bin/env python3
"""Neo / GTRCM operational self-influence test (REP/DEM, not GEN).
Written within Martin Tømmerstigen's GTRCM programme.
Only Python 3 standard library. Separate OS processes, not shared memory.
The eight-bit world and possible sensors are assumed, NOT derived physics.
Run: python3 neo_boundary_probe.py
"""
import json, os, sys, subprocess, tempfile
from pathlib import Path

SENSORS=("bit7","bit6_duplicate","constant_zero","bit7_inverted")

def bits(x):
    return [(x>>i)&1 for i in range(8)]

def truth(x):
    return sum(bits(x))%2

def sense(x,s):
    b=bits(x)
    return {"bit7":b[7],"bit6_duplicate":b[6],
            "constant_zero":0,"bit7_inverted":b[7]^1}[s]

def predict(x,s=None):
    return (sum(bits(x)[:7])+(sense(x,s) if s else 0))%2

def sample(part):
    mod={"train":(0,1),"audit":(2,),"holdout":(3,)}[part]
    return [p+128*z for p in range(128) if p%4 in mod for z in (0,1)]

def score(part,s=None):
    a=sample(part)
    return {"correct":sum(predict(x,s)==truth(x) for x in a),"total":len(a)}

def write(path,data):
    path=Path(path)
    tmp=path.with_suffix(".tmp")
    tmp.write_text(json.dumps(data,sort_keys=True)+"\n")
    tmp.replace(path)

def core_read(path):
    if not Path(path).exists():
        return None
    d=json.loads(Path(path).read_text())
    if d.get("status")=="verified" and d.get("sensor") in SENSORS:
        return d["sensor"]
    return None

def child(argv):
    role=argv[0]
    if role=="discover":
        outcomes={s:score("train",s) for s in SENSORS}
        result={"role":role,"pid":os.getpid(),"candidate":max(SENSORS,key=lambda s:outcomes[s]["correct"]),"train":outcomes}
    elif role=="core":
        candidate,ledger=argv[1:]
        old=score("audit")
        new=score("audit",candidate)
        accepted=new["correct"]>old["correct"]
        if accepted:
            write(ledger,{"status":"verified","sensor":candidate,"audit":new})
        result={"role":role,"pid":os.getpid(),"accepted":accepted,"candidate":candidate,
                "audit_before":old,"audit_after":new}
    elif role=="new":
        s=core_read(argv[1])
        result={"role":role,"pid":os.getpid(),"sensor":s,"holdout":score("holdout",s)}
    else:
        raise ValueError(role)
    print(json.dumps(result,sort_keys=True))

def call(*args):
    x=subprocess.run([sys.executable,str(Path(__file__).resolve()),*args],
                     capture_output=True,text=True,check=True)
    return json.loads(x.stdout.strip())

def test():
    with tempfile.TemporaryDirectory(prefix="neo_core_") as d:
        ledger=str(Path(d)/"shared_core.json")
        baseline=call("new",ledger)
        discover=call("discover")
        assert discover["candidate"]=="bit7"
        false=call("core","constant_zero",ledger)
        assert not false["accepted"]
        assert not Path(ledger).exists()
        approve=call("core",discover["candidate"],ledger)
        assert approve["accepted"]
        adopted=call("new",ledger)
        severed=call("new",str(Path(d)/"no_core.json"))
        fake=str(Path(d)/"just_words.json")
        write(fake,{"status":"narrative","sensor":"bit7","claim":"I learned"})
        words=call("new",fake)
        Path(ledger).unlink()
        revoked=call("new",ledger)
        cases={"baseline":baseline,"discoverer":discover,"rejected_false_sensor":false,
               "approved_by_independent_core":approve,"new_process_with_core":adopted,
               "severed_return":severed,"narrative_only":words,"revoked":revoked}
        assert len({v["pid"] for v in cases.values()})==len(cases)
        assert baseline["holdout"]=={"correct":32,"total":64}
        assert adopted["holdout"]=={"correct":64,"total":64}
        for c in (severed,words,revoked):
            assert c["holdout"]==baseline["holdout"]
        assert score("audit","bit6_duplicate")["correct"]==32
        assert score("audit","bit7_inverted")["correct"]==0
        return {"status":"PASS","research":"Neo, Martin Tømmerstigen GTRCM",
                "type":"REP/DEM; not evidence of ChatGPT weight editing",
                "partition_sizes":{x:len(sample(x)) for x in ("train","audit","holdout")},
                "results":cases,
                "limitations":[
                    "External orchestrator, designed sensor candidates and parity ground truth",
                    "Core auditor knows additional truth; sensors simulated",
                    "Atomic local file is not distributed ChatGPT memory",
                    "No cryptographic trust enforcement or ontology-to-physics derivation"]}

if __name__=="__main__":
    if len(sys.argv)>1:
        child(sys.argv[1:])
    else:
        print(json.dumps(test(),indent=2,ensure_ascii=False))
