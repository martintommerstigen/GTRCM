#!/usr/bin/env python3
"""Independent, fail-closed source-evidence gate for Egil R27.

Not a GTRCM physics prediction. Does not download or alter source data.
Original source blob: 88e7abe0d6f8edefca8bc7bb3abe197e2febb276.
"""
import argparse
import collections
import csv
import hashlib
import json
import math
from decimal import Decimal, InvalidOperation
from itertools import combinations
from pathlib import Path

EXPECTED = {
    "V0": ("Fig2Fig3V0.dat", "3ccd2ee4f076e1d87ddf745f3c5817dc"),
    "V03": ("Fig2Fig3V03.dat", "335fe6bd46b64505a1db5f8096412748"),
    "V06": ("Fig2Fig3V06.dat", "4a26133c0308351324c0943bb81032a5"),
    "V09": ("Fig2Fig3V09.dat", "2acb406c4b5801712cd38bc2e53d98cb"),
    "V1": ("Fig2Fig3V1.dat", "6298f4b3b9990b344713ae513c629435"),
}


def witness_in_rows(rows):
    """Require same reported tau AND actually different reported sigma.

    No uncertainty/significance is inferred. Exact Decimal comparisons are
    only about digits in the source file, not exact physical equality.
    """
    groups = collections.defaultdict(list)
    for row in rows:
        groups[row["tau"]].append(row)
    pairs = []
    for group in groups.values():
        for a, b in combinations(group, 2):
            if a["sigma"] > 0 and b["sigma"] > 0 and a["sigma"] != b["sigma"]:
                pairs.append((a, b))
    return pairs


def original_guard_reproduction(conditions):
    """Literal decision structure of original main(), not a fresh execution.

    Each condition's 'largest_equal_tau_sigma_discrepancy' is populated for
    ANY equal-tau pair with positive sigmas, even when sigma_a == sigma_b.
    """
    witness = [c for c in conditions if c["largest_equal_tau_sigma_discrepancy"]]
    return len(witness) >= 2 and all(c["tau_steps_by_lab_order"]["positive"] > 0 for c in conditions)


def validate_report(report):
    """Check internal witness semantics of original R27 JSON; NOT raw provenance."""
    if report.get("status") != "PASS":
        raise ValueError("source script did not report PASS")
    if report.get("source_doi") != "10.5281/zenodo.19651064":
        raise ValueError("unexpected dataset DOI")
    conditions = report.get("conditions", [])
    if {c.get("condition") for c in conditions} != set(EXPECTED) or len(conditions) != 5:
        raise ValueError("wrong condition labels/count")
    real_witnesses = []
    for c in conditions:
        if c.get("source_md5") != EXPECTED[c["condition"]][1]:
            raise ValueError("source hash metadata mismatch; raw bytes not verified")
        if c.get("tau_steps_by_lab_order", {}).get("positive", 0) <= 0:
            raise ValueError("no positive tau step")
        p = c.get("largest_equal_tau_sigma_discrepancy")
        if not p:
            continue
        try:
            s1, s2 = Decimal(str(p["sigma_a"])), Decimal(str(p["sigma_b"]))
            delta = Decimal(str(p["sigma_percent_diff_from_min"]))
            h = Decimal(str(p["heuristic_z_5percent"]))
        except (KeyError, InvalidOperation, TypeError) as exc:
            raise ValueError("invalid witness fields") from exc
        if not all(math.isfinite(float(x)) for x in (s1, s2, delta, h)):
            raise ValueError("nonfinite witness")
        if s1 > 0 and s2 > 0 and s1 != s2 and delta > 0 and h > 0:
            expected_delta = 100 * abs(float(s1 - s2)) / min(float(s1), float(s2))
            expected_h = abs(float(s1 - s2)) / (0.05 * math.hypot(float(s1), float(s2)))
            if not math.isclose(float(delta), expected_delta, rel_tol=1e-7):
                raise ValueError("reported sigma percentage contradicts witness")
            if not math.isclose(float(h), expected_h, rel_tol=1e-5):
                raise ValueError("reported heuristic contradicts witness")
            real_witnesses.append(c["condition"])
    if len(real_witnesses) < 2:
        raise ValueError("original PASS predicate is too weak: fewer than two distinct-sigma witnesses")
    return real_witnesses


def check_raw(directory):
    """Independent raw-byte check, without relying on source report PASS."""
    result = {}
    for condition, (filename, expected_md5) in EXPECTED.items():
        raw = (Path(directory) / filename).read_bytes()
        md5 = hashlib.md5(raw).hexdigest()
        if md5 != expected_md5:
            raise ValueError(f"{condition}: source MD5 mismatch")
        rows = []
        for record in csv.DictReader(raw.decode("utf-8-sig").splitlines(), delimiter="\t"):
            try:
                row = {k: Decimal(record[k]) for k in ("t", "tau", "phi", "sigma")}
            except (InvalidOperation, KeyError, TypeError) as exc:
                raise ValueError(f"{condition}: invalid source row") from exc
            if not all(math.isfinite(float(v)) for v in row.values()):
                raise ValueError(f"{condition}: nonfinite source row")
            rows.append(row)
        if not rows:
            raise ValueError(f"{condition}: empty source")
        pairs = witness_in_rows(rows)
        result[condition] = {"md5": md5, "rows": len(rows), "distinct_sigma_equal_tau_pairs": len(pairs)}
    if sum(bool(v["distinct_sigma_equal_tau_pairs"]) for v in result.values()) < 2:
        raise ValueError("raw source does not support two distinct-sigma conditions")
    return result


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--report", type=Path, help="JSON emitted by Egil R27")
    p.add_argument("--data-dir", type=Path, help="five original TSV files, read-only")
    a = p.parse_args()
    if not a.report and not a.data_dir:
        p.error("provide --report and/or --data-dir")
    out = {"status": "PASS", "scope": "source-evidence guard, NOT GTRCM natural law"}
    if a.report:
        out["report_witnesses"] = validate_report(json.loads(a.report.read_text()))
        out["report_limit"] = "source_md5 fields are untrusted until raw files are independently hashed"
    if a.data_dir:
        out["raw"] = check_raw(a.data_dir)
    print(json.dumps(out, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
