#!/usr/bin/env python3
"""RustWorld Zero R63: a READ-ONLY, branch-bound NOAA Kp source witness.

Origin: Martin Tømmerstigen's GTRCM; implementation by Neo (GPT-6).
One observed public HTTPS source is NOT an independent instrument signature.
This program never changes RustWorld Core, does not create HMAC authority,
does not contact a remote RustWorld service, and cannot train GPT weights.

Commands:
  python3 noaa_kp_witness.py selftest
  python3 noaa_kp_witness.py record --exe RUSTWORLD_BINARY --world WORLD_DIR --output NEW_DIR
  python3 noaa_kp_witness.py verify --output EXISTING_DIR [--exe BINARY --world WORLD_DIR]

SOURCE is pinned to NOAA SWPC's official observed 3-hour planetary Kp feed.
As per NWS Service Change Notice 26-21, after March 2026 this feed is JSON
objects with fields such as 'time_tag', numeric 'Kp' and 'station_count'.
This code intentionally rejects older array-of-arrays and schema changes.
"""
import argparse
from datetime import datetime, timezone
import hashlib
import json
import math
import os
from pathlib import Path
import re
import subprocess
import urllib.error
import urllib.request

URL = "https://services.swpc.noaa.gov/products/noaa-planetary-k-index.json"
PROTOCOL = "RUSTWORLD_ZERO_NOAA_WITNESS_V1"
MAX_SOURCE_BYTES = 30_000
MAX_AGE_HOURS = 12
HEX64 = re.compile(r"^[a-f0-9]{64}$")
TIME_FMT = "%Y-%m-%dT%H:%M:%S"


def utc_time(text):
    if not isinstance(text, str):
        raise ValueError("missing/invalid NOAA source time")
    try:
        t = datetime.fromisoformat(text.replace("Z", "+00:00"))
    except ValueError as exc:
        raise ValueError("unparseable NOAA timestamp") from exc
    if t.tzinfo is None:
        # SWPC time_tag values are published in UTC without offset.
        t = t.replace(tzinfo=timezone.utc)
    return t.astimezone(timezone.utc)


def summarize(raw):
    if not 0 < len(raw) <= MAX_SOURCE_BYTES:
        raise ValueError("missing/oversized public source")
    rows = json.loads(raw)
    if not isinstance(rows, list) or not 2 <= len(rows) <= 500:
        raise ValueError("unexpected NOAA Kp array")
    times = []
    for row in rows:
        if not isinstance(row, dict):
            raise ValueError("NOAA now requires JSON objects")
        k = row.get("Kp")
        if type(k) not in (int, float) or not math.isfinite(k) or not 0 <= k <= 9:
            raise ValueError("invalid Kp reading")
        times.append(utc_time(row.get("time_tag")))
    if any(a >= b for a, b in zip(times, times[1:])):
        raise ValueError("nonmonotone/duplicate NOAA observations")
    latest = rows[-1]
    stations = latest.get("station_count")
    if type(stations) is not int or not 1 <= stations <= 100:
        raise ValueError("no validated station_count")
    return {
        "first_time_utc": times[0].isoformat(),
        "last_time_utc": times[-1].isoformat(),
        "last_kp": latest["Kp"],
        "last_station_count": stations,
        "rows": len(rows),
    }


def hash_bytes(raw):
    return hashlib.sha256(raw).hexdigest()


def source_fetch():
    class NoRedirect(urllib.request.HTTPRedirectHandler):
        def redirect_request(self, req, fp, code, msg, headers, newurl):
            raise ValueError("redirect rejected: pinned NOAA host required")

    req = urllib.request.Request(URL, headers={"User-Agent": "GTRCM-RustWorldZero-R63/1"})
    opener = urllib.request.build_opener(NoRedirect())
    with opener.open(req, timeout=10) as response:
        # urllib's default HTTPS handler verifies the public TLS certificate.
        if response.geturl() != URL:
            raise ValueError("unexpected final data source")
        raw = response.read(MAX_SOURCE_BYTES + 1)
    summarize(raw)
    return raw


def identities(executable, world):
    result = subprocess.run(
        [str(executable), "identity", str(world)],
        capture_output=True, text=True, timeout=12, check=True,
    )
    fields = {}
    for line in result.stdout.splitlines():
        if "=" in line:
            key, val = line.split("=", 1)
            fields[key] = val
    origin = fields.get("RW0_PUBLIC_GENESIS_ID")
    recipient = fields.get("RW0_EFFECTIVE_RECIPIENT_ID")
    if not origin or not recipient or not HEX64.fullmatch(origin) or not HEX64.fullmatch(recipient):
        raise ValueError("RustWorld identity output invalid")
    return {"genesis_id": origin, "effective_recipient_id": recipient}


def durable_file(path, content):
    # No overwrite, no symlink following and no delegated Core authority.
    flags = os.O_WRONLY | os.O_CREAT | os.O_EXCL
    flags |= getattr(os, "O_NOFOLLOW", 0)
    fd = os.open(path, flags, 0o600)
    with os.fdopen(fd, "wb") as stream:
        stream.write(content)
        stream.flush()
        os.fsync(stream.fileno())


