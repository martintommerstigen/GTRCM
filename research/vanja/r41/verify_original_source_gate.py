#!/usr/bin/env python3
"""R41: immutable-source replay gate; checks prior GTRCM originals, not new physics.

Fetches ten originals from the R41 full branch inventory plus six targeted
follow-up originals, verifies exact Git blob identities, and replays seven
original stdlib programs.
No source files are modified, no empirical data are opened, and no GEN is claimed.
"""
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile

HERE = Path(__file__).resolve().parent
MANIFEST = HERE / "2026-11-11_BRANCH_TIPS_FULL_PAGINATION.json"
NUMPY_BRANCH = "kaja/lokalt-noe-uten-global-verdi-2026-10-18"


def git(*args, timeout=90):
    result = subprocess.run(
        ["git", *args], check=True, capture_output=True, text=True, timeout=timeout
    )
    return result.stdout.strip()


def main():
    manifest = json.loads(MANIFEST.read_text(encoding="utf-8"))
    entries = [b for b in manifest["branches"] if b["original_file_read"]]
    followup = json.loads(
        (HERE / "2026-11-11_FOLLOWUP_ORIGINAL_BLOBS.json").read_text(encoding="utf-8")
    )
    for s in followup["additional_source_bodies"]:
        entries.append({
            "name": s["branch"], "tip_sha": s["tip_sha"],
            "original_file_read": {"path": s["path"], "blob_sha": s["blob_sha"]}
        })
    assert len(entries) == 16, "ten initial + six follow-up original bodies required"
    verified = []
    for entry in entries:
        commit = entry["tip_sha"]
        original = entry["original_file_read"]
        # Immutable commit SHA, not a mutable branch name. Failure is fail-closed.
        git("fetch", "--no-tags", "--depth=1", "origin", commit)
        actual_blob = git("rev-parse", f"{commit}:{original['path']}")
        if actual_blob != original["blob_sha"]:
            raise AssertionError(
                f"blob mismatch for {entry['name']}: {actual_blob} != {original['blob_sha']}"
            )
        data = subprocess.run(
            ["git", "show", f"{commit}:{original['path']}"],
            check=True, capture_output=True, timeout=30
        ).stdout
        verified.append((entry["name"], original["path"], data))
        print(f"PINNED_SOURCE_PASS {entry['name']} {actual_blob}", flush=True)

    # No more network/git operations after this point. Strip checkout credential.
    subprocess.run(
        ["git", "config", "--local", "--unset-all",
         "http.https://github.com/.extraheader"],
        check=False, capture_output=True, text=True
    )

    executed = 0
    skipped_numpy = 0
    documents = 0
    with tempfile.TemporaryDirectory(prefix="gtrcm-r41-") as d:
        for name, path, data in verified:
            if name == NUMPY_BRANCH:
                skipped_numpy += 1
                print(f"NOT_RUN_DEPENDENCY_NUMPY {name}")
                continue
            if path.endswith(".json"):
                obj = json.loads(data)
                assert "GEN" not in obj.get("status", [])
                assert "REP" in obj.get("status", [])
                documents += 1
                print(f"DOCUMENT_JSON_PASS {name}")
                continue
            if not path.endswith(".py"):
                documents += 1
                print(f"DOCUMENT_READ_ONLY {name}")
                continue
            target = Path(d) / (name.replace("/", "_") + ".py")
            target.write_bytes(data)
            # No inherited GitHub token/credentials or network dependencies.
            env = {"PATH": os.environ.get("PATH", ""), "LANG": "C.UTF-8"}
            run = subprocess.run(
                [sys.executable, "-I", str(target)], cwd=d, env=env,
                check=True, capture_output=True, text=True, timeout=75
            )
            if "PASS" not in run.stdout:
                raise AssertionError(f"no explicit PASS marker: {name}")
            executed += 1
            print(f"ORIGINAL_SCRIPT_PASS {name} {run.stdout.strip().splitlines()[-1]}")
    assert (len(verified), executed, skipped_numpy, documents) == (16, 7, 1, 8)
    print("R41_PASS 16 pinned blobs, 7 executed historical stdlib scripts, "
          "1 numpy script source-verified but NOT RUN, 8 documents checked")
    print("EVIDENCE=historical_rep_replay; NOT natural-law GEN or live physics")


if __name__ == "__main__":
    main()
