#!/usr/bin/env python3
"""R43: exact-source replay of six historical, *chosen* model programs.

The test checks immutable original Git commit/blob identity and executes
unmodified programs in an isolated temp directory. This is NOT a new physical
prediction, natural measurement, GTRCM GEN, or a check of all branch histories.
"""
from pathlib import Path
import os
import subprocess
import sys
import tempfile

SOURCES = (
    ("teresa_four_counts_14oct",
     "14a76de2189c594f757bbbffc9f41b73df8381d8",
     "research/teresa/2026-10-14_dwell_operational_probes/four_counts_phase_probe_2026-10-14.py",
     "6c1b44fcca016e06c60f57f28eef67f294038d1f",
     ("No drift or acceleration follows from unbiased +/- exit directions.",
      "A and B equal mean clocks and exits, but micro rates: 5.0 1.0")),
    ("teresa_cycles_14oct",
     "fe3d307ec2a3969266aa3d5415b6348595bb6c5a",
     "research/teresa/2026-10-14_dwell_operational_probes/gtrcm_cycles_only_2026_10_14.py",
     "de32b0cadada035bb7206ebadfb347e867993d48",
     ("Cannot infer internal transition count or gravity from cycle ratio alone.",
      "At g=.9 two clocks A and C can have the same cycle count ratio")),
    ("kaja_order_18oct",
     "4f882ff54b35085ec2f84d75a646eeee0abf198e",
     "research/kaja_operativ_orden/git_core.py",
     "1c09d0ce2869f7dca3907e411fe51fc8738bf04c",
     ("PASS: 8 full states", "one-bit external record")),
    ("tuva_clock_metric_21oct",
     "d2b6e85632f7a6d45e605647ee14655da1feed26",
     "experiments/dwell_drift_2026_10_21/tuva_clock_cycle_and_response.py",
     "bc9c3bb283d135004e9c95c9ec5e92705b2d6083",
     ("PASS: Tuva clock and response checks", "metric:")),
    ("vega_two_clock_loss_28oct",
     "1d78156bbd2f717df04c6441c43179826c8b0ba3",
     "experiments/vega/embedded_clock_loss_gauge.py",
     "1242ce47a1327cafa70b3c1d8908034c1cef967e",
     ("PASS: independent third clock breaks gauge: 1/6 vs 2/17",
      "PASS: source-only scaling fails negative control")),
    ("vega_full_world_29oct",
     "a19bc26aec417a4ea7285bc04921a7a1aaf16c40",
     "experiments/vega/2026_10_29_full_world_endogenous_probe_gauge.py",
     "260f69b2cb8c9bb2fe57d8c086908fc9c5663685",
     ("PASS: all 96 full-world states",
      "PASS: full law scaling reference 1/3 -> 1/3; physical *partial* law scaling reference 1/3 -> 1/10")),
)


def git(*args):
    r = subprocess.run(["git", *args], check=True, text=True,
                       capture_output=True, timeout=90)
    return r.stdout.strip()


def main():
    pinned = []
    for name, commit, path, expected_blob, markers in SOURCES:
        git("fetch", "--no-tags", "--depth=1", "origin", commit)
        actual_blob = git("rev-parse", f"{commit}:{path}")
        assert actual_blob == expected_blob, (
            f"{name}: wrong original blob {actual_blob}, expected {expected_blob}"
        )
        data = subprocess.run(["git", "show", f"{commit}:{path}"],
                              check=True, capture_output=True, timeout=40).stdout
        pinned.append((name, data, markers))
        print(f"R43_PIN_PASS {name} {commit} {expected_blob}", flush=True)

    # Remove the checkout's GitHub credential header before any subprocess.
    subprocess.run(["git", "config", "--local", "--unset-all",
                    "http.https://github.com/.extraheader"],
                   check=False, capture_output=True)
    env = {"PATH": os.environ.get("PATH", ""), "LANG": "C.UTF-8",
           "PYTHONHASHSEED": "0", "PYTHONDONTWRITEBYTECODE": "1"}
    with tempfile.TemporaryDirectory(prefix="gtrcm-r43-") as temp:
        for name, data, markers in pinned:
            target = Path(temp) / f"{name}.py"
            target.write_bytes(data)
            result = subprocess.run([sys.executable, "-I", str(target)],
                                    cwd=temp, env=env, text=True,
                                    capture_output=True, timeout=180)
            if result.returncode or not all(m in result.stdout for m in markers):
                raise AssertionError(
                    f"{name}: exit {result.returncode}; "
                    f"stdout={result.stdout[-3000:]} stderr={result.stderr[-3000:]}"
                )
            print(f"R43_MODEL_PASS {name}", flush=True)
    assert len(pinned) == 6
    print("R43_PASS 6/6 immutable original source pins; 6/6 unchanged model replays")
    print("STATUS=tested-simulated only; NOT empirical nature, prospective holdout, or GEN")


if __name__ == "__main__":
    main()
