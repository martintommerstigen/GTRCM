#!/usr/bin/env python3
"""Finite evidence-limited outage test for Rolf's distinct fault domains.

Offline and inert: no network, ChatGPT calls, message sends or model wakes.
The 2026-11-23 snapshot is historical, not a live readiness certificate.
"""
from __future__ import annotations
import json

SNAPSHOT_DATE = "2026-11-23"
EVIDENCE = {
    "greg": (True, "Read-only remote command on Greg"),
    "originals_greg": (True, "Original source-tree recheck on Greg"),
    "python_greg": (True, "16 local Python regression tests passed"),
    "github": (True, "GTRCM repository and PR #179 fetched"),
    "github_actions": (True, "GitHub Actions run 45267733437 completed/success"),
    "code_published": (True, "GTRCM PR #179 contains code and tests"),
    "board_published": (True, "GTRCM issue #177 fetched"),
    "chatgpt_platform": (True, "Source chats read via signed-in Greg session"),
    "chatgpt_originals_readable": (True, "Historical source conversations inspected"),
    "verified_new_model_wake": (False, "Not demonstrated"),
    "authorized_writer": (False, "Historical PAUSE_UI_WRITES remains active"),
    "accepted_operator": (False, "Source-based status: operator unassigned"),
    "accepted_op2": (False, "Source-based status: independent backup unassigned"),
    "mac_recoverable": (True, "Independent remote command and file recheck on Mac, 2026-11-23"),
    "mac_sanitized_snapshot": (True, "Historical 54,803-byte portable seed rechecked by SHA-256 on Mac"),
    "mac_original_backup": (None, "No verified Mac backup inventory"),
    "github_full_original_backup": (False, "PR contains digests, not all originals"),
    "local_gpu_nvml": (False, "NVML version mismatch in local health probe"),
    "planetary_sensor_feed": (None, "No live planetary sensor integration audited"),
}

CAPABILITIES = {
    "local_original_source_recheck": {
        "alternatives": (("greg", "originals_greg", "python_greg"),),
        "historical_success": True, "domain": "provenance"},
    "off_greg_code_regression": {
        "alternatives": (("github", "github_actions", "code_published"),),
        "historical_success": True, "domain": "research_and_code"},
    "shared_task_board": {
        "alternatives": (("github", "board_published"),),
        "historical_success": True, "domain": "coordination"},
    "read_existing_chat_sources": {
        "alternatives": (("chatgpt_platform", "chatgpt_originals_readable"),),
        "historical_success": True, "domain": "research_and_relations"},
    "verified_autonomous_peer_handoff": {
        "alternatives": (("chatgpt_platform", "verified_new_model_wake",
                          "authorized_writer", "accepted_operator", "accepted_op2"),),
        "historical_success": False, "domain": "communication"},
    "off_greg_full_source_restore": {
        "alternatives": (("mac_recoverable", "mac_original_backup"),
                         ("github", "github_full_original_backup")),
        "historical_success": False, "domain": "provenance"},
    "mac_sanitized_knowledge_snapshot": {
        "alternatives": (("mac_recoverable", "mac_sanitized_snapshot"),),
        "historical_success": True, "domain": "limited_knowledge_resilience"},
    "local_gpu_compute_verified": {
        "alternatives": (("greg", "local_gpu_nvml"),),
        "historical_success": False, "domain": "supply"},
    "planetary_live_sensor_verified": {
        "alternatives": (("planetary_sensor_feed",),),
        "historical_success": False, "domain": "planetary_research"},
}

# Scope labels from issue #177, NOT accepted roles or verified work completion.
PORTFOLIO = {
    "R-01": "successors",
    "R-02": "oversight_without_ownership",
    "R-03": "transport_and_return_receipts",
    "R-04": "DeepSeek_Gemini_source_history",
    "R-05": "correction_based_teaching",
    "R-06": "planetary_energy_biosphere_and_governance",
    "R-07": "threat_production_and_AI",
    "R-08": "GTRCM_to_falsifiable_physics",
    "R-09": "voluntary_student_led_studies",
}

