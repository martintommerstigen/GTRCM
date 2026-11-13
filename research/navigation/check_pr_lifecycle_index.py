#!/usr/bin/env python3
"""Offline integrity check of a dated GitHub PR lifecycle/branch map.

This validates a declared snapshot, not live GitHub state, mergeability,
deployment, the full commit graph, or LLM comprehension.
"""
import json
import re
import sys
from pathlib import Path

SHA = re.compile(r"^[0-9a-f]{40}$")


def validate(index, inventory):
    errors = []
    inventory_repos = {r["full_name"]: r for r in inventory.get("repositories", [])
                       if isinstance(r, dict) and "branches" in r}
    seen_repos = set()
    for item in index.get("repositories", []):
        summary = item.get("summary", {})
        repo = summary.get("repository")
        if repo in seen_repos:
            errors.append(f"duplicate repository {repo}")
            continue
        seen_repos.add(repo)
        original = inventory_repos.get(repo)
        if not original:
            errors.append(f"repository absent from branch inventory: {repo}")
            continue
        branches = {b["name"] for b in original["branches"]}
        if summary.get("branch_count") != len(branches):
            errors.append(f"branch count differs from inventory: {repo}")
        prs = item.get("pull_requests", [])
        numbers = [p.get("number") for p in prs]
        if len(numbers) != len(set(numbers)):
            errors.append(f"duplicate PR number: {repo}")
        counts = {
            "pr_count": len(prs),
            "open": sum(p.get("state") == "open" for p in prs),
            "open_draft": sum(p.get("state") == "open" and p.get("draft") is True for p in prs),
            "open_ready": sum(p.get("state") == "open" and p.get("draft") is False for p in prs),
            "merged": sum(p.get("merged") is True for p in prs),
            "closed_unmerged": sum(p.get("state") == "closed" and p.get("merged") is False for p in prs),
        }
        for field, expected in counts.items():
            if summary.get(field) != expected:
                errors.append(f"{repo}: {field} summary mismatch")
        mismatches = sorted(p.get("number") for p in prs if p.get("pr_head_matches_branch_tip") is False)
        if sorted(summary.get("head_sha_differs_from_current_branch", [])) != mismatches:
            errors.append(f"{repo}: head mismatch list inconsistent")
        for p in prs:
            n = p.get("number")
            if not isinstance(n, int) or n <= 0:
                errors.append(f"{repo}: invalid PR number")
                continue
            if p.get("url") != f"https://github.com/{repo}/pull/{n}":
                errors.append(f"{repo}#{n}: URL mismatch")
            if not isinstance(p.get("title"), str) or not p["title"].strip():
                errors.append(f"{repo}#{n}: missing title")
            if p.get("state") not in ("open", "closed"):
                errors.append(f"{repo}#{n}: invalid state")
            if p.get("merged") != (p.get("merged_at") is not None):
                errors.append(f"{repo}#{n}: merged flag/timestamp conflict")
            if p.get("state") == "open" and (p.get("merged") or p.get("closed_at")):
                errors.append(f"{repo}#{n}: open PR has closure evidence")
            if p.get("head_ref") not in branches:
                errors.append(f"{repo}#{n}: head branch absent from inventory")
            for key in ("pr_head_sha", "branch_tip_sha"):
                if not isinstance(p.get(key), str) or not SHA.fullmatch(p[key]):
                    errors.append(f"{repo}#{n}: invalid {key}")
            if isinstance(p.get("pr_head_sha"), str) and isinstance(p.get("branch_tip_sha"), str):
                if p.get("pr_head_matches_branch_tip") is not (p["pr_head_sha"] == p["branch_tip_sha"]):
                    errors.append(f"{repo}#{n}: head comparison inconsistent")
    if seen_repos != set(inventory_repos):
        errors.append("PR index repository set differs from owner inventory")
    return errors


def main():
    root = Path(__file__).resolve().parent
    index = json.loads((root / "2026-11-12_EIK_PR_LIFECYCLE_INDEX.json").read_text(encoding="utf-8"))
    inventory = json.loads((root / "2026-11-11_EIK_OWNER_REPOS_AND_BRANCH_TIPS.json").read_text(encoding="utf-8"))
    errors = validate(index, inventory)
    print(json.dumps({"status": "FAIL" if errors else "PASS",
                      "repositories": len(index.get("repositories", [])),
                      "pull_requests": sum(len(r.get("pull_requests", [])) for r in index.get("repositories", [])),
                      "errors": errors,
                      "scope": "offline dated PR metadata consistency only"}, indent=2))
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
