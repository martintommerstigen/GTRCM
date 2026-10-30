#!/usr/bin/env python3
"""Single-packet, bounded 525 Skin -> Greg/Hugin 4.5 wire receipt.

This does not run or impersonate Hugin's renderer. It safely checks the
historical 32-byte frame with an aligned Python struct decoder.
"""
import datetime
import hashlib
import json
import math
from pathlib import Path
import socket
import struct

FOLDER = Path(__file__).resolve().parent


def receive_once(timeout=300):
    with socket.socket(socket.AF_INET, socket.SOCK_DGRAM) as sock:
        sock.bind(("0.0.0.0", 52529))
        sock.settimeout(timeout)
        print("READY 525-wire32 on UDP/52529 (one packet only)", flush=True)
        raw, peer = sock.recvfrom(1024)
    if len(raw) != 32:
        raise ValueError(f"Expected exact 32 bytes; got {len(raw)}")
    f = struct.unpack("<8f", raw)
    if not all(math.isfinite(x) for x in f):
        raise ValueError("Nonfinite float")
    if not math.isclose(math.hypot(f[0], f[1]), 1.0, abs_tol=1e-4):
        raise ValueError("Invalid projected planar position")
    if not all(-0.001 <= x <= 1.001 for x in (f[2], f[5], f[6], f[7])):
        raise ValueError("Unbounded observation")
    now = datetime.datetime.now(datetime.timezone.utc)
    stamp = now.strftime("%Y%m%dT%H%M%SZ")
    payload = {
        "status": "PASS",
        "when_utc": now.isoformat(),
        "source_ipv4": peer[0],
        "bytes": len(raw),
        "sha256": hashlib.sha256(raw).hexdigest(),
        "float32_le": list(f),
        "format": "Hugin 4.5, 32-byte, little-endian, no source id",
        "scope": "One-way Skin observability, NOT actual Hugin GUI or return path",
    }
    FOLDER.joinpath(f"{stamp}.bin").write_bytes(raw)
    FOLDER.joinpath(f"{stamp}.json").write_text(
        json.dumps(payload, indent=2, ensure_ascii=False) + "\n"
    )
    print(json.dumps(payload, ensure_ascii=False), flush=True)


if __name__ == "__main__":
    receive_once()
