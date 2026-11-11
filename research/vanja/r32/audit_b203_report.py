#!/usr/bin/env python3
"""Audit E12-B203 report-internal consistency; not generator reproduction.

Run: python3 audit_b203_report.py /path/to/e12b203_v1_report.json
The original report is a private Library file and is deliberately NOT bundled.
"""
import argparse
import json
from pathlib import Path

TARGET = "(105, 15, 2, 455)"
EXPECTED_CLASSES = {"1": 1567, "2": 1631, "3": 1652, "4": 1661, "5": 1665, "6": 1665, "99": 1665}


def audit(data):
    """Return named, report-internal checks. Does NOT validate 1793 raw transitions."""
    checks = {}
    checks["declared_transitions"] = data.get("transitions_le12") == 1793
    checks["declared_conflict_classes"] = data.get("shell12_cap2_conflict_classes") == 4
    ladder = data.get("cap_ladder_le12", {})
    checks["cap_ladder_class_counts"] = all(ladder.get(k, {}).get("classes") == v for k, v in EXPECTED_CLASSES.items())
    checks["cap_ladder_conflicts"] = all(ladder.get(k, {}).get("conflict_classes") == (4 if int(k) <= 4 else 0) for k in EXPECTED_CLASSES)
    checks["cap5_conflict_free"] = ladder.get("5", {}).get("conflict_free") is True and ladder.get("5", {}).get("max_targets") == 1
    selective = data.get("selective_cap5_repair_le12", {})
    checks["selective_cap5"] = selective.get("classes") == 1650 and selective.get("conflict_classes") == 0
    details = data.get("shell12_conflict_details", [])
    checks["four_detailed_conflicts"] = len(details) == 4
    two_groups = []
    counts_4_6 = []
    same_other_counts = []
    same_cap2 = []
    cap4_alias_cap5_split = []
    for d in details:
        groups = d.get("response_groups", {})
        records = [record for group in groups.values() for record in group]
        valid = len(groups) == 2 and len(records) == 2
        two_groups.append(valid)
        if not valid:
            counts_4_6.append(False)
            same_other_counts.append(False)
            same_cap2.append(False)
            cap4_alias_cap5_split.append(False)
            continue
        a, b = records
        ac, bc = a.get("exact_counts", {}), b.get("exact_counts", {})
        x, y = ac.get(TARGET), bc.get(TARGET)
        counts_4_6.append(sorted([x, y]) == [4, 6] if isinstance(x, int) and isinstance(y, int) else False)
        same_other_counts.append({k: v for k, v in ac.items() if k != TARGET} == {k: v for k, v in bc.items() if k != TARGET})
        same_cap2.append(a.get("cap2") == b.get("cap2") and a.get("cap2") is not None)
        cap4_alias_cap5_split.append(isinstance(x, int) and isinstance(y, int) and min(x, 4) == min(y, 4) and min(x, 5) != min(y, 5))
    checks["two_groups_per_conflict"] = len(two_groups) == 4 and all(two_groups)
    checks["target_multiplicities_4_6"] = len(counts_4_6) == 4 and all(counts_4_6)
    checks["other_role_counts_equal"] = len(same_other_counts) == 4 and all(same_other_counts)
    checks["cap2_signature_alias"] = len(same_cap2) == 4 and all(same_cap2)
    checks["cap4_alias_cap5_split"] = len(cap4_alias_cap5_split) == 4 and all(cap4_alias_cap5_split)
    checks["physical_scope_caution"] = any("not physical scale" in x for x in data.get("epistemic_caution", []))
    return checks


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("report", type=Path)
    args = parser.parse_args()
    data = json.loads(args.report.read_text(encoding="utf-8"))
    checks = audit(data)
    for name, ok in checks.items():
        print(f"{'PASS' if ok else 'FAIL'} {name}")
    print(f"{sum(checks.values())}/{len(checks)} report-internal checks PASS")
    return 0 if all(checks.values()) else 1


if __name__ == "__main__":
    raise SystemExit(main())
