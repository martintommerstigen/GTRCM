#!/usr/bin/env python3
"""R71 negative: a valid local Skin packet is NOT physical source attestation."""
import argparse,hashlib,json,os,subprocess
from pathlib import Path
def command(*args):
 p=subprocess.run([str(x) for x in args],capture_output=True,text=True,timeout=20)
 if p.returncode:raise RuntimeError(str(args)+p.stderr[-400:])
 return p.stdout
def main():
 p=argparse.ArgumentParser()
 p.add_argument("--base",type=Path,required=True)
 p.add_argument("--exe",type=Path,required=True)
 a=p.parse_args()
 assert not a.base.exists(),"never reuse a prior negative lab"
 a.base.mkdir(parents=True,mode=0o700)
 world=a.base/"world";inbox=a.base/"inbox";key=a.base/"temporary.key"
 key.write_text(os.urandom(32).hex()+"\n")
 key.chmod(0o600)
 nonce1="r71_0123456789abcdef01234567_1792972800"
 nonce2="r71_fedcba9876543210fedcba98_1792972800"
 try:
  command(a.exe,"init-v6",world)
  command(a.exe,"step",world)
  first=json.loads(command(a.exe,"inquiry-status",world))
  assert first["core_inquiry_active"]
  identity=dict(x.split("=",1) for x in command(a.exe,"identity",world).splitlines() if "=" in x)
  recipient=identity["RW0_EFFECTIVE_RECIPIENT_ID"]
  command(a.exe,"queue",inbox,key,recipient,"noaa","spire_1","kp_level",167,nonce1)
  before=(world/"events.rw0").read_bytes()
  assert command(a.exe,"ingest",world,inbox,key).startswith("CORE_INGEST accepted=1")
  after=(world/"events.rw0").read_bytes()
  assert len(after)>len(before)
  decoded=[bytes.fromhex(row.split(b"\t")[2].decode()) for row in after.splitlines() if len(row.split(b"\t"))==4]
  assert any(row.startswith(b"O;unverified;spire_1;kp_level;167;") for row in decoded)
  command(a.exe,"step",world)
  state=json.loads(command(a.exe,"inquiry-status",world))
  assert state["r71_epochs"]==1 and state["external_field"]==0
  for _ in range(10):
   if state["core_inquiry_active"]:break
   command(a.exe,"step",world)
   state=json.loads(command(a.exe,"inquiry-status",world))
  assert state["core_inquiry_active"]
  command(a.exe,"queue",inbox,key,recipient,"noaa","spire_1","kp_level",100,nonce2)
  command(a.exe,"ingest",world,inbox,key)
  command(a.exe,"step",world)
  final=json.loads(command(a.exe,"inquiry-status",world))
  assert final["r71_epochs"]==1 and final["r71_contradictions"]==1
  assert final["r71_disputed_periods"]==1 and final["external_field"]==0
  assert command(a.exe,"verify",world).startswith("PASS")
  print(json.dumps({"result":"R71_NEG_SPOOFED_SKIN_SOURCE_IS_UNVERIFIED",
   "unauthenticated_physical_source_can_enter_tentative_ledger":True,
   "source_claim_demoted_by_Skin":True,
   "later_conflicting_claim_not_overwritten":True,
   "source_conflicts":final["r71_contradictions"],
   "disputed_physical_periods":final["r71_disputed_periods"],
   "unique_periods":final["r71_epochs"],
   "external_field":final["external_field"],
   "source_witness_used":False,
   "needs_independent_source_authentication":True},sort_keys=True))
 finally:key.unlink(missing_ok=True)
if __name__=="__main__":main()