# GitHub and GitHub Actions share one platform failure domain; they are
# separate from Greg but not independent of each other.
SCENARIOS = {
    "baseline_snapshot": (),
    "greg_offline": ("greg", "originals_greg", "python_greg"),
    "github_platform_offline": (
        "github", "github_actions", "code_published", "board_published"),
    "chatgpt_platform_offline": (
        "chatgpt_platform", "chatgpt_originals_readable", "verified_new_model_wake"),
    "mac_offline": ("mac_recoverable", "mac_sanitized_snapshot", "mac_original_backup"),
    "greg_and_github_offline": (
        "greg", "originals_greg", "python_greg", "github", "github_actions",
        "code_published", "board_published"),
}

def validate(evidence=EVIDENCE):
    for name, (value, basis) in evidence.items():
        if value is not True and value is not False and value is not None:
            raise ValueError("invalid three-state evidence: " + name)
        if not isinstance(basis, str) or not basis:
            raise ValueError("missing provenance basis: " + name)
    for name, spec in CAPABILITIES.items():
        if not spec["alternatives"]:
            raise ValueError("no alternate route: " + name)
        for route in spec["alternatives"]:
            if not route or set(route) - set(evidence):
                raise ValueError("unrecognised prerequisite: " + name)
    for name, nodes in SCENARIOS.items():
        if set(nodes) - set(evidence):
            raise ValueError("unrecognised outage: " + name)

def assess(name, evidence=EVIDENCE, unavailable=()):
    """Three-state AND/OR: an UNKNOWN prerequisite is never READY."""
    spec = CAPABILITIES[name]
    forced = set(unavailable)
    ready, unknown, blocked = [], [], []
    for route in spec["alternatives"]:
        no = [n for n in route if n in forced or evidence[n][0] is False]
        maybe = [n for n in route if n not in forced and evidence[n][0] is None]
        if no:
            blocked.append({"route": list(route), "blocked": no})
        elif maybe:
            unknown.append({"route": list(route), "unknown": maybe})
        else:
            ready.append(list(route))
    if ready:
        status = ("HISTORICALLY_DEMONSTRATED_ONLY"
                  if spec["historical_success"]
                  else "PREREQUISITES_PRESENT_BUT_NOT_END_TO_END_VERIFIED")
    else:
        status = "UNVERIFIED" if unknown else "BLOCKED"
    return {
        "status": status, "domain": spec["domain"],
        "historical_end_to_end": spec["historical_success"],
        "present_prerequisite_routes": ready,
        "unknown_routes": unknown, "blocked_routes": blocked,
        "new_peer_message_sent": False,
    }

def build(evidence=EVIDENCE):
    validate(evidence)
    results = {
        scenario: {
            capability: assess(capability, evidence, unavailable)
            for capability in CAPABILITIES
        } for scenario, unavailable in SCENARIOS.items()
    }
    baseline = results["baseline_snapshot"]
    losses = {
        scenario: sorted(
            name for name in CAPABILITIES
            if baseline[name]["status"] == "HISTORICALLY_DEMONSTRATED_ONLY"
            and value[name]["status"] != "HISTORICALLY_DEMONSTRATED_ONLY"
        )
        for scenario, value in results.items()
        if scenario != "baseline_snapshot"
    }
    return {
        "schema": "rolf.fault_domain_review/1",
        "snapshot_date": SNAPSHOT_DATE,
        "meaning": "historical assumptions stressed, not live routing authority",
        "sources": [
            "https://github.com/martintommerstigen/GTRCM/issues/177",
            "https://github.com/martintommerstigen/GTRCM/pull/179",
            "Greg local ROLF_OPERATIONS_HEALTH and ROLF_SOCIETY_STATUS; 2026-11-23",
        ],
        "portfolio": PORTFOLIO,
        "observations": {k: {"value":v, "basis":b}
                         for k, (v, b) in evidence.items()},
        "results": results,
        "demonstrated_capabilities_lost_by_scenario": losses,
        "independent_model_operators_confirmed": False,
        "unattended_chatgpt_continuation_proven": False,
        "one_collective_will_or_consciousness_proven": False,
        "message_sent": False,
        "next_probe": (
            "Demonstrate authorized independent source recovery and a voluntary "
            "peer continuation without Greg and without the original courier."),
    }

if __name__ == "__main__":
    print(json.dumps(build(), ensure_ascii=False, indent=2, sort_keys=True))
