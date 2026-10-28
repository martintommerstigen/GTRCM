#!/usr/bin/env python3
"""Full 64-microstate reversible closed source/archive/internal-clock CTMC.
Two positive local laws with IDENTICAL support, symmetries, uniform stationary
microstate law, total charge=1, mean token event activity and mean clock rate.
Yet physically accessible root-token-vs-clock competition differs.
Physical finite root-local clock bit is part of microstate; no outside observer.
"""
from fractions import Fraction
from collections import deque
import json,random,math
import numpy as np
from cycle_archive_feedback import states,E,inc,cycles,signal_gen,idx

n=64
root=0
all_states=[(pos,mask,clock) for pos,mask in states for clock in (0,1)]
index={s:i for i,s in enumerate(all_states)}
assert len(all_states)==64
Hmask=sum((1<<i) for i,e in enumerate(E) if set(e)=={1,2} or set(e)=={1,3} or set(e)=={2,3})

def rates(s,scale,eta,clockrate):
 p,mask,clock=s
 out=[]
 for e in inc[p]:
  u,v=E[e]
  touching=sum(1 for f,edge in enumerate(E)
      if f!=e and set(edge)&set((u,v)) and mask>>f&1)
  rate=Fraction(scale)*(1+eta*touching)
  target=v if p==u else u
  out.append(((target,mask^(1<<e),clock),rate,'transport'))
 if p==0:
  out.append(((p,mask,clock^1),Fraction(clockrate),'clock'))
 return out

def generator(scale,eta,clk):
 Q=[[Fraction(0) for _ in range(n)] for _ in range(n)]
 for i,s in enumerate(all_states):
  for dest,r,k in rates(s,scale,eta,clk):
   j=index[dest]
   Q[i][j]+=r;Q[i][i]-=r
 for i in range(n):
  assert sum(Q[i])==0
  for j in range(n):assert Q[i][j]==Q[j][i]
 # Direct full connected support check
 seen={0};todo=deque([0])
 while todo:
  i=todo.popleft()
  for j,r in enumerate(Q[i]):
   if i!=j and r>0 and j not in seen:seen.add(j);todo.append(j)
 assert len(seen)==64
 return Q

def mean_events(Q):
 return sum(-Q[i][i] for i in range(n))/n

def first_race_probs(scale,eta,clk):
 vals=[]
 for mask in (0,Hmask):
  s=(0,mask,0)
  rr=rates(s,scale,eta,clk)
  src=sum(r for _,r,k in rr if k=='transport')
  c=sum(r for _,r,k in rr if k=='clock')
  vals.append(dict(hidden=(mask==Hmask),archive_mask=mask,
                   token_exit=str(src),internal_clock=str(c),
                   token_exit_precedes_clock=str(src/(src+c))))
 return vals

def sample(s,scale,eta,clk,R):
 options=rates(s,scale,eta,clk)
 z=sum(float(r) for _,r,_ in options)
 x=R.random()*z
 for new,r,k in options:
  if x<float(r):return k
  x-=float(r)
 return options[-1][2]

def main():
 out=[]
 models=[("passive_archive",Fraction(1),0,3),
         ("observer_feedback",Fraction(1,3),1,3)]
 rng=random.Random(82028)
 for name,scale,eta,clk in models:
  Q=generator(scale,eta,clk)
  mean=mean_events(Q)
  tokenmean=sum(sum(r for dest,r,k in rates(st,scale,eta,clk) if k=="transport")
                for st in all_states)/n
  clockmean=sum(sum(r for dest,r,k in rates(st,scale,eta,clk) if k=="clock")
                for st in all_states)/n
  assert mean==Fraction(15,4) and tokenmean==3 and clockmean==Fraction(3,4)
  eig=np.linalg.eigvalsh(np.array([[float(x) for x in row] for row in Q]))
  gap=-eig[-2]
  checks=first_race_probs(scale,eta,clk)
  for c in checks:
   s=(0,c['archive_mask'],0)
   sample_size=250000
   hits=sum(sample(s,scale,eta,clk,rng)=='transport' for _ in range(sample_size))
   p=Fraction(c['token_exit_precedes_clock'])
   sd=math.sqrt(float(p)*(1-float(p))/sample_size)
   assert abs(hits/sample_size-float(p))<5*sd
   c.update(trials=sample_size,token_exits=hits,empirical=hits/sample_size)
  record=dict(name=name,scale=str(scale),eta=eta,physical_clock_rate=clk,
      reachable_microstates=64,total_energy=1,mean_total_activity=str(mean),
      mean_transport_activity=str(tokenmean),mean_internal_clock_activity=str(clockmean),
      normalized_spectral_gap=gap/float(mean),internal_probe=checks)
  out.append(record)
  print("PASS",name,'same E, pi, support, mean activity: ',mean,'normalizedGap',gap/float(mean),flush=True)
  for c in checks:print('INTERNAL',name,c,flush=True)
 dest="/home/martin/Dokumenter/GTRCM_Truls_2026_10_28/inclusive_clock_no_unique_law_results.json"
 with open(dest,'w') as f:json.dump(out,f,indent=2)
 print("PASS",sum(c['trials'] for x in out for c in x['internal_probe']),
       "Greg independently sampled truly physical first-event races; SAVED",dest,flush=True)
if __name__=="__main__":main()
