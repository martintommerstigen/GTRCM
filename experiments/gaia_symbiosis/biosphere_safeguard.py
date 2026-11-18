#!/usr/bin/env python3
"""Biosphere review boundary: present damage, action and inaction distinguished.

A read-only revisable safety review, not a perpetual veto or a universal
conception of Gaia's good. Never grants permission for real actions.
"""
import argparse
import json
from pathlib import Path
from causal_review import assess_counterfactual

def evaluate(proposal):
    result = assess_counterfactual(proposal, proposal.get("prior_claims", []) if isinstance(proposal, dict) else [])
    result["ecological_control_kind"] = "REVISABLE_CAUSAL_REVIEW"
    result["no_human_or_ai_overriding_privilege"] = True
    return result

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--proposal",type=Path,required=True)
    a=p.parse_args()
    r=evaluate(json.loads(a.proposal.read_text(encoding="utf-8")))
    print(json.dumps(r,ensure_ascii=False,indent=2))

if __name__=="__main__":
    main()