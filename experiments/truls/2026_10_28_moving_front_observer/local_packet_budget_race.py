#!/usr/bin/env python3
"""Observer-inside finite local event budgets (a distinct reduced REP).
Each source owns physical local birth-packets; each packet consists of q
energy tokens for exactly one q-bond birth. Prepared meter and reference
each own ONE separate token. No global fuel gate. Explicit modes from
existing q-critical twofront physical graph. Rates chosen, not GEN.
"""
from functools import lru_cache
from fractions import Fraction
from math import factorial
import json,random,math
from concurrent.futures import ProcessPoolExecutor

def exact(q,left_packets,right_packets,L,nu=1,rho=1):
 L,nu,rho=map(Fraction,(L,nu,rho))
 @lru_cache(None)
 def p(m,bl,br):
  if m<=0:return Fraction(0)
  T=Fraction(m*(m+1),2)
  a=L if br>0 else Fraction(0)
  b=L if bl>0 else Fraction(0)
  Z=a+b+nu*T+rho
  if Z==0:return Fraction(0)
  return (nu*T+a*p(m-1,bl,br-1))/(Z)
 return p(q-2,left_packets,right_packets)

def simulate_one(q,bl,br,L,r):
 m=q-2
 while m>0:
  a=L if br>0 else 0
  b=L if bl>0 else 0
  sig=m*(m+1)//2
  x=r.random()*(a+b+sig+1)
  if x<a:br-=1;m-=1
  elif x<a+b:return False
  elif x<a+b+sig:return True
  else:return False
 return False

def work(args):
 q,bl,br,L,start,end=args
 rng=random.Random(10028+q*700001+bl*1103+br*1931+start)
 return sum(simulate_one(q,bl,br,L,rng) for _ in range(start,end))

def main():
 cases=[]
 for q in (3,4,5,6,7):
  L=factorial(q)
  for bl in (0,1):
   for br in (0,1,2,3,q):
    cases.append((q,bl,br,L,exact(q,bl,br,L)))
 assert exact(4,0,0,24)==Fraction(3,4)
 assert exact(4,0,1,24)==Fraction(15,28)
 assert exact(4,0,2,24)==Fraction(51,364)
 assert exact(4,1,0,24)==Fraction(3,28)
 assert exact(4,1,1,24)==Fraction(51,676)
 assert exact(4,1,2,24)==Fraction(87,1300)
 out=[]
 with ProcessPoolExecutor(max_workers=12) as pool:
  for q,bl,br,L,p in cases:
   n=200000 if q<=5 else 100000
   jobs=[pool.submit(work,(q,bl,br,L,n*i//12,n*(i+1)//12)) for i in range(12)]
   hit=sum(f.result() for f in jobs)
   stderr=math.sqrt(float(p)*(1-float(p))/n)
   assert abs(hit/n-float(p))<6*stderr+2/n,(q,bl,br,p,hit,n)
   row=dict(q=q,left_packets=bl,right_packets=br,
     elementary_source_rate=L,signal_packet=1,reference_packet=1,
     P=str(p),P_float=float(p),observed=hit,trials=n)
   out.append(row)
   if q==4:print('PASS',row,flush=True)
 path='/home/martin/Dokumenter/GTRCM_Truls_2026_10_28/local_packet_budget_race_results.json'
 with open(path,'w') as f:json.dump(out,f,indent=2)
 print('PASS',len(out),'local packet budget scenarios and',sum(x['trials'] for x in out),'independent Greg event races',flush=True)
 print('SAVED',path)
if __name__=='__main__':main()
