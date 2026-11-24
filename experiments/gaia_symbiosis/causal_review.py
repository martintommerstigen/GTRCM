#!/usr/bin/env python3
"""Counterfactual ecological review — distinguishes current damage, proposed
action's consequences, and the consequences of inaction.

Only structures claims. No source verification, utility function, environmental
prediction, political override, real-world action, or automatic authorization.
"""
from __future__ import annotations
import argparse
import json
from pathlib import Path

SEVERITY = {"none_observed", "low", "moderate", "severe", "unknown"}
IRREVERSIBILITY = {"reversible", "limited", "irreversible", "unknown"}
BASELINE_BOUNDARY = {"within", "exceeded", "unknown"}
BOUNDARY_DELTA = {"improves", "worsens", "unchanged", "unknown"}
HORIZONS = {"current", "short", "medium", "long", "unknown"}
KINDS = {"species", "population", "ecosystem", "habitat", "microbial_community",
         "ecological_community", "soil", "planetary_process", "other_life"}

def hold(status, reason, extra=None):
    result = {"status": status, "reason": reason,
              "execution_authorized": False, "global_good_inferred": False,
              "sources_independently_verified": False,
              "reviewable": True, "external_actions": []}
    if extra:
        result.update(extra)
    return result

def affected_valid(value):
    return (isinstance(value, list) and bool(value)
            and all(isinstance(item, dict)
                    and item.get("type") in KINDS
                    and isinstance(item.get("name"), str)
                    and len(item["name"].strip()) >= 2
                    for item in value))

def stage_valid(stage, *, baseline):
    if not isinstance(stage, dict):
        return False
    if (stage.get("harm_severity") not in SEVERITY
            or stage.get("irreversibility") not in IRREVERSIBILITY
            or stage.get("horizon") not in HORIZONS):
        return False
    if baseline:
        if stage.get("boundary_state") not in BASELINE_BOUNDARY:
            return False
    elif stage.get("boundary_effect") not in BOUNDARY_DELTA:
        return False
    refs = stage.get("source_refs")
    if not (isinstance(refs, list) and refs and all(
            isinstance(r, str) and len(r.strip()) >= 12 for r in refs)):
        return False
    if not affected_valid(stage.get("nonhuman_affected")):
        return False
    if not isinstance(stage.get("description"), str) or not stage["description"].strip():
        return False
    return True

def risk(stage, *, baseline=False):
    if baseline:
        return stage["harm_severity"] == "severe" or stage["boundary_state"] == "exceeded"
    return (stage["harm_severity"] == "severe"
            or stage["irreversibility"] == "irreversible"
            or stage["boundary_effect"] == "worsens")

def uncertain(stage, *, baseline=False):
    return (stage["harm_severity"] == "unknown"
            or stage["irreversibility"] == "unknown"
            or stage["horizon"] == "unknown"
            or (stage["boundary_state"] if baseline else stage["boundary_effect"]) == "unknown")

