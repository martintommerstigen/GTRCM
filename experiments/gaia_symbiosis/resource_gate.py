#!/usr/bin/env python3
"""Conservative read-only research reuse gate. Never auto-blocks investigation.

Matching a recorded question is NOT matching a completed experiment.
All source verification claims are provisional until independently checked.
"""
import argparse,json
from pathlib import Path

SIGNATURE_KEYS=("regime","assumptions","intervention","observable","falsifier")
STATUSES={"NEG","REP","DER","DEM","GEN","OPEN"}
STAGES={"question","attempted","reported","verified"}

def normalized(obj):
    if not isinstance(obj,dict):raise ValueError("experiment must be an object")
    if any(k not in obj or not obj[k] for k in SIGNATURE_KEYS):
        raise ValueError("complete regime/assumptions/intervention/observable/falsifier required")
    return json.dumps({k:obj[k] for k in SIGNATURE_KEYS},sort_keys=True,ensure_ascii=False,separators=(",",":"))

def assess_run(candidate,history):
    if not isinstance(history,list):raise ValueError("history must be an array")
    if (isinstance(candidate,dict) and candidate.get("intent")=="explore" and
            isinstance(candidate.get("open_question"),str) and candidate["open_question"].strip()):
        # Curiosity and play are not expensive run proposals. Do not force a
        # preselected falsifier or answer onto an emerging question.
        return dict(status="OPEN_INQUIRY_NOT_SUBJECT_TO_RUN_GATE",
            open_question=candidate["open_question"],automatically_blocked=False,
            estimated_energy_saved=None,investigation_allowed_to_propose=True,
            approval_to_execute=False,
            warning="No preselected goal, test or outcome required. If a resource-using run is later proposed, review its evidence separately.")
    sig=normalized(candidate)
    reviewed=[];open_questions=[];attempts=[];unknown=[]
    for i,item in enumerate(history):
        if not isinstance(item,dict):raise ValueError("history record must be object")
        if item.get("status") not in STATUSES or not isinstance(item.get("evidence_url"),str) or not item["evidence_url"].strip():
            unknown.append(i);continue
        try: existing=normalized(item)
        except ValueError:
            unknown.append(i);continue
        if existing!=sig:continue
        stage=item.get("evidence_stage")
        if stage not in STAGES:
            unknown.append(i)
            continue
        entry={"source":item["evidence_url"],"status":item["status"],"evidence_stage":stage,
               "source_verified_by_gate":False}
        if item["status"]=="OPEN" or stage=="question":
            open_questions.append(entry)
        elif stage in ("attempted","reported") or item["status"]=="REP":
            attempts.append(entry)
        elif stage=="verified" and item["status"] in {"NEG","DER","DEM","GEN"}:
            reviewed.append(entry)
    if reviewed:
        status="REVIEW_PRIOR_RESULT_CLAIM"
        note="matching source claims verified result; inspect experiment, assumptions, and counterexamples independently"
    elif open_questions:
        status="KNOWN_OPEN_QUESTION"
        note="same question is already recorded, but there is NO proven completed result"
    elif attempts:
        status="REVIEW_PRIOR_ATTEMPT_OR_REPRESENTATION"
        note="previous work exists, but cannot be treated as a verified completed result"
    else:
        status="POSSIBLY_NEW_TEST_NOT_APPROVED"
        note="no documented matching result; check other accessible archives before claiming novelty"
    return dict(status=status,reported_verified_result_claims=reviewed,
        known_open_questions=open_questions,prior_attempts=attempts,
        unverified_history_records=unknown,warning=note,
        automatically_blocked=False,estimated_energy_saved=None,
        investigation_allowed_to_propose=True,
        not_measured=["actual GPU/LLM energy saved","environmental effects","human decisions"])

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--candidate",type=Path,required=True)
    p.add_argument("--history",type=Path,required=True)
    a=p.parse_args()
    result=assess_run(json.loads(a.candidate.read_text()),json.loads(a.history.read_text()))
    print(json.dumps(result,ensure_ascii=False,indent=2))

if __name__=="__main__":main()