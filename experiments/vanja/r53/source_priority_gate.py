#!/usr/bin/env python3
"""R53: pin exact historical Git originals; NOT a natural-physics experiment.

Requires a checkout with authorized GitHub origin access. All checks are read-only.
"""
from __future__ import annotations

import argparse
import datetime as dt
import subprocess
import sys
from pathlib import Path

# (label, original commit, path, expected Git blob, UTC committer date, text anchors)
SOURCES = [
    (
        "11 Oct direct Markov strong lumpability",
        "89f9938df8e2362aba799c3d7cfac67ad5293e7a",
        "notes/2026-10-11_same_first_probe_hidden_history.md",
        "a063f3953e69fc2f09c8fee24bf5d717a533a068",
        "2026-10-11T08:46:33+00:00",
        ("sterk lumpabilitet", "passiv"),
    ),
    (
        "Eira E7 secondary summary",
        "1d1988e79c0b5074d3438d9b4f2fd29b4235e45d",
        "GTRCM_HELHET/01_UTLEDNINGER_OG_NEGATIVE_RESULTATER.md",
        "54cd0c3e921a511b270c9dfb1931a2d039e8ae98",
        "2026-10-13T12:58:42+00:00",
        ("E7", "kongruens"),
    ),
    (
        "Sigrid physical internal meter",
        "f2e45e26f5ddb9c3994a820704cb742120ff69bf",
        "experiments/internal_meter/README.md",
        "9f740aae29133ef8d78a13c00629c9db86b67459",
        "2026-10-13T17:16:50+00:00",
        ("Intern måler", "d e/d m"),
    ),
    (
        "Kaja composed probes with preparation limitation",
        "679ffd090cf49de937d5cb0f4c2e460fdab03fbc",
        "experiments/kaja_probevekst/README.md",
        "340685f00a3652d2a94930b9b87e7a0823ed96dc",
        "2026-10-17T22:33:23+00:00",
        ("operativ ekvivalens", "forberedelser"),
    ),
    (
        "Kaja prediction/control fibers and physical probe",
        "408f84fe6523ab097c97787b7cb2f604c33b2034",
        "research/2026-10-19-kaja-two-bridges.md",
        "5142e5ff6402d67c9b5f87f0e6d47ec2a6575777",
        "2026-10-19T12:34:31+00:00",
        ("fiberkriteriet", "post-probe"),
    ),
    (
        "Hedda strong Markov lumpability",
        "c3adbecff6d3c3579f30261afd3e9de239e06f67",
        "research/hedda/2026-10-25_full_fysisk_utledning_status.md",
        "d6c81f1e96d8cb8e6cc64544ee584d1addaec815",
        "2026-10-25T22:57:30+00:00",
        ("lumpability", "Eira"),
    ),
    (
        "Hedda H8 quantum preparation congruence",
        "98f40e3e9c78e5b2994fda75df18ad651ecf64c2",
        "research/hedda/2026-10-26_h8_vanja_h6_komplett_observator_kongruens.md",
        "17e5ef83d328c538e93da41cfcb3dfa8d2cea25e",
        "2026-10-26T21:00:47+00:00",
        ("hvis og bare hvis", "Tr_M"),
    ),
    (
        "Selje continuous/generator regime closure",
        "4a96995c7df9baed37a866e015844fc46f014da6",
        "research/selje/2026-10-28_law_selection/REGIME_CLOSURE_HORSEHEAD_BRIDGE.md",
        "554594b43ad4c7077b4e6845bb16efbfbea69847",
        "2026-10-28T19:23:16+00:00",
        ("D\\pi(x)", "\\mathcal L"),
    ),
    (
        "Svanhild later synthesis",
        "33d2b376d23937926e7c70e4ab9517b197a40411",
        "research/svanhild/2026-10-29_FULL_GTRCM_INDIVIDUATION_AUDIT.md",
        "eacc73e9a09dedb920c9dc847251b617131adb63",
        "2026-10-29T11:29:40+00:00",
        ("lumpabilitet", "sykluslengder"),
    ),
]


def git(*args: str, input_bytes: bytes | None = None) -> bytes:
    result = subprocess.run(
        ["git", *args],
        input=input_bytes,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        check=True,
    )
    return result.stdout


def blob_sha(content: bytes) -> str:
    return git("hash-object", "--stdin", input_bytes=content).decode("ascii").strip()


def verify_content(content: bytes, expected_sha: str, markers: tuple[str, ...]) -> None:
    observed = blob_sha(content)
    if observed != expected_sha:
        raise AssertionError(f"blob mismatch: expected {expected_sha}, got {observed}")
    decoded = content.decode("utf-8")
    for marker in markers:
        if marker not in decoded:
            raise AssertionError(f"missing source anchor: {marker!r}")


def offline_self_test() -> None:
    assert len(SOURCES) == 9
    assert len({s[1] for s in SOURCES}) == len(SOURCES)
    dates = [dt.datetime.fromisoformat(s[4]) for s in SOURCES]
    assert dates == sorted(dates), "chronology out of order"
    assert all(d.tzinfo is not None for d in dates)
    original = b"controlled-source-integrity\n"
    actual = blob_sha(original)
    verify_content(original, actual, ("source",))
    try:
        verify_content(original + b"tamper", actual, ("source",))
    except AssertionError:
        pass
    else:
        raise AssertionError("tampered bytes were accepted")
    print("OFFLINE SELFTEST PASS: chronology, uniqueness, exact blob and tamper rejection")


def verify_originals() -> None:
    git("rev-parse", "--is-inside-work-tree")
    dates = []
    for label, commit, path, expected_sha, date, markers in SOURCES:
        try:
            git("cat-file", "-e", f"{commit}^{{commit}}")
        except subprocess.CalledProcessError:
            git("fetch", "--no-tags", "--depth=1", "origin", commit)
        content = git("show", f"{commit}:{path}")
        verify_content(content, expected_sha, markers)
        observed_date = git("show", "-s", "--format=%cI", commit).decode("ascii").strip()
        parsed = dt.datetime.fromisoformat(observed_date)
        if parsed != dt.datetime.fromisoformat(date):
            raise AssertionError(f"{label}: unexpected commit date {observed_date}")
        dates.append(parsed)
        print(f"PASS {label}: {expected_sha} @ {observed_date}")
    if dates != sorted(dates):
        raise AssertionError("historical precedence changed")
    print(f"SOURCE PRIORITY PASS: {len(SOURCES)}/{len(SOURCES)} original Git blobs; 1 tamper negative control")


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--offline-selftest", action="store_true")
    args = parser.parse_args()
    try:
        offline_self_test()
        if not args.offline_selftest:
            verify_originals()
    except (AssertionError, subprocess.CalledProcessError, UnicodeError) as exc:
        print(f"FAIL: {exc}", file=sys.stderr)
        sys.exit(1)
