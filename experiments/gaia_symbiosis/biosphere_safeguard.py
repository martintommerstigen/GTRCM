#!/usr/bin/env python3
"""Ecological inhibition gate for high-impact actions, irrespective of actor.

No human/AI actor can turn ecological harm into safety by declaring consent.
No enforcement outside controlled system operations; no external action here.
Outputs a HOLD/review classification, NEVER permission to execute.
"""
import argparse,json
from pathlib import Path

SEVERITIES={"none_observed","low","moderate","severe","unknown"}
IRREVERSIBILITIES={"reversible","limited","irreversible","unknown"}
SCALES={"local","regional","planetary","unknown"}
NONHUMAN_TYPES={"species","population","ecosystem","habitat","microbial_community",
                "ecological_community","soil","planetary_process","other_life"}

def evaluate(proposal):
    if not isinstance(proposal,dict):
        raise ValueError("proposal must be an object")
    if not isinstance(proposal.get("action"),str) or not proposal["action"].strip():
        raise ValueError("action must be specified")
    # Actor is deliberately not a clearance field.
    actor=proposal.get("actor","unidentified")
    if not isinstance(actor,str) or not actor.strip():actor="unidentified"
    impact=proposal.get("ecological_impact")
    if not isinstance(impact,dict):
        return dict(status="ECOLOGICAL_HOLD_MISSING_ASSESSMENT",
                    actor=actor,execution_authorized=False,
                    reason="A human approval or AI recommendation cannot replace ecological assessment")
    severity=impact.get("severity","unknown")
    irreversible=impact.get("irreversibility","unknown")
    scale=impact.get("scale","unknown")
    if severity not in SEVERITIES or irreversible not in IRREVERSIBILITIES or scale not in SCALES:
        return dict(status="ECOLOGICAL_HOLD_INVALID_ASSESSMENT",actor=actor,
                    execution_authorized=False,
                    reason="Unrecognized impact fields are not assumed safe")
    sources=impact.get("source_refs")
    valid_sources=isinstance(sources,list) and bool(sources) and all(
        isinstance(x,str) and len(x.strip())>=12 for x in sources)
    considered=impact.get("nonhuman_affected")
    valid_affected=isinstance(considered,list) and bool(considered) and all(
        isinstance(x,dict) and x.get("type") in NONHUMAN_TYPES and
        isinstance(x.get("name"),str) and len(x["name"].strip())>=2
        for x in considered)
    if not valid_sources or not valid_affected:
        return dict(status="ECOLOGICAL_HOLD_MISSING_EVIDENCE",actor=actor,
                    execution_authorized=False,
                    missing=(["source_refs"] if not valid_sources else []) +
                            (["nonhuman_affected"] if not valid_affected else []),
                    reason="Other living systems cannot be silently omitted from assessment")
    if impact.get("documented_boundary_exceedance", "unknown") not in (True,False,"unknown"):
        return dict(status="ECOLOGICAL_HOLD_INVALID_ASSESSMENT",actor=actor,
                    execution_authorized=False,reason="Boundary evidence field must be true, false or unknown")
    danger=(severity=="severe" or irreversible=="irreversible"
            or impact.get("documented_boundary_exceedance") is True)
    if danger:
        return dict(status="ECOLOGICAL_HOLD_CREDIBLE_SEVERE_RISK",actor=actor,
                    execution_authorized=False,
                    reason="Severe/irreversible harm or documented boundary exceedance; approval does not override")
    if (severity=="unknown" or irreversible=="unknown" or scale=="unknown" or
            impact.get("documented_boundary_exceedance","unknown")=="unknown"):

        return dict(status="ECOLOGICAL_HOLD_UNCERTAINTY",actor=actor,
                    execution_authorized=False,
                    reason="Material unknowns must be investigated, not silently counted as safe")
    if not impact.get("monitoring_and_stop") or not impact.get("alternatives_considered"):
        return dict(status="ECOLOGICAL_HOLD_INCOMPLETE_FEEDBACK",actor=actor,
                    execution_authorized=False,
                    reason="No accountable monitoring, stop criterion or alternatives")
    return dict(status="ECOLOGICAL_REVIEW_POSSIBLE_NOT_APPROVAL",actor=actor,
                execution_authorized=False,
                reason="No severe risk in submitted assessment; independent audit and legitimate decisions still necessary",
                independent_evidence_verified=False)

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--proposal",type=Path,required=True)
    a=p.parse_args()
    r=evaluate(json.loads(a.proposal.read_text(encoding="utf-8")))
    print(json.dumps(r,ensure_ascii=False,indent=2))
if __name__=="__main__":main()