#!/usr/bin/env python3
"""Cross-sector Onsager/spectral response of the SAME reciprocal finite
source-archive-clock generator. Exact rational derivatives up to order 8.
No privileged external observer: the two observables are actual token
occupancy and physically prepared clock bit. The derivative parameter
belongs to the mathematical chosen CTMC, not ontic time.
"""
from fractions import Fraction
import json
from reciprocal_observer_holonomy_law_family import All,Ix,local_events
N=len(All)
def L(vec,eta):
 out=[]
 for st in All:
  old=vec[Ix[st]]
  out.append(sum((rate*(vec[Ix[dest]]-old) for dest,rate,k in local_events(st,eta)),Fraction(0)))
 return out
def avg(f,g):return sum((x*y for x,y in zip(f,g)),Fraction(0))/N
def seq(f,g,eta,n):
 val=g[:];coeff=[]
 for k in range(n+1):
  coeff.append(avg(f,val));val=L(val,eta)
 return coeff
def main():
 source=[Fraction(1 if p==0 else 0)-Fraction(1,4) for p,m,c in All]
 clock=[Fraction(c)-Fraction(1,2) for p,m,c in All]
 edge12=[Fraction((m>>3)&1)-Fraction(1,2) for p,m,c in All]  # E[3]=(1,2) K4
 results={}
 for eta in (0,1,2):
  a=seq(source,clock,eta,8)
  b=seq(clock,source,eta,8)
  assert a==b
  c=seq(edge12,clock,eta,6)
  d=seq(clock,edge12,eta,6)
  assert c==d
  assert a[0]==0 and a[1]==0
  assert a[2]==Fraction(9,10), (eta,a)
  assert b[2]==Fraction(9,10)
  results[str(eta)]=dict(source_clock=[str(z) for z in a], edge12_clock=[str(z) for z in c])
  print('PASS eta',eta,'d0..8 source-clock',a,'edge-clock d0..6',c,flush=True)
 assert len(set(results[str(i)]['source_clock'][3] for i in (0,1,2)))==3
 dest='/home/martin/Dokumenter/GTRCM_Truls_2026_10_28/mutual_observer_exact_cross_response.json'
 with open(dest,'w') as f:json.dump(results,f,indent=2)
 print('PASS exact Onsager reciprocity and same quadratic curvature but different higher physical cross response; SAVED',dest)
if __name__=='__main__':main()
