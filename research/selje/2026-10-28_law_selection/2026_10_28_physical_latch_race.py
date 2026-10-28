#!/usr/bin/env python3
"""Explicit physical latch for first meter-vs-clock event in C4 source model.
Previously analytical first-passage result is NOT an autonomous reporter.
Now chosen physically prepared winner register w in {0,1,2}, where
0=unresolved, 1=meter first, 2=clock first. m and k are physical bits.
After first event the race gate disables both clocks, leaving w fixed.
This is an ADDITIONAL physical intervention, not detailed-balanced
reversible free dynamics; no resource ledger for preparation or reset.
"""
from fractions import Fraction as F
from pathlib import Path
import json,itertools
d=(1,2,4,5)
def transitions(state,z):
 x,m,k,w=state
 a,b=F(z),F(4)-F(z)
 right,left=(a,b) if x%2==0 else (b,a)
 out=[((x+1)%4,m,k,w,right),((x-1)%4,m,k,w,left)]
 if w==0:
  assert m==0 and k==0
  out.append((x,1,0,1,F(d[x])))
  out.append((x,0,1,2,F(1)))
 # Once physically latched the clocks don't alter the outcome.
 return [(tuple(v[:4]),v[4]) for v in out]
def solve(z):
 # E_x = probability w=1 when starting (x,0,0,0).
 A=[];B=[]
 for x in range(4):
  row=[F(0)]*4;success=F(0);rate=F(0)
  for to,r in transitions((x,0,0,0),z):
   rate+=r
   if to[3]==0:row[to[0]]-=r
   elif to[3]==1:success+=r
   else:assert to[3]==2
  row[x]+=rate
  A.append(row);B.append(success)
 for k in range(4):
  i=next(i for i in range(k,4) if A[i][k])
  A[k],A[i]=A[i],A[k];B[k],B[i]=B[i],B[k]
  f=A[k][k]
  A[k]=[x/f for x in A[k]];B[k]/=f
  for i in range(4):
   if i!=k:
    c=A[i][k]
    A[i]=[v-c*w for v,w in zip(A[i],A[k])]
    B[i]-=c*B[k]
 return B
def main():
 out=[]
 for z in (F(1,4),F(1),F(2),F(3),F(15,4)):
  for x in range(4):
   for (m,k,w) in ((0,0,0),(1,0,1),(0,1,2)):
    state=(x,m,k,w)
    nxt=transitions(state,z)
    assert sum(r for _,r in nxt)>0
    assert all(r>0 for _,r in nxt)
    if w: assert all(y[3]==w for y,_ in nxt)
    if not w:assert any(y[3]==1 for y,_ in nxt) and any(y[3]==2 for y,_ in nxt)
  ps=solve(z)
  zf=float(z)
  expected=3*(47*zf*zf-163*zf-470)/(191*zf*zf-728*zf-2068)
  assert abs(float(ps[0])-expected)<1e-12
  out.append(dict(z=str(z),exact_physical_latch_probability=str(ps[0]),decimal=float(ps[0])))
 assert out[1]["exact_physical_latch_probability"]=="1758/2605"
 assert out[3]["exact_physical_latch_probability"]=="1608/2533"
 p=Path(__file__).with_name("2026_10_28_physical_latch_race_results.json")
 p.write_text(json.dumps({"status":["REP","DER","DEM","NEG","OPEN"],
 "physical_state":"(x,m,k,w): four source positions, internal meter and clock bits, prepared 3-state physical winner register",
 "physical_gate":"Only first clock or meter event latches winner; after latch source continues but recording cannot be overwritten",
 "difference_from_original":"Original equilibrium source-meter generator was detailed balanced; physically latched intervention changes full dynamics, so detailed balance not claimed DURING probe.",
 "direct_reproduction_of_previous_first_passage_formula":True,
 "factors_not_derived":"physical latch capacity, prep, energy, accessibility, dynamical hazards, actual agency",
 "checks":out},indent=2))
 print("PASS 60 fully specified physical source, meter, clock, latch states; exact absorbed probabilities",out)
 print("SAVED",p)
if __name__=="__main__":main()
