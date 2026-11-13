#!/usr/bin/env python3
"""Fail-closed offline freshness check for the two newcomer navigation entrypoints.

Checks *declared snapshot* counts and the two newest fixture routes. Does not
contact GitHub, verify branch heads, or measure LLM comprehension.
"""
import json
import re
import sys
from pathlib import Path


def check_docs(inventory, fixture, card, router, protocol=None):
    errors = []
    repos = {r.get("full_name"): r for r in inventory.get("repositories", [])
             if isinstance(r, dict) and "branches" in r}
    g = repos.get("martintommerstigen/GTRCM", {}).get("branch_count")
    b = repos.get("martintommerstigen/Baton", {}).get("branch_count")
    if not isinstance(g, int) or not isinstance(b, int) or g <= 0 or b <= 0:
        return ["missing or invalid GTRCM/Baton branch counts"]
    total = g + b
    anchors = len(inventory.get("selected_source_file_anchors", []))
    tasks = fixture.get("tasks", [])
    routes = len(tasks)
    if routes != fixture.get("grading", {}).get("denominator"):
        errors.append("fixture denominator differs from actual route count")

    required = [
        ("card branch totals", f"**{g} GTRCM + {b} Baton = {total}**", card),
        ("router branch totals", f"**{g} GTRCM + {b} Baton = {total} ", router),
        ("card anchor count", f"**{anchors}** selected source anchors", card),
        ("router anchor count", f"**{anchors} selected source anchors**", router),
        ("card route count", f"[{routes}-case routing fixture]", card),
        ("router route count", f"[{routes}-case source-routing fixture]", router),
    ]
    for label, token, body in required:
        if token not in body:
            errors.append(f"{label} missing or stale: {token}")

    # The two most recently added source cases must be discoverable from BOTH
    # newcomer entrypoints, not only present in a private JSON answer key.
    for task in tasks[-2:]:
        tid = task.get("id")
        url = task.get("canonical", {}).get("url")
        if not isinstance(tid, str) or not tid or not isinstance(url, str) or not url:
            errors.append("newest route has no valid ID or URL")
            continue
        for label, body in (("card", card), ("router", router)):
            if tid not in body:
                errors.append(f"{label} does not mention newest route {tid}")
            if url not in body:
                errors.append(f"{label} does not link newest source {tid}")
    # Protocol is not an answer key. Reject a hardcoded canonical-fixture count
    # that disagrees with the machine-readable fixture when provided.
    if protocol is not None:
        for declared in re.findall(r"\b(\d+)-case canonical fixture\b", protocol):
            if int(declared) != routes:
                errors.append(f"blind protocol stale canonical fixture count: {declared} != {routes}")
    return errors


def main():
    here = Path(__file__).resolve().parent
    inv = json.loads((here / "2026-11-11_EIK_OWNER_REPOS_AND_BRANCH_TIPS.json").read_text(encoding="utf-8"))
    fix = json.loads((here / "2026-11-11_LLM_ROUTING_QA_FIXTURE.json").read_text(encoding="utf-8"))
    card = (here / "2026-11-11_LLM_ROUTING_CARD.md").read_text(encoding="utf-8")
    router = (here / "2026-11-12_QUESTION_FIRST_ROUTER.md").read_text(encoding="utf-8")
    protocol = (here / "2026-11-12_BLIND_AB_PROTOCOL.md").read_text(encoding="utf-8")
    errors = check_docs(inv, fix, card, router, protocol)
    print(json.dumps({"status": "FAIL" if errors else "PASS", "errors": errors,
                      "scope": "offline declared-snapshot navigation consistency only"}, indent=2))
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
