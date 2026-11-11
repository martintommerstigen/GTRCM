#!/usr/bin/env python3
"""R55: verify branch coverage accounting and non-promotion of historical physics claims.

This checks a research manifest, NOT natural physics or the truth of the cited papers.
No network, credentials or third-party packages required.
"""
from __future__ import annotations
import copy
import csv
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3] / "research" / "vanja" / "r55"
CSV = ROOT / "2026-11-12_R55_ALL_BRANCH_TIPS_SNAPSHOT.csv"
JSON = ROOT / "2026-11-12_R55_C94_C97_CLAIMS.json"
SHA = re.compile(r"[0-9a-f]{40}\\Z")
OWN = "research/vanja-r55-actualization-chirality-clock-gates-2026-11-12"


def require(condition: bool, reason: str) -> None:
    if not condition:
        raise ValueError(reason)


def check_claims(data: dict) -> None:
    require(data["schema_version"] == 1, "schema")
    require(data["run"] == "R55", "run")
    require(data["g3_status"] == "OPEN", "premature G3 completion")
    require(data["nature_data_tested"] is False, "unverified nature-test claim")
    require(set(data["task_ids"]) == {"G1", "G2", "G3", "G4", "G5"}, "task IDs")
    claims = data["claims"]
    require([c["id"] for c in claims] == ["C94", "C95", "C96", "C97"], "claim IDs")
    for c in claims:
        require(c["classification"] != "genuinely_new_physics", "unverified GEN promotion")
        require(c["empirical_status"] != "tested_live", "unverified live-test promotion")
        require(bool(c["assumed"]) and bool(c["not_derived"]) and bool(c["falsifier"]), "missing scope")
        require(bool(c["sources"]), "source absent")
        for s in c["sources"]:
            require(bool(s["branch"]) and bool(s["path"]), "missing source locator")
            require(bool(SHA.fullmatch(s["commit"])) and bool(SHA.fullmatch(s["blob"])), "invalid source SHA")


def check_inventory(rows: list[dict], data: dict) -> None:
    require(len(rows) == data["branch_snapshot_count"] == 328, "incorrect snapshot count")
    names = [r["branch"] for r in rows]
    require(len(names) == len(set(names)), "duplicate branch")
    require(OWN in names, "own branch missing")
    require(all(bool(SHA.fullmatch(r["tip_sha"])) for r in rows), "invalid branch SHA")
    read = [r for r in rows if r["original_text_read_this_run"] == "YES"]
    require(len(read) == 5, "source coverage changed without review")
    require(all(r["tree_read_this_run"] == "YES" and r["selected_relevant_paths_only"]
                for r in read), "unbacked source-read label")
    require(all(r["original_text_read_this_run"] in {"YES", "NO"} for r in rows), "bad read flag")
    require(all(r["tip_commit_utc_verified"] == "" or r["tip_commit_utc_verified"].endswith("Z")
                for r in rows), "date not explicitly verified")


def negative_controls(data: dict, rows: list[dict]) -> int:
    tests = 0
    for mutate, checker in [
        (lambda d: d.update(g3_status="done"), lambda d: check_claims(d)),
        (lambda d: d["claims"][0].update(classification="genuinely_new_physics"),
         lambda d: check_claims(d)),
        (lambda d: d["claims"][0]["sources"][0].update(blob="0"),
         lambda d: check_claims(d)),
        (lambda d: d["claims"][0].update(falsifier=""), lambda d: check_claims(d)),
    ]:
        x = copy.deepcopy(data)
        mutate(x)
        try:
            checker(x)
        except ValueError:
            tests += 1
        else:
            raise AssertionError("negative control accepted")
    try:
        check_inventory(rows + [dict(rows[0])], data)
    except ValueError:
        tests += 1
    else:
        raise AssertionError("duplicate-row control accepted")
    return tests


def main() -> None:
    data = json.loads(JSON.read_text(encoding="utf-8"))
    with CSV.open(encoding="utf-8", newline="") as f:
        rows = list(csv.DictReader(f))
    check_claims(data)
    check_inventory(rows, data)
    negatives = negative_controls(data, rows)
    print(f"R55 MANIFEST PASS: {len(rows)} unique SHA tips, 5 selected source branches, "
          f"{len(data['claims'])} bounded historical claims, {negatives} negative controls")
    print("NOT A NATURE TEST. 0 complete branch histories. G3 OPEN.")


if __name__ == "__main__":
    main()
