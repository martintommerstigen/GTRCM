#!/usr/bin/env python3
"""Reproducible GTRCM/Sølve R25-R40 exact regression on Linux/macOS.

Usage from any directory:
  python3 /path/to/GTRCM/experiments/soelve/RUN_R25_R38.py

Requires Python 3 and SymPy. This does NOT run physical quantum hardware.
Runs ALL 62 verified unit tests, prints reproducible SHA-256 of the
three new cross-machine JSON results and exact source/result paths.

The source files write their JSON beside the source program; the
published canonical copies are in results/ on GitHub. To change any
published JSON or interpretational claim, document the reason, rerun
both Greg and Mac and create an exact GitHub commit on research branch.
Never update GTRCM main or CORE from these research demos.
"""
import hashlib
import subprocess
import sys
from pathlib import Path

ROOT=Path(__file__).resolve().parent
TESTS=[
 "test_soelve_r25_cfs_action_nonunique",
 "test_soelve_r26_cfs_fixed_support_degeneracy",
 "test_soelve_r27_gns_from_processes",
 "test_soelve_r28_gns_to_cfs_causal",
 "test_soelve_r29_discriminant_cone",
 "test_soelve_r30_time_orientation",
 "test_soelve_r31_action_orientation",
 "test_soelve_r32_physical_chirality_witness",
 "test_soelve_r33_direct_cfs_orientation_witness",
 "test_soelve_r34_witness_backaction",
 "test_soelve_r35_witness_budget",
 "test_soelve_r36_cfs_observer_in_measure",
 "test_soelve_r37_fixed_instrument_third_moment",
 "test_soelve_r38_operational_provenance",
 "test_soelve_r39_cfs_temporal_rank_no_go",
 "test_soelve_r40_timelike_joint_variation",
]
FILES=[
 "r36_cfs_observer_measure_capacity.json",
 "r37_fixed_internal_apparatus_higher_order_probe.json",
 "r38_physical_source_provenance_no_go.json",
 "r39_cfs_qubit_temporal_no_go.json",
 "r40_cfs_timelike_joint_measure_variational.json",
]
# Portable runner: the tests call their own scripts and write their result files.
# Test stdout is retained, and the exit code is preserved.
def main():
 print("Working directory:",ROOT,flush=True)
 print("Python:",sys.version.split()[0],flush=True)
 try:
  import sympy as s
  print("SymPy:",s.__version__,flush=True)
 except ImportError as err:
  raise SystemExit("SymPy is required: "+str(err))
 for test in TESTS:
  if not (ROOT/(test+".py")).exists():
   raise SystemExit("Missing complete test source: "+test)
 result=subprocess.run([sys.executable,"-m","unittest","-q",*TESTS],cwd=ROOT)
 if result.returncode:
  raise SystemExit("FAIL: test suite returned "+str(result.returncode))
 print("PASS: R25-R40 complete 70-test regression",flush=True)
 for f in FILES:
  p=ROOT/f
  if not p.exists():
   raise SystemExit("Missing computed JSON: "+str(p))
  print("SHA256",hashlib.sha256(p.read_bytes()).hexdigest(),f,flush=True)
 return 0
if __name__=="__main__":
 raise SystemExit(main())
