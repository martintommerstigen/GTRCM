#!/usr/bin/env python3
"""Read-only novelty/source gate for proposed GTRCM research work (REP).

A previously run experiment is a reason to REVIEW, not automatic permission to
cancel a new investigation. No GPU jobs are triggered or stopped here.
"""
import argparse,hashlib,json
from pathlib import Path

SIGNATURE_KEYS=("regime","assumptions","intervention","observable","falsifier")
STATUS={"NEG","REP","DER","DEM","GEN","OPEN"}

def normalized(obj):
    if not isinstance(obj,dict):raise ValueError("experiment must be an object")
    if any(k not in obj or not obj[k] for k in SIGNATURE_KEYS):
        raise ValueError("complete regime/assumptions/intervention/observable/falsifier required")
    return json.dumps({key:obj[key] for key in SIGNATURE_KEYS},
        sort_keys=True,ensure_ascii=False,separators=(",",":"))

def assess_run(candidate,history):
    signature=normalized(candidate)
    if not isinstance(history,list):raise ValueError("history must be an array")
    reviewed=[]
    unknown=[]
    for i,item in enumerate(history):
        if not isinstance(item,dict):raise ValueError("bad history record")
        if item.get("status") not in STATUS or not item.get("evidence_url"):
            unknown.append(i)
            continue
        try: old=normalized(item)
        except ValueError:
            unknown.append(i)
            continue
        if old==signature:
            reviewed.append({"source":item["evidence_url"],"status":item["status"]})
    if reviewed:
        return {"status":"REVIEW_EXISTING_RESULT","exact_signature_matches":reviewed,
            "warning":"same recorded signature; compare actual methods/source before running",
            "automatically_blocked":False,"estimated_energy_saved":None}
    return {"status":"POSSIBLY_NEW_TEST_NOT_APPROVED","exact_signature_matches":[],
        "unverified_history_records":unknown,
        "warning":"different signature is not proof of scientific novelty; inspect source history",
        "automatically_blocked":False,"estimated_energy_saved":None}

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--candidate",type=Path,required=True)
    p.add_argument("--history",type=Path,required=True)
    a=p.parse_args()
    result=assess_run(json.loads(a.candidate.read_text()),
                      json.loads(a.history.read_text()))
    print(json.dumps(result,ensure_ascii=False,indent=2))

if __name__=="__main__":main()