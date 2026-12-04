#!/usr/bin/env python3
"""Physically embodied comparator/reporter/controller; no free analyst decoding.
Two reversible interventions can eliminate same mismatch by different changes.
Selected bit gates, prepared z and k, and action order are all REP.
"""
import itertools,json
from pathlib import Path
S=list(itertools.product((0,1),repeat=6))
def error(s):
 x,r,m,c,z,k=s
 return x^r^c
def go(s,mode):
 x,r,m,c,z,k=s
 z1=z^m
 m1=m^x^r
 k1=k^c^m1^z1
 if mode=="self":
  c1=c^k1; x1=x
 else:
  x1=x^k1;c1=c
 return x1,r,m1,c1,z1,k1
def undo(o,mode):
 xp,r,mp,cp,zp,kp=o
 if mode=="self":
  x=xp;c=cp^kp
 else:
  x=xp^kp;c=cp
 m=mp^x^r
 z=zp^m
 k=kp^c^mp^zp
 return x,r,m,c,z,k
def main():
 out={}
 for mode in ("self","world"):
  dest=[go(s,mode) for s in S]
  assert len(set(dest))==64
  assert all(undo(go(s,mode),mode)==s for s in S)
  prep=[(x,r,m,c,0,0) for x,r,m,c in itertools.product((0,1),repeat=4)]
  for s in prep:
   t=go(s,mode)
   assert t[5]==error(s)
   assert error(t)==0
  flips=sum(go(s,mode)[0]!=s[0] for s in prep)
  selfchanges=sum(go(s,mode)[3]!=s[3] for s in prep)
  out[mode]=dict(all_64_worlds_reversible=True,prepared_worlds=16,
    calibrated_after_all_prepared=True,
    source_bit_changes=flips,comparator_changes=selfchanges,
    report_k_identifies_initial_mismatch=True)
  print(mode,flips,selfchanges)
 assert out["self"]["source_bit_changes"]==0
 assert out["self"]["comparator_changes"]==8
 assert out["world"]["source_bit_changes"]==8
 assert out["world"]["comparator_changes"]==0
 result={"status":["REP","DER","DEM","NEG","OPEN"],"results":out,
 "fact":"both repair actions end in matching source and reference",
 "difference":"self changes c; world changes x; both fully reversible"}
 path=Path(__file__).with_name("physical_decoder_two_repairs_results.json")
 path.write_text(json.dumps(result,indent=2))
 print("PASS 64 reversible worlds and 16 prepared checks each")
 print("SAVED",path)
if __name__=="__main__":main()
