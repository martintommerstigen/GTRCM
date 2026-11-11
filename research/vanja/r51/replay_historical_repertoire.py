#!/usr/bin/env python3
"""R51: replay three *unchanged* source-pinned historical programs.

This is source provenance and synthetic/model reproducibility, not a new
GTRCM law, not a natural measurement, and not a proof of priority over
uninspected history. Run from a full Git clone with source commits fetched.
"""
from pathlib import Path
import subprocess
import sys
import tempfile

CASES = (
    (
        "Kaja-2026-10-18",
        "a9bd3978826a9f08b8f2e71a6a2e5c5ce9deab9d",
        "research/kaja_historie_genererbarhet/git_core.py",
        "ce40c48a29692784efbe524f3853c4a71f4cebee",
        ("PASS: 128-state conservation", "16->10->4 reachability"),
    ),
    (
        "Andreas-AB6-2026-11-04",
        "9499b18a95f2f70d86a25666de184afd352c9c48",
        "experiments/andreas/2026_11_04/ab6_endogenous_repertoire.py",
        "c685b3c969753893dea653428c5c6c1a29565101",
        ("PASS available local events = 8192",
         "PASS Gamma can contain multiple continuations: non-NEI != JA"),
    ),
    (
        "Kime-R65-2026-11-04",
        "b389eccfa1de99589c158fb91422bcb7b4f40493",
        "experiments/kime/selector_refinement_no_go.py",
        "7fd6298a966068b499c9e7c6db344e6a30946e92",
        ("surjective representation maps checked: 13002",
         "uniform selector fails naturality on: 12854",
         "PASS exact finite counterexample"),
    ),
)

def run(cmd, *, input_bytes=None, timeout=120):
    return subprocess.run(
        cmd, input=input_bytes, capture_output=True, timeout=timeout,
        check=True,
    ).stdout

def main():
    for name, commit, path, expected_blob, markers in CASES:
        source = run(["git", "show", f"{commit}:{path}"])
        blob = run(["git", "hash-object", "--stdin"], input_bytes=source).decode().strip()
        if blob != expected_blob:
            raise AssertionError(f"{name}: source blob {blob} != {expected_blob}")
        with tempfile.TemporaryDirectory(prefix="gtrcm-r51-") as tmp:
            file = Path(tmp) / "historical_original.py"
            file.write_bytes(source)
            output = run([sys.executable, str(file)]).decode("utf-8")
        for marker in markers:
            if marker not in output:
                raise AssertionError(f"{name}: expected {marker!r} missing\n{output}")
        print(f"PASS {name} source_blob={blob} original_program=PASS")
    print("PASS 3/3 original programs, 3/3 exact source blobs")
    print("CLASSIFICATION: tested-simulated / source replay; NOT natural physics")

if __name__ == "__main__":
    main()
