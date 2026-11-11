#!/usr/bin/env python3
"""Bind Egil R27's claimed JSON evidence to *the same* independently hashed TSV rows.

This is a source-integrity regression, NOT a GTRCM natural-law prediction.
R27 original blob: 88e7abe0d6f8edefca8bc7bb3abe197e2febb276.
R36 original gate blob: 6ed44702d85ef4b5034dc2197cf2d69a09e44bec.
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


def _finite_float(value, name):
    try:
        x = float(value)
    except (TypeError, ValueError, OverflowError) as exc:
        raise ValueError(f"{name}: invalid numeric field") from exc
    if not math.isfinite(x):
        raise ValueError(f"{name}: nonfinite numeric field")
    return x


def _same_number(actual, expected, name):
    x = _finite_float(actual, name)
    y = _finite_float(expected, name)
    if not math.isclose(x, y, rel_tol=1e-11, abs_tol=1e-15):
        raise ValueError(f"{name}: report disagrees with hashed raw rows: {x} vs {y}")


def _load_rows(directory, filename, expected_md5):
    raw = (Path(directory) / filename).read_bytes()
    digest = hashlib.md5(raw).hexdigest()  # Historical dataset checksum, NOT authentication.
    if digest != expected_md5:
        raise ValueError(f"{filename}: raw MD5 mismatch")
    rows = []
    for record in csv.DictReader(raw.decode("utf-8-sig").splitlines(), delimiter="\t"):
        try:
            row = {key: Decimal(record[key]) for key in ("t", "tau", "phi", "sigma")}
        except (InvalidOperation, KeyError, TypeError) as exc:
            raise ValueError(f"{filename}: invalid TSV row") from exc
        if not all(v.is_finite() and math.isfinite(float(v)) for v in row.values()):
            raise ValueError(f"{filename}: nonfinite TSV row")
        rows.append(row)
    if len(rows) < 2:
        raise ValueError(f"{filename}: insufficient TSV rows")
    return sorted(rows, key=lambda r: r["t"]), digest


def _audit_raw(rows):
    diffs = [b["tau"] - a["tau"] for a, b in zip(rows, rows[1:])]
    steps = {"positive": sum(x > 0 for x in diffs),
             "zero": sum(x == 0 for x in diffs),
             "negative": sum(x < 0 for x in diffs)}
    groups = collections.defaultdict(list)
    for row in rows:
        groups[row["tau"]].append(row)
    plateaus = [g for g in groups.values() if len(g) >= 2]
    pairs = []
    for group in plateaus:
        for a, b in combinations(group, 2):
            if a["sigma"] <= 0 or b["sigma"] <= 0:
                continue
            sa, sb = float(a["sigma"]), float(b["sigma"])
            z = abs(sa - sb) / (0.05 * math.hypot(sa, sb))
            pairs.append({
                "tau": str(a["tau"]),
                "t_a": float(a["t"]), "t_b": float(b["t"]),
                "sigma_a": sa, "sigma_b": sb,
                "phi_a": float(a["phi"]), "phi_b": float(b["phi"]),
                "sigma_ratio_max_min": float(max(a["sigma"], b["sigma"]) / min(a["sigma"], b["sigma"])),
                "sigma_percent_diff_from_min": 100 * float(abs(a["sigma"] - b["sigma"]) / min(a["sigma"], b["sigma"])),
                "heuristic_z_5percent": z,
            })
    pairs.sort(key=lambda p: p["heuristic_z_5percent"], reverse=True)
    rate = float((rows[-1]["tau"] - rows[0]["tau"]) / (rows[-1]["t"] - rows[0]["t"]))
    return {
        "n_samples": len(rows), "tau_steps_by_lab_order": steps,
        "n_equal_tau_groups": len(plateaus),
        "n_equal_tau_pairs_with_positive_sigma": len(pairs),
        "t_min": float(rows[0]["t"]), "t_max": float(rows[-1]["t"]),
        "tau_min": float(min(r["tau"] for r in rows)),
        "tau_max": float(max(r["tau"] for r in rows)),
        "tau_net_change": float(rows[-1]["tau"] - rows[0]["tau"]),
        "net_clock_rate_tau_per_ms": rate,
        "largest_equal_tau_sigma_discrepancy": pairs[0] if pairs else None,
        "largest_three_discrepancies": pairs[:3],
        "actual_distinct_sigma_pair": any(p["sigma_a"] != p["sigma_b"] for p in pairs),
    }


def _check_pair(actual, expected, label):
    if expected is None:
        if actual is not None:
            raise ValueError(f"{label}: report invented a raw pair")
        return
    if not isinstance(actual, dict):
        raise ValueError(f"{label}: missing reported raw pair")
    if str(actual.get("tau")) != expected["tau"]:
        raise ValueError(f"{label}: reported tau does not match raw pair")
    for field, val in expected.items():
        if field != "tau":
            _same_number(actual.get(field), val, f"{label}.{field}")


def verify_binding(report, directory, expected_files=None):
    """Reject a correct hash + plausible but fabricated report from the *same* file set.

    A PASS here proves source/report consistency only, not independent experimental
    replication, source authorship, measurement covariance, or GTRCM physics.
    """
    expected_files = EXPECTED if expected_files is None else expected_files
    if report.get("status") != "PASS" or report.get("source_doi") != "10.5281/zenodo.19651064":
        raise ValueError("unexpected report status/source DOI")
    conditions = report.get("conditions")
    if not isinstance(conditions, list) or len(conditions) != len(expected_files):
        raise ValueError("missing or duplicate conditions")
    by_label = {c.get("condition"): c for c in conditions}
    if len(by_label) != len(conditions) or set(by_label) != set(expected_files):
        raise ValueError("wrong or duplicate condition labels")
    audits = {}
    for label, (filename, expected_md5) in expected_files.items():
        rows, digest = _load_rows(directory, filename, expected_md5)
        condition = by_label[label]
        if condition.get("source_md5") != digest:
            raise ValueError(f"{label}: report MD5 metadata does not match raw")
        audit = _audit_raw(rows)
        audits[label] = audit
        for field in ("n_samples", "n_equal_tau_groups", "n_equal_tau_pairs_with_positive_sigma"):
            if condition.get(field) != audit[field]:
                raise ValueError(f"{label}.{field}: report disagrees with raw")
        if condition.get("tau_steps_by_lab_order") != audit["tau_steps_by_lab_order"]:
            raise ValueError(f"{label}: tau step histogram disagrees with raw")
        for field in ("t_min", "t_max", "tau_min", "tau_max", "tau_net_change", "net_clock_rate_tau_per_ms"):
            _same_number(condition.get(field), audit[field], f"{label}.{field}")
        _check_pair(condition.get("largest_equal_tau_sigma_discrepancy"),
                    audit["largest_equal_tau_sigma_discrepancy"], label)
        reported_top3 = condition.get("largest_three_discrepancies")
        if not isinstance(reported_top3, list) or len(reported_top3) != len(audit["largest_three_discrepancies"]):
            raise ValueError(f"{label}: top-three pair count disagrees with raw")
        for i, (actual, expected) in enumerate(zip(reported_top3, audit["largest_three_discrepancies"])):
            _check_pair(actual, expected, f"{label}.top3[{i}]")
    ref_rate = audits["V0"]["net_clock_rate_tau_per_ms"]
    if ref_rate == 0:
        raise ValueError("V0 rate zero; original relative-rate report undefined")
    for label, audit in audits.items():
        _same_number(by_label[label].get("relative_net_clock_rate_to_V0"),
                     audit["net_clock_rate_tau_per_ms"] / ref_rate,
                     f"{label}.relative_net_clock_rate_to_V0")
    actual_witnesses = [label for label, a in audits.items() if a["actual_distinct_sigma_pair"]]
    if len(actual_witnesses) < 2:
        raise ValueError("fewer than two actual distinct-sigma raw witnesses")
    return {"status": "PASS", "scope": "historical raw/report binding, NOT physical prediction",
            "conditions_bound": len(audits), "actual_distinct_sigma_conditions": actual_witnesses,
            "source_md5s": {label: expected_files[label][1] for label in expected_files}}


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--report", required=True, type=Path)
    parser.add_argument("--data-dir", required=True, type=Path)
    args = parser.parse_args()
    print(json.dumps(verify_binding(json.loads(args.report.read_text()), args.data_dir), indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
