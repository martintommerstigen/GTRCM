#!/usr/bin/env python3
"""R52 source-pinned reproduction of historical ORIGINALS, not a natural-law test.

Source authors: Kaja (2026-10-18), Andreas (2026-11-04).
No mathematical novelty is claimed; the script enforces historical provenance.
"""
from __future__ import annotations

import hashlib
import subprocess
import sys
import tempfile
from pathlib import Path

# Commit SHA, repository-relative path, Git blob SHA, expected original output.
SOURCES = (
    (
        "Kaja C78 local-vs-global",
        "a009a7eb90f975640bdfab66114574651f2465dc",
        "research/kaja_lokale_kontekster/kjerneprover.py",
        "714da872911f723fd04c8939e5a23673025eee7f",
        "PASS: representational checks only",
    ),
    (
        "Kaja C79 local invariants",
        "bb8decf3af6a90f61c376443093d7b86bd44085c",
        "research/kaja_p14_invarianser/p14_local_invariants.py",
        "81131d650e01bc5c2efe913a6355c7a60c0c9346",
        "PASS: rank, exact reachability, enabledness, boundaries and robustness",
    ),
    (
        "Andreas C80 hidden copies",
        "a3f629280d5ab7ccbe60b8c42aab67283f727f9c",
        "experiments/andreas/2026_11_04/g20_antibuild_no_minimum.py",
        "dfee795109bec582006b70fe4b6d1592ba7c9e1d",
        "PASS behavior-preserving carrier blow-ups = 1536",
    ),
    (
        "Svanhild C82 coupled-law and clock no-go",
        "33d2b376d23937926e7c70e4ab9517b197a40411",
        "experiments/svanhild/2026_10_29_conditional_full_derivation_checks.py",
        "f94d22b2d6794f6b5bdf2d140e4e2f4ce3891baa",
        "ALL PASS (mathematical model only; no fundamental law derived)",
    ),
)


def git(*args: str, data: bytes | None = None) -> bytes:
    return subprocess.run(
        ["git", *args], input=data, stdout=subprocess.PIPE,
        stderr=subprocess.PIPE, check=True, timeout=90
    ).stdout


def verify_blob(data: bytes, expected: str) -> bool:
    return git("hash-object", "--stdin", data=data).decode().strip() == expected


def run() -> None:
    assert len({item[1:4] for item in SOURCES}) == len(SOURCES)
    with tempfile.TemporaryDirectory(prefix="gtrcm-r52-originals-") as tmp:
        for i, (label, commit, path, blob, expected) in enumerate(SOURCES, 1):
            git("cat-file", "-e", commit + "^{commit}")
            source = git("show", commit + ":" + path)
            if not verify_blob(source, blob):
                raise AssertionError(f"{label}: pinned blob SHA mismatch")
            # Negative provenance control: one changed byte MUST be rejected.
            if verify_blob(source + b"\n# altered by negative control\n", blob):
                raise AssertionError(f"{label}: modified source was falsely accepted")
            dest = Path(tmp) / f"historical_{i}.py"
            dest.write_bytes(source)
            proc = subprocess.run(
                [sys.executable, "-B", str(dest)],
                capture_output=True, text=True, timeout=120,
            )
            if proc.returncode != 0 or expected not in proc.stdout:
                raise AssertionError(
                    f"{label}: original failed (exit={proc.returncode})\n"
                    f"stdout={proc.stdout[-1200:]}\nstderr={proc.stderr[-1200:]}"
                )
            print(f"PASS {i}/{len(SOURCES)}: {label}; original commit={commit}; blob={blob}")
    print(f"PASS: {len(SOURCES)}/{len(SOURCES)} pinned original historical programs; {len(SOURCES)}/{len(SOURCES)} altered-byte negatives")
    print("STATUS: tested-simulated / historical reproduction; NO nature-data test")


if __name__ == "__main__":
    run()
