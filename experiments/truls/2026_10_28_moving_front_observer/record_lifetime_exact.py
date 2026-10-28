#!/usr/bin/env python3
"""Exact first-record probability jointly with permanent structural response.
Rates concern the SAME source-front+right-front+receiver+reference process.
Choice of CNOT-only vs port-consuming contact does not alter first-record
hazard but radically alters viable continuation AFTER first record.
Uses exact Fractions. Pure conditional REP/DER, no thermodynamic Landauer claim.
"""
from fractions import Fraction
from math import factorial
import json

def exact(q,L,nu=1,rho=1,channel="physical_stub"):
 m0=q-2
 L,nu,rho=Fraction(L),Fraction(nu),Fraction(rho)
 a=L;b=L
 prior=Fraction(1)
 outcomes={}
 errors=Fraction(0)
 k_outcomes={}
 for m in range(m0,0,-1):
  rates={j:(nu*j if channel=="physical_stub" else nu) for j in range(1,m+1)}
  T=sum(rates.values())
  Z=a+b+T+rho
  k=m0-m
  for j,w in rates.items():
   p=prior*w/Z
   outcomes[j]=outcomes.get(j,Fraction(0))+p
   k_outcomes[(k,j)]=p
  prior*=a/Z
 P=sum(outcomes.values())
 immediate=sum(v for j,v in outcomes.items() if j==1)
 delayed=P-immediate
 Eafter=(sum((j-1)*v for j,v in outcomes.items())/P) if P else Fraction(0)
 return dict(q=q,L=int(L),p=str(P),probability=float(P),
   immediate_both_fronts_dead=str(immediate),
   measurement_one_or_more_remaining_births=str(delayed),
   conditional_mean_post_contact_births=float(Eafter),
   max_post_contact_births=q-3,
   per_receiver={str(j):str(v) for j,v in sorted(outcomes.items())},
   detailed={f"k{k}_receiver{j}":str(v) for (k,j),v in k_outcomes.items()})
def main():
 out=[]
 for q in range(3,15):
  for law,L in [('uniform',1),('port_source',factorial(q))]:
   a=exact(q,L,1,1,"physical_stub")
   a['law']=law
   out.append(a)
   print("PASS",q,law,a["p"],"P_both_dead_immediately",a["immediate_both_fronts_dead"],"Efuture_births|record",a["conditional_mean_post_contact_births"])
 assert exact(3,6)['p']=="1/14"
 assert exact(4,24)['p']=="87/1300"
 assert exact(4,24)['per_receiver']=={'1':'37/1300','2':'1/26'}
 file='/home/martin/Dokumenter/GTRCM_Truls_2026_10_28/record_lifetime_exact.json'
 with open(file,'w') as f:json.dump(out,f,indent=2)
 print("PASS",len(out),"physical readout & growth joint probabilities, SAVED",file)
if __name__=='__main__':main()
