#!/usr/bin/env python3
"""Independent exact Mori-projection check in Selje's 8-state C4 source-meter.
Cross-check with Inger Lise's 28 Oct 7-bit exact Mori/observability and
Truls's third-order physically embedded archive/clock sensitivity.

We assume physical source x in C4, meter m in GF2, reversible CTMC Q_z
with symmetric source conductances and x-sensitive meter flip d_x.
Uniformize with physical-helper scaling 10, T=I+Q/10 (all entries >=0,
symmetric stochastic). Record only meter sign f=(-1)^m; source x remains
physically real but omitted from this chosen observable projection.
R_n=<f,T^n f>_pi. Scalar Mori recursion R_{n+1}=A R_n+
sum_{j=0}^{n-1} M_j R_{n-1-j}, A=R1. All exactly Fraction.

We expect R1 and R2 identical for z=1,3; R3 differs, while
M0=R2-A**2 positive and M1 differs. This is exact conditional
dynamical memory, NOT ontic past container, dissipative GR or GEN.
"""
from fractions import Fraction as F
from pathlib import Path
import json
D=(1,2,4,5)
def generator(z):
 q=[[F(0) for _ in range(8)]for i in range(8)]
 for m in (0,1):
  for x in range(4):
   i=4*m+x
   a,b=(z,4-z) if m==0 else (F(2),F(2))
   right,left=(a,b) if x%2==0 else (b,a)
   for j,r in ((4*m+(x+1)%4,right),(4*m+(x-1)%4,left),(4*(1-m)+x,F(D[x]))):
    q[i][j]+=r;q[i][i]-=r
 assert all(sum(row)==0 for row in q)
 assert all(q[i][j]==q[j][i] for i in range(8) for j in range(8))
 return q
def matvec(A,v):return [sum((a*b for a,b in zip(row,v)),F(0)) for row in A]
def dot(a,b):return sum((x*y for x,y in zip(a,b)),F(0))
def run():
 rows=[]
 for z in (F(1),F(2),F(3)):
  q=generator(z)
  T=[[int(i==j)+q[i][j]/10 for j in range(8)] for i in range(8)]
  assert all(sum(row)==1 for row in T)
  assert all(x>=0 for row in T for x in row)
  f=[F(-1 if i>=4 else 1) for i in range(8)]
  v=f
  R=[]
  for n in range(9):
    R.append(dot(f,v)/8)
    v=matvec(T,v)
  assert R[0]==1
  A=R[1]
  M=[]
  # recurrence: R_{n+1}=A*R_n+sum_{j=0}^{n-1}M_j*R_{n-1-j}
  for n in range(1,8):
   next_M=R[n+1]-A*R[n]
   for j in range(n-1):
    next_M-=M[j]*R[n-1-j]
   M.append(next_M)
  assert M[0]==F(1,10)
  assert A==F(2,5) and R[2]==F(13,50)
  rows.append({"z":str(z),"exact_R_0_through8":[str(x) for x in R],
     "exact_M0_through6":[str(x) for x in M],
     "A":str(A),"R3":str(R[3]),"M1":str(M[1])})
  print("PASS z",z,"A",A,"R2",R[2],"R3",R[3],
        "M0",M[0],"M1",M[1],flush=True)
 assert rows[0]["exact_R_0_through8"][:3]==rows[2]["exact_R_0_through8"][:3]
 assert rows[0]["R3"]!=rows[2]["R3"]
 assert rows[0]["M1"]!=rows[2]["M1"]
 # For fixed physical generator Q(z) affine in z, the 3-step
 # response <f,(I+Q(z)/10)^3f> has polynomial degree <= 3.
 # Four distinct exact z rational evaluations prove an expression,
 # fifteen distinct checks here are redundant independent witnesses.
 for k in range(1,16):
  z=F(k,4);q=generator(z)
  T=[[int(i==j)+q[i][j]/10 for j in range(8)] for i in range(8)]
  f=[F(-1 if i>=4 else 1) for i in range(8)]
  v=f
  for j in range(3):v=matvec(T,v)
  R3=dot(f,v)/8
  assert R3==(F(122)+9*z)/1000,(z,R3)
 out={"status":["SRC","REP","DER","DEM","NEG","OPEN"],
 "source":"Independent exact Selje C4xK2 computation, compared to Inger Lise 28 Oct exact Mori-kernel and Truls third-order same-static-law distinction.",
 "physical_micro_ensemble":"8-state symmetric source-meter CTMC; all source+meter states retained in T, only the chosen reporter observable f=(-1)^m projected.",
 "uniformization":"T=I+Q/10, stochastic, symmetric, positive diagonal; 10 is an arbitrary modeling event normalization, NOT a physical absolute clock",
 "mori_kernel":"R_(n+1)=A*R_n+sum_(j=0..n-1) M_j R_(n-1-j), A=R1",
 "invariant_R1_R2":"R1=2/5, R2=13/50, M0=1/10 for all tested z",
 "closed_R3_family":"R3(z)=(122+9z)/1000; M1(z)=(-22+9z)/1000",
 "polynomial_identity_proof":"Q(z) affine implies R3(z) polynomial degree at most 3; 15 exact distinct rational parameter evaluations certify the stated identity on the whole family.",
 "distinct_R3_M1":True,"results":rows,
 "limits":["Selected C4, GF2-meter, detailed-balanced rates and discrete uniformization assumed, not generated from P0-P11.",
 "The projected meter is not the only possible physically accessible probe; an observer can enrich its register.",
 "This is mathematically standard Mori memory and not a claim that subjective experienced history exists as a separate physical container.",
 "No measurement collapse, Einstein, Born, gauge or universal constants selected."]}
 file=Path(__file__).with_name("2026_10_28_embedded_mori_cross_check_results.json")
 file.write_text(json.dumps(out,indent=2))
 print("PASS exact 8-state memory recurrence and physically coupled 3rd-order separation; SAVED",file)
if __name__=="__main__":run()
