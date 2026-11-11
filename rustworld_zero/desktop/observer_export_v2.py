"""Versioned lossless-within-reported-fields Hugin projection of RustWorld Zero.

This does not attest physical q, journal authorship, unreported Core state, or I.
Only CoreBridge reads the Core journal. No network, no Core mutation.
"""
from __future__ import annotations

import argparse
import copy
import hashlib
import json
from pathlib import Path
import re
import sys

from core_bridge import BridgeError, CoreBridge

PROTOCOL = "rw0-hugin-observer-v2"
CORE_PROTOCOL = "rustworld-zero-observer-v1"
HEAD = re.compile(r"[0-9a-f]{64}\Z")
ID = re.compile(r"[1-9][0-9]*\Z")
MAX_U128 = (1 << 128) - 1
TOP = frozenset((
    "protocol", "policy_version", "event_count", "local_cycles",
    "births", "probes", "external_field", "external_energy_in",
    "dissipated_energy", "rest_events", "regions", "region_resources", "nodes",
))
NODE = frozenset((
    "node_id", "label", "mature", "region", "energy", "coherence",
    "trust", "curiosity", "senses", "accepts", "declines", "memory", "visits",
))
NONNEG_TOP = (
    "event_count", "local_cycles", "births", "probes",
    "external_energy_in", "dissipated_energy", "rest_events",
)
NONNEG_NODE = (
    "energy", "coherence", "trust", "curiosity", "senses", "accepts", "declines",
)


def _integer(x: object, name: str, nonnegative: bool = True) -> int:
    if type(x) is not int or (nonnegative and x < 0):
        raise BridgeError("Invalid integer: " + name)
    return x


def canonical_bytes(value: dict) -> bytes:
    return json.dumps(value, sort_keys=True, ensure_ascii=False,
                      separators=(",", ":"), allow_nan=False).encode("utf-8")


def normalize_observation(snapshot: dict) -> dict:
    """Validate exact currently reported Core fields; do not silently drop any."""
    if type(snapshot) is not dict or set(snapshot) != TOP:
        raise BridgeError("Core observation field set changed: new schema required")
    if snapshot["protocol"] != CORE_PROTOCOL:
        raise BridgeError("Wrong Core observer protocol")
    if _integer(snapshot["policy_version"], "policy_version") not in (1, 2, 3):
        raise BridgeError("Unsupported Core policy")
    for name in NONNEG_TOP:
        _integer(snapshot[name], name)
    _integer(snapshot["external_field"], "external_field", nonnegative=False)
    regions = snapshot["regions"]
    resources = snapshot["region_resources"]
    nodes = snapshot["nodes"]
    if (type(regions) is not list or not regions or
        type(resources) is not list or len(resources) != len(regions) or
        type(nodes) is not list):
        raise BridgeError("Invalid regions/resources/nodes")
    if any(type(r) is not str or not r for r in regions) or len(set(regions)) != len(regions):
        raise BridgeError("Ambiguous regions")
    for resource in resources:
        _integer(resource, "region resource")
    seen_ids = set()
    seen_labels = set()
    for node in nodes:
        if type(node) is not dict or set(node) != NODE:
            raise BridgeError("Node observation field set changed")
        nid = node["node_id"]
        if (type(nid) is not str or len(nid) > 39 or
            ID.fullmatch(nid) is None or int(nid) > MAX_U128 or nid in seen_ids):
            raise BridgeError("Noncanonical, duplicate or overflowing node ID")
        seen_ids.add(nid)
        label = node["label"]
        if type(label) is not str or not label or label in seen_labels:
            raise BridgeError("Missing or duplicate node label")
        seen_labels.add(label)
        if type(node["mature"]) is not bool or node["region"] not in regions:
            raise BridgeError("Invalid maturity/region")
        for name in NONNEG_NODE:
            _integer(node[name], name)
        for name in ("memory", "visits"):
            seq = node[name]
            if type(seq) is not list or len(seq) != len(regions):
                raise BridgeError("Invalid " + name + " length")
            for value in seq:
                _integer(value, name)
    normalized = copy.deepcopy(snapshot)
    normalized["nodes"].sort(key=lambda node: int(node["node_id"]))
    return normalized


def project(snapshot: dict, journal_head: str) -> dict:
    """Caller must first verify exact snapshot through same-Core journal replay."""
    if type(journal_head) is not str or HEAD.fullmatch(journal_head) is None:
        raise BridgeError("Invalid journal head")
    observation = normalize_observation(snapshot)
    return {
        "protocol": PROTOCOL,
        "source": {
            "core_protocol": CORE_PROTOCOL,
            "journal_head": journal_head,
            "event_count": observation["event_count"],
            "observer_sha256": hashlib.sha256(canonical_bytes(observation)).hexdigest(),
            "evidence_scope": "same-core-replay-and-second-read-only",
            "completeness": "all-currently-reported-fields-not-full-Core-state",
        },
        "observation": observation,
        "links_status": "not-observed",
    }


def validate_export(value: dict) -> dict:
    """Fail closed on schema drift or changed content, without trusting the digest."""
    if type(value) is not dict or set(value) != {
        "protocol", "source", "observation", "links_status"
    } or value["protocol"] != PROTOCOL or value["links_status"] != "not-observed":
        raise BridgeError("Wrong Hugin v2 schema or invented links")
    source = value["source"]
    if type(source) is not dict or set(source) != {
        "core_protocol", "journal_head", "event_count", "observer_sha256",
        "evidence_scope", "completeness"
    }:
        raise BridgeError("Invalid source envelope")
    if (source["core_protocol"] != CORE_PROTOCOL or
        source["evidence_scope"] != "same-core-replay-and-second-read-only" or
        source["completeness"] != "all-currently-reported-fields-not-full-Core-state"):
        raise BridgeError("Unsupported evidence claim")
    if (type(source["observer_sha256"]) is not str or
        HEAD.fullmatch(source["observer_sha256"]) is None):
        raise BridgeError("Invalid observation digest")
    if type(source["journal_head"]) is not str or HEAD.fullmatch(source["journal_head"]) is None:
        raise BridgeError("Invalid journal head")
    observation = normalize_observation(value["observation"])
    if (source["event_count"] != observation["event_count"] or
        observation != value["observation"] or
        hashlib.sha256(canonical_bytes(observation)).hexdigest() != source["observer_sha256"]):
        raise BridgeError("Observation mismatch or noncanonical order")
    return observation


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Read-only full-reported-fields Hugin v2 JSON")
    parser.add_argument("--core", required=True, type=Path)
    parser.add_argument("--world", required=True, type=Path)
    args = parser.parse_args(argv)
    try:
        bridge = CoreBridge(args.core, args.world)
        snapshot = bridge.snapshot()
        head = bridge.require_replay_count(snapshot)
        result = project(snapshot, head)
    except BridgeError as exc:
        print("NEI: " + str(exc), file=sys.stderr)
        return 2
    print(canonical_bytes(result).decode("utf-8"))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
