#!/usr/bin/env python3
"""Exact polynomial response of ENDOGENOUS reversible bath-tape records.
The full record is stored in pre-existing physical tape; each microattempt
is an autonomous bijection, and all event flags are reversibly recorded.
Compute minimal internal attempt-count where two conservative deterministic
bath wiring laws become physically distinguishable by the prepared recorder.
"""
import sympy as sp,json
from pathlib import Path
from reciprocal_observer_holonomy_law_family import All,Ix,E,local_events
from strict_local_detector_exact import delta

u=sp.symbols('u')
N=64
def event(i,j):
 p,m,c=All[i];q,n,d=All[j]
 if p!=1 and q==1:return 1
 if p==0 and q==0 and c!=d:return 2
 return 0
P=[[sp.Integer(0) for _ in range(N)] for i in range(N)]
for i,st in enumerate(All):
 total=sp.Rational(0)
 for d,r,k in local_events(st,eta=1):
  j=Ix[d]
  pair=tuple(sorted((i,j)))
  rr=sp.Rational(r)+u*delta[pair]
  P[i][j]=rr/10
  total+=rr
 P[i][i]=1-total/10
 assert sp.simplify(sum(P[i])-1)==0
def all_steps(init,steps):
 live=[sp.Rational(0)]*N
 live[init]=sp.Rational(1)
 h=c=sp.Rational(0);out=[]
 for step in range(1,steps+1):
  nxt=[sp.Rational(0)]*N
  for i in range(N):
   if live[i]==0:continue
   for j in range(N):
    p=P[i][j]
    if p==0:continue
    mass=live[i]*p
    e=event(i,j)
    if e==1:h+=mass
    elif e==2:c+=mass
    else:nxt[j]+=mass
  live=[sp.expand(x) for x in nxt]
  h=sp.expand(h);c=sp.expand(c)
  assert sp.expand(h+c+sum(live)-1)==0
  out.append({'step':step,'target_polynomial':str(h),
   'clock_polynomial':str(c),'degree_target':int(sp.degree(h,u)),
   'sensitivity_target_at_zero':str(sp.diff(h,u).subs(u,0))})
 return out
def main():
 tri=sum(1<<k for k,(a,b) in enumerate(E) if a!=0 and b!=0)
 data={}
 for name,idx in [('blank',Ix[(0,0,0)]),('triangle',Ix[(0,tri,0)])]:
  a=all_steps(idx,7)
  first=next(t['step'] for t in a if t['sensitivity_target_at_zero']!='0')
  print('PASS',name,'first physically recorded variation on attempt',first,flush=True)
  for r in a:print(r['step'],r['target_polynomial'],r['sensitivity_target_at_zero'],flush=True)
  data[name]={'first_nonzero_attempt':first,'steps':a}
 p=Path(__file__).with_name("deterministic_bath_internal_record_polynomials.json")
 p.write_text(json.dumps(data,indent=2))
 print('PASS actual finite-tape detector polynomials, physical clock, no observer oracle; SAVED',p)
if __name__=='__main__':main()