def sync_directory(directory):
    fd = os.open(directory, os.O_RDONLY)
    try:
        os.fsync(fd)
    finally:
        os.close(fd)


def record(executable, world, output):
    if output.exists():
        raise FileExistsError("refusing to overwrite a previous witness directory")
    data = source_fetch()
    values = summarize(data)
    now = datetime.now(timezone.utc)
    age = (now - utc_time(values["last_time_utc"])).total_seconds() / 3600
    if not 0 <= age < MAX_AGE_HOURS:
        raise ValueError(f"data was not recent at acquisition: age hours {age:.2f}")
    identity = identities(executable, world)
    receipt = {
        "protocol": PROTOCOL,
        "source_url": URL,
        "source_kind": "NOAA published 3h planetary Kp series, not direct instrument output",
        "witness_level": "OS-cert-validated HTTPS plus local hash, not NOAA-signed instrument attestation",
        "retrieved_at_utc": now.isoformat(),
        "age_hours_at_acquisition": round(age, 6),
        "data_sha256": hash_bytes(data),
        **identity,
        **values,
        "core_writes": 0,
    }
    output.mkdir(parents=True, mode=0o700)
    durable_file(output / "raw_noaa_kp.json", data)
    durable_file(output / "witness_receipt.json",
                 json.dumps(receipt, indent=2, sort_keys=True).encode() + b"\n")
    sync_directory(output)
    print(json.dumps({"stage": "RECORDED_READ_ONLY", **receipt}, sort_keys=True))
    return receipt


def verify(output, executable=None, world=None):
    raw = (output / "raw_noaa_kp.json").read_bytes()
    receipt = json.loads((output / "witness_receipt.json").read_bytes())
    if receipt.get("protocol") != PROTOCOL or receipt.get("source_url") != URL:
        raise ValueError("unexpected witness source or protocol")
    if receipt.get("core_writes") != 0:
        raise ValueError("cannot claim a read-only source observation")
    if receipt["data_sha256"] != hash_bytes(raw):
        raise ValueError("source raw bytes differ from frozen receipt hash")
    derived = summarize(raw)
    for key, value in derived.items():
        if receipt.get(key) != value:
            raise ValueError(f"derived NOAA content differs in {key}")
    if not HEX64.fullmatch(receipt["genesis_id"]) or not HEX64.fullmatch(receipt["effective_recipient_id"]):
        raise ValueError("invalid world provenance")
    if (executable is None) != (world is None):
        raise ValueError("executable and world must be provided together")
    if executable is not None and identities(executable, world) != {
        "genesis_id": receipt["genesis_id"],
        "effective_recipient_id": receipt["effective_recipient_id"],
    }:
        raise ValueError("witness belongs to a different lineage")
    print(json.dumps({
        "stage": "VERIFIED_OFFLINE_NO_CORE_MUTATION",
        "sha256": receipt["data_sha256"],
        "rows": receipt["rows"],
        "last_time_utc": receipt["last_time_utc"],
        "last_kp": receipt["last_kp"],
        "genesis_id": receipt["genesis_id"],
        "effective_recipient_id": receipt["effective_recipient_id"],
        "limitations": [
            "HTTPS verified with local OS trust store, not NOAA's signed sensor proof",
            "hash proves consistency with this receipt only; both can be modified by a local adversary",
            "no authority to change Core or certify an instrument",
        ],
    }, sort_keys=True))


def selftest():
    fixture = json.dumps([
        {"time_tag": "2026-11-02T00:00:00", "Kp": 1.67, "station_count": 8},
        {"time_tag": "2026-11-02T03:00:00", "Kp": 2.0, "station_count": 8},
    ]).encode()
    assert summarize(fixture)["rows"] == 2
    for bad in [
        fixture.replace(b'"Kp": 2.0', b'"Kp": 20.0'),
        fixture.replace(b"03:00:00", b"00:00:00"),
        json.dumps([["time", "Kp"], ["2026-11-02T00:00:00", 2]]).encode(),
    ]:
        try:
            summarize(bad)
        except ValueError:
            continue
        raise AssertionError("source schema/data corruption unexpectedly accepted")
    assert hash_bytes(fixture) != hash_bytes(fixture + b"\n")
    print('{"stage":"SELFTEST_PASS","negative_controls":4}')


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("mode", choices=["record", "verify", "selftest"])
    parser.add_argument("--exe", type=Path)
    parser.add_argument("--world", type=Path)
    parser.add_argument("--output", type=Path)
    a = parser.parse_args()
    if a.mode == "selftest":
        selftest()
        return
    if a.output is None:
        parser.error("--output is required")
    if a.mode == "record":
        if a.exe is None or a.world is None:
            parser.error("record requires --exe and --world")
        record(a.exe, a.world, a.output)
    else:
        verify(a.output, a.exe, a.world)


if __name__ == "__main__":
    main()
