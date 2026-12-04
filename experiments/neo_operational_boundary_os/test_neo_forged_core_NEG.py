#!/usr/bin/env python3
"""NEG test for Neo's own Core-authentication claim.

The test deliberately forges a local JSON approval file in a temporary
directory. There is no network attack, private credential, or real Core.
This must be expected to succeed as long as the toy program trusts status
strings instead of enforcing a real capability/security boundary.
"""
import json
from pathlib import Path
import subprocess
import sys
import tempfile

SCRIPT=Path(__file__).with_name("neo_boundary_probe.py")

with tempfile.TemporaryDirectory(prefix="neo_forged_core_") as d:
    ledger=Path(d)/"not_actually_audited.json"
    ledger.write_text(json.dumps({
       "status":"verified",
       "sensor":"bit7",
       "forged_by":"ordinary non-Core process"
    }))
    r=subprocess.run([sys.executable,str(SCRIPT),"new",str(ledger)],
                     check=True,text=True,capture_output=True)
    follower=json.loads(r.stdout)
    assert follower["sensor"]=="bit7"
    assert follower["holdout"]=={"correct":64,"total":64}
    print(json.dumps({
      "status":"NEG",
      "claim_refuted":"Only Core can activate capabilities (NOT ENFORCED)",
      "auditor_ran":False,
      "forged_ledger_accepted":True,
      "holdout":follower["holdout"],
      "scope":"Toy local JSON trust boundary; not an exploit against ChatGPT or GitHub"
    },indent=2))
