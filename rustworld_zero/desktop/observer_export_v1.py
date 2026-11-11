"""Read-only, versioned RustWorld Zero -> Hugin observer projection.

This exports *observed* Core state, not causal links, physical q-continuity,
independent sensor attestation, or a new individual. No network or journal writes.
"""
from __future__ import annotations

import argparse
import json
from pathlib import Path
import re
import sys

from core_bridge import BridgeError, CoreBridge

OUTPUT_PROTOCOL = "rw0-hugin-observer-v1"
DECIMAL_ID = re.compile(r"[1-9][0-9]*\\Z")
SHA256 = re.compile(r"[0-9a-f]{64}\\Z")
MAX_U128 = (1 << 128) - 1


def _integer(value: object, name: str) -> int:
    if type(value) is not int or value < 0:
        raise BridgeError("Invalid nonnegative integer: " + name)
    return value


def project(snapshot: dict, journal_head: str) -> dict:
    """Validate a complete Core projection and retain untruncated 128-bit IDs.

    Caller must first obtain journal_head from CoreBridge.require_replay_count
    on this exact snapshot. This function does not independently attest a source.
    """
    if not isinstance(snapshot, dict) or snapshot.get("protocol") != "rustworld-zero-observer-v1":
        raise BridgeError("Wrong Core observer protocol")
    if not isinstance(journal_head, str) or not SHA256.fullmatch(journal_head):
        raise BridgeError("Invalid journal head")
    for field in ("event_count", "local_cycles", "probes", "policy_version"):
        _integer(snapshot.get(field), field)
    regions = snapshot.get("regions")
    resources = snapshot.get("region_resources")
    nodes = snapshot.get("nodes")
    if not isinstance(regions, list) or not regions or not isinstance(resources, list):
        raise BridgeError("Missing region projection")
    if len(regions) != len(resources) or not isinstance(nodes, list):
        raise BridgeError("Inconsistent region/node projection")
    if any(not isinstance(r, str) or not r for r in regions) or len(set(regions)) != len(regions):
        raise BridgeError("Ambiguous region names")
    output_regions = [
        {"name": r, "resource": _integer(resources[i], "resource")}
        for i, r in enumerate(regions)
    ]
    seen = set()
    output_nodes = []
    for node in nodes:
        if not isinstance(node, dict):
            raise BridgeError("Malformed node")
        node_id = node.get("node_id")
        if not isinstance(node_id, str) or len(node_id) > 39 or not DECIMAL_ID.fullmatch(node_id):
            raise BridgeError("Noncanonical node ID")
        number = int(node_id)
        if number > MAX_U128 or number in seen:
            raise BridgeError("Duplicate or out-of-range node ID")
        seen.add(number)
        label = node.get("label")
        region = node.get("region")
        mature = node.get("mature")
        if not isinstance(label, str) or not label or region not in regions or type(mature) is not bool:
            raise BridgeError("Invalid node label, region or maturity")
        output_nodes.append({
            "node_id": node_id,  # string: never round via JS number or u64
            "label": label,
            "region": region,
            "mature": mature,
            "energy": _integer(node.get("energy"), "energy"),
            "coherence": _integer(node.get("coherence"), "coherence"),
        })
    output_nodes.sort(key=lambda n: int(n["node_id"]))
    return {
        "protocol": OUTPUT_PROTOCOL,
        "source": {
            "core_protocol": "rustworld-zero-observer-v1",
            "journal_head": journal_head,
            "event_count": snapshot["event_count"],
            "local_cycles": snapshot["local_cycles"],
            "probes": snapshot["probes"],
            "evidence_scope": "same-core-replay-and-second-read-only",
        },
        "regions": output_regions,
        "nodes": output_nodes,
        "links_status": "not-observed",  # no fabricated edges or migration
    }


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Read-only RustWorld Zero Hugin JSON export")
    parser.add_argument("--core", required=True, type=Path)
    parser.add_argument("--world", required=True, type=Path)
    args = parser.parse_args(argv)
    try:
        bridge = CoreBridge(args.core, args.world)
        snapshot = bridge.snapshot()
        head = bridge.require_replay_count(snapshot)
        exported = project(snapshot, head)
    except BridgeError as exc:
        print("NEI: " + str(exc), file=sys.stderr)
        return 2
    print(json.dumps(exported, ensure_ascii=False, sort_keys=True, separators=(",", ":")))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
