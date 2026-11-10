#!/usr/bin/env python3
"""GTRCM R28: offline evidence-status gate, NOT a physics verifier.

The gate rejects category promotion when required provenance fields are absent.
It cannot attest the truth of supplied fields, source authorship, or physical law.
"""
from __future__ import annotations
import json
import sys
from datetime import datetime
from decimal import Decimal, InvalidOperation
from pathlib import Path

KINDS = {"historical-math", "simulated-model", "empirical-reanalysis",
         "preregistered-instrument", "retrospective-holdout",
         "prospective-locked-prediction", "independent-replication", "blocked"}
STATES = {"research", "planned", "implemented-unverified", "tested-simulated", "tested-live", "blocked"}


def utc(s):
    if not isinstance(s, str) or not s.endswith("Z"):
        raise ValueError("UTC timestamp must end with Z")
    d = datetime.fromisoformat(s.replace("Z", "+00:00"))
    if d.utcoffset().total_seconds() != 0:
        raise ValueError("timestamp must be UTC")
    return d


def numeric(x):
    if isinstance(x, bool) or not isinstance(x, (int, float, str)):
        raise InvalidOperation
    d = Decimal(str(x))
    if not d.is_finite():
        raise InvalidOperation
    return d


def validate_claim(c):
    if not isinstance(c, dict):
        return ["claim must be object"]
    errors = []
    for k in ("id", "kind", "state", "premises", "sources", "limitations"):
        if not c.get(k): errors.append(f"missing {k}")
    if not isinstance(c.get("premises"), list): errors.append("premises must be list")
    if not isinstance(c.get("limitations"), list): errors.append("limitations must be list")
    if c.get("kind") not in KINDS: errors.append("invalid kind")
    if c.get("state") not in STATES: errors.append("invalid state")
    if not isinstance(c.get("sources"), list) or not c.get("sources"):
        errors.append("sources must be nonempty list")
    else:
        for i, s in enumerate(c["sources"]):
            if not isinstance(s, dict) or any(not s.get(k) for k in ("repo", "ref", "path", "blob_sha", "url", "read_scope")):
                errors.append(f"source {i} missing provenance")
            elif not isinstance(s["blob_sha"], str) or len(s["blob_sha"]) != 40 or any(z not in "0123456789abcdef" for z in s["blob_sha"]):
                errors.append(f"source {i} invalid git blob SHA")
    if c.get("kind") in {"prospective-locked-prediction", "independent-replication"}:
        p = c.get("prediction")
        if not isinstance(p, dict):
            errors.append("missing locked prediction")
        else:
            for k in ("observable", "unit", "gtrcm_value", "rival_value", "falsifier", "uncertainty_model", "calibration_plan", "data_separation", "protocol_sha256", "lock_utc"):
                if p.get(k) in (None, ""): errors.append(f"prediction missing {k}")
            try:
                if numeric(p["gtrcm_value"]) == numeric(p["rival_value"]):
                    errors.append("no discriminating numeric prediction")
            except (KeyError, InvalidOperation, ValueError):
                errors.append("non-numeric or invalid rival predictions")
            try:
                lock = utc(p["lock_utc"])
                if c.get("data_access_utc") and utc(c["data_access_utc"]) <= lock:
                    errors.append("holdout accessed before or at protocol lock")
            except (KeyError, ValueError, TypeError):
                errors.append("invalid lock/access timestamps")
            h = p.get("protocol_sha256")
            if not isinstance(h, str) or len(h) != 64 or any(z not in "0123456789abcdef" for z in h):
                errors.append("invalid protocol SHA256")
    if c.get("kind") == "independent-replication":
        for k in ("data_sha256", "analysis_sha256", "independent_source", "blind_decode_utc", "data_access_utc"):
            if not c.get(k): errors.append(f"replication missing {k}")
    if c.get("state") == "tested-live":
        for k in ("instrument_id", "raw_data_sha256", "execution_command", "execution_utc", "execution_output_sha256"):
            if not c.get(k): errors.append(f"tested-live missing {k}")
    if c.get("state") == "tested-simulated" and c.get("kind") in {"independent-replication", "prospective-locked-prediction"}:
        errors.append("simulation cannot certify empirical predictive class")
    return errors


def validate_manifest(m):
    if not isinstance(m, dict) or not isinstance(m.get("claims"), list):
        return ["manifest requires claims list"]
    ids = [str(c.get("id")) if isinstance(c, dict) else "<invalid>" for c in m["claims"]]
    errors = ["duplicate claim IDs"] if len(ids) != len(set(ids)) else []
    for c in m["claims"]:
        label = c.get("id", "?") if isinstance(c, dict) else "?"
        errors.extend(f"{label}: {e}" for e in validate_claim(c))
    return errors


def main(argv):
    if len(argv) != 2:
        print("usage: python3 claim_gate.py claims.json", file=sys.stderr)
        return 2
    m = json.loads(Path(argv[1]).read_text(encoding="utf-8"))
    errors = validate_manifest(m)
    for e in errors: print("FAIL", e)
    if errors: return 1
    print("PASS offline schema/provenance gate for", len(m["claims"]), "claims")
    print("NOTE: source bytes, authorship, actual measurements and laws NOT independently verified")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