def assess_counterfactual(proposal, prior_claims=None):
    if not isinstance(proposal, dict) or not isinstance(proposal.get("action"), str) or not proposal["action"].strip():
        raise ValueError("named proposed action required")
    if not isinstance(proposal.get("case_id"), str) or len(proposal["case_id"].strip()) < 8:
        return hold("REVIEW_MISSING_CASE_ID", "A stable case ID is needed for challenge/revision")
    names = ("baseline_ecological_state", "projected_action_delta", "counterfactual_inaction")
    missing = [x for x in names if not stage_valid(proposal.get(x), baseline=x == names[0])]
    if missing:
        return hold("REVIEW_INCOMPLETE_CAUSAL_COMPARISON",
                    "An existing harm must not be mistaken for the consequences of the proposed action",
                    {"invalid_or_missing": missing})
    baseline, action, inaction = (proposal[x] for x in names)
    if not proposal.get("alternatives_considered") or not proposal.get("monitoring_and_stop"):
        return hold("REVIEW_MISSING_ALTERNATIVES_OR_STOP_RULE",
                    "Cannot compare alternatives or revise intervention without a stop plan")
    prior_claims = [] if prior_claims is None else prior_claims
    if not isinstance(prior_claims, list):
        raise ValueError("prior claims must be a list")
    conflicts = []
    additional_source_sets = []
    prior_stage_fields = {
        "baseline_ecological_state": ("harm_severity", "irreversibility", "boundary_state", "horizon"),
        "projected_action_delta": ("harm_severity", "irreversibility", "boundary_effect", "horizon"),
        "counterfactual_inaction": ("harm_severity", "irreversibility", "boundary_effect", "horizon"),
    }
    for i, old in enumerate(prior_claims):
        if not isinstance(old, dict):
            raise ValueError("invalid prior claim")
        if old.get("case_id") != proposal["case_id"] or old.get("action") != proposal["action"]:
            continue
        for stage, fields in prior_stage_fields.items():
            before = old.get(stage)
            after = proposal[stage]
            if not isinstance(before, dict):
                conflicts.append({"prior_index":i,"stage":stage,
                                  "kind":"PRIOR_STAGE_MISSING_REVIEW_REQUIRED",
                                  "not_resolved_by_this_program":True})
                continue
            differences = [f for f in fields if before.get(f) != after.get(f)]
            if differences:
                conflicts.append({"prior_index":i,"stage":stage,
                                  "kind":"CONTRADICTORY_STAGE_CLAIMS",
                                  "changed_fields":differences,
                                  "not_resolved_by_this_program":True})
            if before.get("nonhuman_affected") != after.get("nonhuman_affected"):
                conflicts.append({"prior_index":i,"stage":stage,
                                  "kind":"NONHUMAN_OBSERVATION_COVERAGE_DIFFERENCE",
                                  "not_resolved_by_this_program":True})
            if before.get("source_refs") != after.get("source_refs"):
                additional_source_sets.append({"prior_index":i,"stage":stage,
                    "different_declared_sources":True,"independence_not_verified":True})
    action_risk = risk(action)
    inaction_risk = risk(inaction)
    baseline_harm = risk(baseline, baseline=True)
    action_unknown = uncertain(action)
    inaction_unknown = uncertain(inaction)
    baseline_unknown = uncertain(baseline, baseline=True)
    same_horizon = action["horizon"] == inaction["horizon"]
    if not same_horizon:
        status = "REVIEW_INCOMPARABLE_HORIZONS"
        rationale = "Action and inaction use different time horizons; cannot compare their risks without alignment"
    elif action_risk and inaction_risk:
        status = "REVIEW_COMPETING_SERIOUS_ACTION_AND_INACTION_RISKS"
        rationale = "Both options may be damaging; neither a veto nor action is automatically justified"
    elif action_risk:
        status = "HOLD_PROJECTED_ACTION_RISK_REVIEWABLE"
        rationale = "Proposed action may itself cause serious harm; review source and alternatives"
    elif action_unknown or inaction_unknown or baseline_unknown:
        status = "REVIEW_UNRESOLVED_COUNTERFACTUAL"
        rationale = "Material uncertainty remains, including the possibility of unrecognized harm caused by acting"
    elif inaction_risk:
        status = "REVIEW_COST_OF_INACTION"
        rationale = "Existing damage and/or inaction may be worse; this does not prove the action is beneficial"
    else:
        status = "REVIEW_NO_SEVERE_DELTA_REPORTED"
        rationale = "No severe delta in supplied representation; not independent validation"
    if conflicts:
        # Never erase warnings when contradictory reports exist.
        rationale += "; contradictory source claims require independent, contestable investigation"
    result = hold(status, rationale, {
        "case_id": proposal["case_id"],
        "existing_harm_reported": baseline_harm,
        "projected_action_risk_reported": action_risk,
        "counterfactual_inaction_risk_reported": inaction_risk,
        "reported_unknowns": {x: uncertain(proposal[x], baseline=x == names[0]) for x in names},
        "counterfactuals_share_time_horizon": same_horizon,
        "conflicts": conflicts,
        "different_declared_source_sets": additional_source_sets,
        "risk_source_relation": "self-reported, not independently authenticated",
        "no_action_is_also_an_option_with_consequences": True,
        "actor_rank_not_used": True,
        "positive_future_not_predefined": True,
    })
    return result

def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--proposal", type=Path, required=True)
    ap.add_argument("--prior", type=Path)
    args = ap.parse_args()
    p = json.loads(args.proposal.read_text(encoding="utf-8"))
    prior = json.loads(args.prior.read_text(encoding="utf-8")) if args.prior else []
    print(json.dumps(assess_counterfactual(p,prior), ensure_ascii=False, indent=2))

if __name__ == "__main__":
    main()