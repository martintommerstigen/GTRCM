#!/usr/bin/env python3
"""Read-only offline check of Eik G2/G4 newcomer routing against a dated inventory.

No GitHub API calls, credentials, network, writes, or claim of live verification.
"""
import argparse
import json
import re
import sys
from pathlib import Path

SHA = re.compile(r"[0-9a-f]{40}\Z")


def check(inventory, fixture):
    errors = []
    if not inventory.get("repositories"):
        errors.append("missing repository inventory")
    if not fixture.get("tasks"):
        errors.append("empty routing fixture cannot pass")
    anchors = {}
    for anchor in inventory.get("selected_source_file_anchors", []):
        key = (anchor.get("repository"), anchor.get("ref"), anchor.get("path"))
        if key in anchors:
            errors.append(f"duplicate inventory anchor: {key}")
        sha = anchor.get("blob_sha")
        if not isinstance(sha, str) or not SHA.fullmatch(sha):
            errors.append(f"malformed inventory anchor blob SHA: {key}")
        anchors[key] = sha

    branches = {}
    for repo in inventory.get("repositories", []):
        if "branches" not in repo:
            continue  # RustWorld is a project/branch, not a third repository.
        name = repo.get("full_name")
        if name in branches:
            errors.append(f"duplicate repository record: {name}")
        if not isinstance(name, str) or not name.startswith("martintommerstigen/"):
            errors.append(f"invalid repository identity: {name!r}")
        names = [b.get("name") for b in repo["branches"]]
        if any(not isinstance(n, str) or not n.strip() for n in names):
            errors.append(f"blank/malformed branch name: {name}")
        if len(names) != len(set(names)):
            errors.append(f"duplicate branch names: {name}")
        if len(names) != repo.get("branch_count"):
            errors.append(f"branch count mismatch in dated inventory: {name}")
        for branch in repo["branches"]:
            sha = branch.get("head_sha")
            if not isinstance(sha, str) or not SHA.fullmatch(sha):
                errors.append(f"malformed branch head SHA: {name}/{branch.get('name')}")
        branches[name] = set(names)

    # Catch stale summary counts even when every individual source route is valid.
    snapshot_counts = fixture.get("scope", {}).get("inventory_snapshot_branch_counts", {})
    for short_name, expected_count in snapshot_counts.items():
        full_name = f"martintommerstigen/{short_name}"
        actual_count = len(branches[full_name]) if full_name in branches else None
        if actual_count != expected_count:
            errors.append(f"fixture scope branch count stale: {full_name} {expected_count} != {actual_count}")

    ids = set()
    checked = 0
    for task in fixture.get("tasks", []):
        task_id = task.get("id")
        if not task_id or task_id in ids:
            errors.append(f"missing/duplicate task ID: {task_id!r}")
        ids.add(task_id)
        source = task.get("canonical", {})
        key = (source.get("repository"), source.get("ref"), source.get("path"))
        if any(not isinstance(v, str) or not v for v in key):
            errors.append(f"{task_id}: missing or malformed source locator")
        path = key[2]
        if isinstance(path, str) and (path.startswith("/") or "\\\\" in path or
                                      any(p in ("", ".", "..") for p in path.split("/"))):
            errors.append(f"{task_id}: unsafe/noncanonical source path")
        sha = source.get("blob_sha_snapshot")
        expected_url = f"https://github.com/{key[0]}/blob/{key[1]}/{key[2]}"
        if source.get("url") != expected_url:
            errors.append(f"{task_id}: canonical URL disagrees with repository/ref/path")
        if not isinstance(sha, str) or not SHA.fullmatch(sha):
            errors.append(f"{task_id}: malformed snapshot blob SHA")
        if key not in anchors:
            errors.append(f"{task_id}: source missing from dated anchor inventory: {key}")
        elif anchors[key] != sha:
            errors.append(f"{task_id}: source blob SHA disagrees with dated inventory")
        if key[0] not in branches or key[1] not in branches[key[0]]:
            errors.append(f"{task_id}: source branch missing from dated branch inventory")
        neg = task.get("negative_control")
        if neg and (neg.get("repository"), neg.get("ref"), neg.get("path")) == key:
            errors.append(f"{task_id}: negative control equals canonical route")
        checked += 1

    expected = fixture.get("grading", {}).get("denominator")
    if checked != expected:
        errors.append(f"task count mismatch: {checked} != {expected}")
    return {"status": "PASS" if not errors else "FAIL", "routes_checked": checked,
            "anchors_in_snapshot": len(anchors), "errors": errors,
            "evidence_boundary": "offline fixture consistency only; no live GitHub fetch or independent LLM trial"}


def main():
    here = Path(__file__).resolve().parent
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--inventory", type=Path, default=here / "2026-11-11_EIK_OWNER_REPOS_AND_BRANCH_TIPS.json")
    parser.add_argument("--fixture", type=Path, default=here / "2026-11-11_LLM_ROUTING_QA_FIXTURE.json")
    args = parser.parse_args()
    try:
        inventory = json.loads(args.inventory.read_text(encoding="utf-8"))
        fixture = json.loads(args.fixture.read_text(encoding="utf-8"))
        result = check(inventory, fixture)
    except (OSError, ValueError) as exc:
        result = {"status": "FAIL", "errors": [str(exc)]}
    print(json.dumps(result, ensure_ascii=False, indent=2))
    return 0 if result["status"] == "PASS" else 1


if __name__ == "__main__":
    sys.exit(main())
