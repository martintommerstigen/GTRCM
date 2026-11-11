#!/usr/bin/env python3
"""R42 historical priority gate: replay original programs, never a new GEN claim.

This verifies five exact Git object identities at their original dated commits
and executes those historical programs in isolated temporary directories.
No data fitting, physical holdout, private source, or new physics is involved.
"""
from pathlib import Path
import os
import json
import subprocess
import sys
import tempfile

SOURCES = (
    ("kaja_access_17oct", "1981eebc7dc46c86578e46dd8cb4dc88f72f5990",
     "experiments/kaja_virksom_historie/virksom_historie.py",
     "afeb1609d86e7e9021e1e57ae470f6478511689d", "PASS"),
    ("kaja_probe_17oct", "1fac26eb17f9ee91228afe9325c77ed1bc9a2a29",
     "experiments/kaja_probevekst/probevekst.py",
     "4be3e12a0202af357acee7251ae3d5e944bdea45", "ALL CHECKS PASS"),
    ("selje_roles_27oct", "3062fc8d1db22a15da138e859176f88bdd66faf2",
     "research/selje/2026-10-27_full_physics_observer_in_reality/process_idempotent_roles.py",
     "b3277f1fda28e5b33fa59030d2147b11bc424994", "PASS"),
    ("tiril_closed_loop_12oct", "238ca9b848d93886ff714d7f9d1735d58740420d",
     "prototypes/525-minimal-brain-senses-v1/experiments/katteluka_reproduce.py",
     "33076ff3be152f8f83ed99022b2b11de3757203b",
     '"unperturbed_replay_exact": true'),
    ("andreas_carrier_4nov", "6ad3ddf024d5d1ecabb18ff8e885bc35af3e9945",
     "experiments/andreas/2026_11_04/g22_endogenous_distinction_carrier.py",
     "78aa16822668ad119c566ecbd5dda2d127431f5f", "PASS"),
)

def git(*args):
    result = subprocess.run(["git", *args], check=True, capture_output=True,
                            text=True, timeout=90)
    return result.stdout.strip()

def main():
    originals = []
    for label, commit, path, blob, marker in SOURCES:
        git("fetch", "--no-tags", "--depth=1", "origin", commit)
        found = git("rev-parse", f"{commit}:{path}")
        if found != blob:
            raise AssertionError(f"{label}: blob mismatch {found} != {blob}")
        data = subprocess.run(["git", "show", f"{commit}:{path}"],
                              check=True, capture_output=True, timeout=40).stdout
        originals.append((label, data, marker))
        print(f"PINNED_ORIGINAL_PASS {label} {commit} {blob}", flush=True)
    # No more network access; do not propagate GitHub checkout credentials.
    subprocess.run(["git", "config", "--local", "--unset-all",
                    "http.https://github.com/.extraheader"],
                   check=False, capture_output=True, text=True)
    env = {"PATH": os.environ.get("PATH", ""), "LANG": "C.UTF-8",
           "PYTHONHASHSEED": "0"}
    with tempfile.TemporaryDirectory(prefix="gtrcm-r42-") as temp:
        for label, data, marker in originals:
            target = Path(temp) / f"{label}.py"
            target.write_bytes(data)
            run = subprocess.run([sys.executable, "-I", str(target)],
                                 cwd=temp, env=env, capture_output=True,
                                 text=True, timeout=180)
            if run.returncode or marker not in run.stdout:
                raise AssertionError(f"{label} failed: exit={run.returncode}\n"
                                     f"stdout={run.stdout[-3000:]}\n"
                                     f"stderr={run.stderr[-3000:]}")
            if label == "tiril_closed_loop_12oct":
                metrics = json.loads(run.stdout)
                assert metrics["unperturbed_replay_exact"] is True
                assert metrics["closed_loop_motor_block_next_core_max_difference"] > 0
                assert metrics["replay_motor_block_next_core_max_difference"] == 0
            print(f"HISTORICAL_MODEL_PASS {label} {marker}", flush=True)
    assert len(originals) == 5
    print("R42_PASS 5/5 original commit/blob identities; 5/5 original stdlib scripts")
    print("STATUS=historical REP/DER/DEM replay; NOT physical measurement, GEN, or holdout")

if __name__ == "__main__":
    main()
