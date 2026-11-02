#!/usr/bin/env python3
"""Falkor R70 dual-host end-to-end test; fresh G5 world, source witness, SKIN.

No existing world may be reused. This test deliberately leaves the new world's
journal and NOAA witness on the host, but removes the ephemeral HMAC key.
"""
import argparse
import hashlib
import json
import os
from pathlib import Path
import subprocess
import sys

def cli(*args, accept_failure=False):
    result = subprocess.run(list(map(str, args)), text=True,
                            capture_output=True, timeout=30)
    if result.returncode and not accept_failure:
        raise RuntimeError(f"command failed: {args!r}: {result.stderr[-900:]}")
    return result

def run(base, binary, sensors):
    if base.exists():
        raise FileExistsError("never overwrite a previous G5 attempt")
    base.mkdir(parents=True, mode=0o700)
    world = base / "world"
    witness = base / "witness"
    inbox = base / "inbox"
    key = base / "transient_lab_key"
    cli(binary, "init-v5", world)
    cli(sys.executable, sensors / "noaa_kp_witness.py", "record",
        "--exe", binary, "--world", world, "--output", witness)

    def state():
        return json.loads(cli(binary, "inquiry-status", world).stdout)

    def mediate(decision, accept_failure=False):
        return cli(sys.executable, sensors / "g5_inquiry_skin_mediator.py",
                   "--exe", binary, "--world", world,
                   "--witness", witness, "--inbox", inbox,
                   "--keyfile", key, "--decision", decision,
                   accept_failure=accept_failure)

    assert state()["core_inquiry_active"] is False
    key.write_text(os.urandom(32).hex() + "\n")
    key.chmod(0o600)
    try:
        before = (world / "events.rw0").read_bytes()
        assert mediate("allow", accept_failure=True).returncode != 0
        assert (world / "events.rw0").read_bytes() == before
        cli(binary, "step", world)
        assert state()["core_inquiry_active"]
        assert state()["core_expected_kp_index"] == 1

        reply = json.loads(mediate("deny").stdout)
        assert reply["observed_kp_change"] is None
        assert reply["inquiry_cycle"] == 1
        cli(binary, "ingest", world, inbox, key)
        assert state()["learning_streams"] == 0
        cli(binary, "step", world)
        assert state()["core_inquiry_denials"] == 1
        assert state()["learning_streams"] == 0
        assert not state()["core_inquiry_active"]

        for _ in range(10):
            if state()["core_inquiry_active"]:
                break
            cli(binary, "step", world)
        assert state()["core_inquiry_active"]
        assert state()["core_expected_kp_index"] == 1

        accepted = json.loads(mediate("allow").stdout)
        assert accepted["expected_index"] == 1
        cli(binary, "ingest", world, inbox, key)
        assert state()["learning_streams"] == 0
        cli(binary, "step", world)
        assert state()["learning_streams"] == 1

        for index in range(2, 13):
            for _ in range(11):
                if state()["core_inquiry_active"]:
                    break
                cli(binary, "step", world)
            assert state()["core_inquiry_active"]
            assert state()["core_expected_kp_index"] == index
            reply = json.loads(mediate("allow").stdout)
            assert reply["expected_index"] == index
            cli(binary, "ingest", world, inbox, key)
            cli(binary, "step", world)

        summary = cli(binary, "learn-status", world).stdout.strip()
        assert "seen=12" in summary
        projection = state()
        assert projection["external_field"] == 0
        assert projection["core_inquiry_denials"] == 1
        assert projection["learning_streams"] == 1
        verified = cli(binary, "verify", world).stdout.strip()
        receipt = json.loads((witness / "witness_receipt.json").read_bytes())
        raw = (witness / "raw_noaa_kp.json").read_bytes()
        assert hashlib.sha256(raw).hexdigest() == receipt["data_sha256"]

        report = {
            "result": "R70_G5_CORE_OWNED_INQUIRY_E2E_PASS",
            "recipient": receipt["effective_recipient_id"],
            "source_sha256": receipt["data_sha256"],
            "learned_observations": 12,
            "one_skin_denial_no_fake_learning": True,
            "same_index_allow_after_denial": True,
            "unsolicited_skin_request_denied": True,
            "field_unchanged": projection["external_field"],
            "core_requests": projection["core_inquiry_count"],
            "core_rest_ticks": projection["core_inquiry_rest"],
            "inquiry_denials": projection["core_inquiry_denials"],
            "core_summary": summary.splitlines(),
            "journal_events": projection["event_count"],
            "replay": verified,
        }
        print(json.dumps(report, sort_keys=True), flush=True)
        return report
    finally:
        key.unlink(missing_ok=True)

def main():
    p = argparse.ArgumentParser()
    p.add_argument("--base", type=Path, required=True)
    p.add_argument("--binary", type=Path, required=True)
    p.add_argument("--sensors", type=Path, required=True)
    x = p.parse_args()
    run(x.base, x.binary, x.sensors)

if __name__ == "__main__":
    main()
