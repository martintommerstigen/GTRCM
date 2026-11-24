#!/usr/bin/env python3
"""Verify and optionally restore one historical, sanitized Rolf knowledge seed.

No network, ChatGPT calls, external effects or message sending. Data cannot
grant transport rights or authenticate a conversation. Python stdlib only.
"""
from __future__ import annotations
import argparse
import base64
import hashlib
import json
import os
from pathlib import Path
import re
import zlib

ARCHIVE = Path(__file__).with_name("2026-11-22_portable_seed.gz.b64.txt")
RAW_SHA256 = "b3b11f5bc242ab167f71d8ae2c0aa01300241f35b68de9c126f20fea9445588d"
GZIP_SHA256 = "5a7c63be4a87732b1ea907d4f130b83c70eb633174fbff1bc8ef617e1ee8cfb4"
MAX_PACKAGE_BYTES = 40000
MAX_COMPRESSED_BYTES = 30000
MAX_UNCOMPRESSED_BYTES = 100000
FIELDS = ("ROLF_SOURCE", "SHA256_RAW", "SHA256_GZIP", "GZIP_BASE64")
EXPECTED_PRIVACY = (
    "No private personal-conversation hints, no original chat transcripts, "
    "no credentials."
)
EXPECTED_BOUNDARY = (
    "No message-sending capability, no production permission or automated "
    "ChatGPT wake is granted by this file."
)


def sha(value):
    return hashlib.sha256(value).hexdigest()


def parse_package(blob):
    if not isinstance(blob, bytes) or len(blob) > MAX_PACKAGE_BYTES:
        raise ValueError("capsule size or type invalid")
    try:
        lines = blob.decode("ascii").splitlines()
    except UnicodeDecodeError as exc:
        raise ValueError("capsule is not ASCII") from exc
    data = {}
    for line in lines:
        if "=" not in line:
            raise ValueError("malformed capsule line")
        k, v = line.split("=", 1)
        if k not in FIELDS or k in data or not v:
            raise ValueError("unknown, repeated or empty capsule field")
        data[k] = v
    if tuple(data) != FIELDS:
        raise ValueError("missing or reordered capsule fields")
    if data["ROLF_SOURCE"] != "ROLF_PORTABLE_SEED_20261122.json":
        raise ValueError("unexpected recovery capsule name")
    if data["SHA256_RAW"] != RAW_SHA256:
        raise ValueError("unexpected raw source anchor")
    if data["SHA256_GZIP"] != GZIP_SHA256:
        raise ValueError("unexpected compressed source anchor")
    if len(data["GZIP_BASE64"]) > MAX_COMPRESSED_BYTES * 4 // 3 + 4:
        raise ValueError("oversized base64 payload")
    try:
        compressed = base64.b64decode(data["GZIP_BASE64"], validate=True)
    except (ValueError, base64.binascii.Error) as exc:
        raise ValueError("base64 integrity error") from exc
    if len(compressed) > MAX_COMPRESSED_BYTES:
        raise ValueError("oversized compressed payload")
    if sha(compressed) != GZIP_SHA256:
        raise ValueError("compressed source checksum mismatch")
    return compressed


def bounded_gzip_decompress(data):
    dec = zlib.decompressobj(wbits=16 + zlib.MAX_WBITS)
    try:
        raw = dec.decompress(data, MAX_UNCOMPRESSED_BYTES + 1)
        if len(raw) > MAX_UNCOMPRESSED_BYTES or dec.unconsumed_tail:
            raise ValueError("compressed content exceeds recovery size cap")
        raw += dec.flush()
    except zlib.error as exc:
        raise ValueError("compressed stream invalid") from exc
    if len(raw) > MAX_UNCOMPRESSED_BYTES:
        raise ValueError("uncompressed content too large")
    if not dec.eof or dec.unused_data:
        raise ValueError("incomplete or concatenated gzip stream")
    return raw


def inspect_data(raw):
    if sha(raw) != RAW_SHA256:
        raise ValueError("historical raw digest mismatch")
    try:
        doc = json.loads(raw)
    except (UnicodeDecodeError, ValueError) as exc:
        raise ValueError("invalid historical seed JSON") from exc
    if not isinstance(doc, dict) or set(doc) != {
        "integrity_note", "payload", "payload_sha256"
    }:
        raise ValueError("unexpected seed wrapper")
    payload = doc["payload"]
    if not isinstance(payload, dict):
        raise ValueError("unexpected payload type")
    canonical = json.dumps(
        payload, ensure_ascii=False, sort_keys=True, separators=(",", ":")
    ).encode("utf-8")
    if sha(canonical) != doc["payload_sha256"]:
        raise ValueError("embedded integrity check failed")
    for name, expected in {
        "schema": "rolf.portable_memory/1",
        "scope": "PRIVATE_GTRCM_NAVIGATION_ONLY",
        "status": "SOURCE_CHECKED_AT_EXPORT_PROVISIONAL_NOT_RATIFIED",
        "privacy_boundary": EXPECTED_PRIVACY,
        "transport_boundary": EXPECTED_BOUNDARY,
    }.items():
        if payload.get(name) != expected:
            raise ValueError("unexpected historical boundary: " + name)
    if not isinstance(payload.get("contents"), dict):
        raise ValueError("missing seed contents")
    topics = payload["contents"].get("topics")
    cards = payload["contents"].get("source_cards")
    if not isinstance(topics, list) or not isinstance(cards, list):
        raise ValueError("missing research source catalog")
    if len(topics) != 8 or len(cards) != 10:
        raise ValueError("unrecognized historical source-card counts")
    return {
        "schema": "rolf.recovery.verified_historical_seed/1",
        "raw_sha256": sha(raw),
        "raw_bytes": len(raw),
        "topic_count": len(topics),
        "source_card_count": len(cards),
        "historical_only": True,
        "complete_original_sources_included": False,
        "chatgpt_model_continuity_proven": False,
        "message_sending_authorized": False,
        "independent_source_attestation": False,
    }


def check(archive=ARCHIVE):
    raw = bounded_gzip_decompress(parse_package(Path(archive).read_bytes()))
    return raw, inspect_data(raw)


def restore(output, archive=ARCHIVE):
    raw, result = check(archive)
    output = Path(output)
    if output.is_symlink():
        raise ValueError("cannot restore through symlink")
    # Caller chooses destination. No file replacement, symlink following, or
    # directory creation: the operation is explicit and limited to one file.
    fd = os.open(output, os.O_WRONLY | os.O_CREAT | os.O_EXCL |
                 getattr(os, "O_NOFOLLOW", 0), 0o600)
    try:
        with os.fdopen(fd, "wb") as stream:
            stream.write(raw)
            stream.flush()
            os.fsync(stream.fileno())
    except BaseException:
        try:
            output.unlink()
        except OSError:
            pass
        raise
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("action", choices=("verify", "restore"))
    parser.add_argument("--archive", type=Path, default=ARCHIVE)
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    if args.action == "verify":
        if args.output:
            parser.error("--output is only valid for restore")
        _, result = check(args.archive)
    else:
        if not args.output:
            parser.error("restore requires an explicit --output path")
        result = restore(args.output, args.archive)
    print(json.dumps(result, ensure_ascii=False, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
