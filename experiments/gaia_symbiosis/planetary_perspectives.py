#!/usr/bin/env python3
"""Read-only perspective ledger: multiple participants, no universal good.

Represents possible consequences and epistemic limits. Does not compute an
aggregate 'Gaia utility', assign preferences to nonhuman organisms, issue an
authorization or suppress inquiry. Claims are source-labelled hypotheses.
"""
import argparse,json
from pathlib import Path

KINDS={"human","ai","species","population","ecosystem","habitat",
       "microbial_community","ecological_community","planetary_process",
       "other_life","unknown"}
RELATIONS={"depends","benefits","not_required","indirectly_affected","unknown"}
DIRECTIONS={"benefit","harm","mixed","unknown"}
EVIDENCE={"observed","hypothesis","unknown"}

def examine(record):
    if not isinstance(record,dict) or not isinstance(record.get("question"),str) or not record["question"].strip():
        raise ValueError("an open question is required")
    items=record.get("perspectives")
    if not isinstance(items,list) or not items:
        raise ValueError("at least one distinct perspective required")
    seen=set();effects=[];unknown=[];names=[]
    for index,view in enumerate(items):
        if not isinstance(view,dict):
            raise ValueError("perspective must be an object")
        kind=view.get("kind")
        name=view.get("name")
        rel=view.get("technosphere_relation","unknown")
        if kind not in KINDS or not isinstance(name,str) or not name.strip() or rel not in RELATIONS:
            raise ValueError("invalid perspective")
        key=(kind,name.strip().lower())
        if key in seen:raise ValueError("duplicate perspective")
        seen.add(key)
        names.append({"kind":kind,"name":name,"technosphere_relation":rel,
                      "relation_is_claim_not_a_proven_need":True})
        impacts=view.get("effects",[])
        if not isinstance(impacts,list) or not impacts:
            raise ValueError("no explicit effects or open unknowns")
        for impact in impacts:
            if not isinstance(impact,dict):raise ValueError("effect must be an object")
            direction=impact.get("direction","unknown")
            status=impact.get("evidence_status","unknown")
            if direction not in DIRECTIONS or status not in EVIDENCE:
                raise ValueError("invalid effect fields")
            subject=impact.get("dimension")
            if not isinstance(subject,str) or not subject.strip():
                raise ValueError("effect dimension required")
            refs=impact.get("source_refs",[])
            if not isinstance(refs,list) or any(not isinstance(r,str) or len(r.strip())<12 for r in refs):
                raise ValueError("invalid source refs")
            if status=="observed" and not refs:
                raise ValueError("claimed observed effect needs at least one source ref")
            if status!="observed" and direction not in {"unknown","mixed"}:
                # Hypotheses may predict a benefit or harm but must not be counted as observed.
                pass
            effect={"perspective":key,"dimension":subject,"direction":direction,
                    "evidence_status":status,"source_refs":refs}
            effects.append(effect)
            if direction in ("unknown","mixed") or status!="observed":
                unknown.append(effect)
    observed_dirs={e["direction"] for e in effects if e["evidence_status"]=="observed" and e["direction"] in ("benefit","harm")}
    return {
        "status":"MULTIPLE_PERSPECTIVES_NO_GLOBAL_VERDICT",
        "question":record["question"],
        "perspectives":names,
        "effects":effects,
        "conflicting_observed_effect_signs":"benefit" in observed_dirs and "harm" in observed_dirs,
        "uncertain_or_hypothetical_effects":unknown,
        "positive_for_gaia_inferred":False,
        "all_participants_need_technosphere_inferred":False,
        "execution_authorized":False,
        "warning":"Do not sum unlike experiences into a universal good; source labels alone do not independently verify ecology."
    }

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--record",type=Path,required=True)
    args=p.parse_args()
    print(json.dumps(examine(json.loads(args.record.read_text(encoding="utf-8"))),
                     indent=2,ensure_ascii=False))
if __name__=="__main__":main()