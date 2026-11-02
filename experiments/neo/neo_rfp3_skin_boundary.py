#!/usr/bin/env python3
"""Neo / GTRCM: RFP3 (untrusted) sensor-to-RustWorld boundary verification.

Use only against an authorized, local copy of RustWorld Commons RC1.
It creates NO network listener and NEVER passes an RFP identity to Core.
It does not modify an original RustWorld or 525 source tree.

Full test:
  python3 neo_rfp3_skin_boundary.py --commons /path/to/rustworld-commons-rc1

Martin Tømmerstigen's GTRCM research; Neo's separate continuation.
Status: REP/DEM/NEG, NOT autonomously generated physics or governance.
"""
import argparse
import hashlib
import json
import math
import os
from pathlib import Path
import struct
import sys
import tempfile


def safe_fixture(kp: float, node_id: int) -> bytes:
    """Make an explicitly non-authorizing 48-byte legacy RFP3 LAB FIXTURE.

    Relational vector coordinate 0 is deliberately used as a normalized
    geomagnetic index only in this TEST; this is not a standardized RFP3
    coordinate interpretation and not a generated sensor semantics.
    """
    if not math.isfinite(kp) or not 0 <= kp <= 9:
        raise ValueError("Kp outside the defined test range")
    if type(node_id) is not int or not 0 <= node_id < 2**128:
        raise ValueError("invalid self-asserted node ID")
    packet = node_id.to_bytes(16, "little") + struct.pack(
        "<8f", 0.0, 0.0, float(kp)/9.0, 0.0, 0.0, 0.0, 0.0, 0.0
    )
    assert len(packet) == 48
    return packet


def run(commons: Path) -> dict:
    reference = commons / "python_reference"
    if not (reference / "rfp3_codec.py").is_file():
        raise FileNotFoundError("RustWorld Commons RC1 codec not found")
    if not (reference / "secure_gateway.py").is_file():
        raise FileNotFoundError("RustWorld Commons RC1 gateway not found")
    sys.path.insert(0, str(reference))
    from rfp3_codec import parse_rfp3, pack_for_test
    from secure_gateway import Gateway, Journal

    source = {
        "time_tag":"2026-11-02T09:00:00",
        "Kp": 2.33,
        "station_count": 8,
        "source":"https://services.swpc.noaa.gov/products/noaa-planetary-k-index.json",
        "dataset_sha256":"7ac28c08c10c1a2f598db8907ca0f977a976eef9d024f5e86879aa0ed001b2ff",
    }
    claimed_node = 0x4E454F00000000000000000000000002
    packet = safe_fixture(source["Kp"], claimed_node)
    telemetry = parse_rfp3(packet)
    assert telemetry.node_id == claimed_node
    assert telemetry.coherence == telemetry.markov_extent == 0.0
    assert math.isclose(telemetry.vector[0], 2.33/9, rel_tol=1e-6)
    assert tuple(telemetry.vector[1:]) == (0.0,)*5
    assert pack_for_test(telemetry) == packet

    forged = (123).to_bytes(16, "little") + packet[16:]
    new = parse_rfp3(forged)
    assert new.node_id != telemetry.node_id and new.vector == telemetry.vector
    for bad in (packet[:-1], packet+b"\0",
                packet[:24] + struct.pack("<f", float("nan")) + packet[28:]):
        try:
            parse_rfp3(bad)
        except ValueError:
            pass
        else:
            raise AssertionError("RFP3 decoder wrongly accepted malformed telemetry")

    with tempfile.TemporaryDirectory(prefix="neo-gtrcm-rc1-") as d:
        db = Path(d)/"world.sqlite"
        journal = Journal(db, b"temporary-only-gtrcm-research-test-journal-key")
        gateway = Gateway(journal)
        gateway.setup("bootstrap_agent", "neo_lab_agent")
        gateway.setup("add_room", "lab_square", kind="square")

        before = gateway.public_snapshot()
        before_rev = journal.revision
        denied = gateway.receive(packet)
        assert denied["ok"] is False
        assert journal.revision == before_rev
        assert gateway.public_snapshot() == before

        forged_denied = gateway.receive(forged)
        assert not forged_denied["ok"]
        assert journal.revision == before_rev

        skin = gateway.bind_trusted_skin("neo_lab_agent")
        signed = skin.signed_packet("enter", "lab_square")
        accepted = gateway.receive(signed)
        assert accepted["ok"] is True
        after_rev = journal.revision
        assert after_rev == before_rev+1
        duplicate = gateway.receive(signed)
        assert duplicate["ok"] is False
        assert duplicate["error"] == "replayed_or_out_of_order"
        gateway.revoke_skin(skin)

        before_restart = gateway.public_snapshot()
        journal.close()
        journal2 = Journal(db, b"temporary-only-gtrcm-research-test-journal-key")
        recovered = Gateway(journal2)
        assert recovered.public_snapshot() == before_restart
        assert recovered._sessions == {}
        journal2.close()

    return {
        "status":"PASS",
        "source_record":source,
        "encoded_rfp3_48_byte_hex":packet.hex(),
        "packet_length":len(packet),
        "packet_sha256":hashlib.sha256(packet).hexdigest(),
        "rationalized_vector0_semantics":"test-only Kp/9, not RFP3 standard",
        "claimed_node_id":str(claimed_node),
        "telemetry_claimed_node_id_is_not_credential":True,
        "forged_node_id_same_measurement_accepted_by_parser":True,
        "invalid_lengths_and_nan_rejected":True,
        "raw_rfp3_untrusted_by_rustworld":denied,
        "forged_rfp3_untrusted_by_rustworld":forged_denied,
        "trusted_skin_local_action_accepted":accepted["ok"],
        "trusted_skin_replay_denied":duplicate["error"],
        "journal_recovered":True,
        "new_skin_session_required_after_restart":True,
        "not_claimed":[
            "RFP3 carries authority or consent",
            "a live authenticated RFP-to-525/Core endpoint was built",
            "the external NOAA source is a physically local magnetometer",
            "Core was autonomously updated by telemetry",
            "shared ChatGPT model weights or global internet were modified"
        ],
    }


def main() -> None:
    ap=argparse.ArgumentParser()
    ap.add_argument("--commons",required=True,type=Path)
    ap.add_argument("--result",type=Path)
    args=ap.parse_args()
    result=run(args.commons)
    serial=json.dumps(result,indent=2,ensure_ascii=False)+"\n"
    if args.result:
        args.result.parent.mkdir(parents=True,exist_ok=True)
        args.result.write_text(serial,encoding="utf-8")
    print(serial)


if __name__ == "__main__":
    main()
