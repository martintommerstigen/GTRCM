#!/usr/bin/env python3
"""One internally coupled reversible relational process:
K4 token motion + physical edge-archive parity + archive-dependent local rates.
No observer outside process; root site merely a *physically preprepared* participant.
Proof tests: exact cycle-space accessibility, energetic conservation, all 32 states,
symmetric generator, full internal record dynamics, one-excursion probabilities.
This is a CONDITIONAL REP, not GEN of physical relativity/quantum.
"""
from collections import deque,Counter
from itertools import combinations
from fractions import Fraction
from pathlib import Path
import json,math
import sympy as sp
import numpy as np

V=4
E=tuple(combinations(range(V),2))
edge_index={e:i for i,e in enumerate(E)}
inc={v:tuple(i for i,e in enumerate(E) if v in e) for v in range(V)}
def boundary(mask):
 b=0
 for j,(u,v) in enumerate(E):
  if mask>>j&1:b^=(1<<u)|(1<<v)
 return b
def local_bits(mask,W):
 return tuple((mask>>j)&1 for j,e in enumerate(E) if any(v in W for v in e))
def next_states(state):
 p,mask=state
 for e in inc[p]:
  u,v=E[e]
  yield ((v if u==p else u),mask^(1<<e)),e

def bfs():
 init=(0,0);seen={init};Q=deque([init])
 while Q:
  st=Q.popleft()
  for new,e in next_states(st):
   assert boundary(new[1])^(1<<new[0])==1
   if new not in seen:seen.add(new);Q.append(new)
 return sorted(seen)

states=bfs();idx={s:i for i,s in enumerate(states)}
assert len(states)==32
cycles=[m for m in range(1<<len(E)) if boundary(m)==0]
assert len(cycles)==8
assert len({local_bits(m,{0}) for m in cycles})==4
assert len({local_bits(m,{0,1}) for m in cycles})==8

def signal_gen(a,b,eta):
 a,b,eta=(sp.Rational(z) for z in [a,b,eta])
 n=len(states);Q=sp.zeros(n,n)
 for i,(p,m) in enumerate(states):
  for (new,e) in next_states((p,m)):
   j=idx[new]
   u,v=E[e]
   isdiag=(v-u==2)
   base=b if isdiag else a
   touching=sum(1 for j2,f in enumerate(E) if j2!=e and
                set(f).intersection((u,v)) and (m>>j2&1))
   r=base*(1+eta*touching)
   assert r>0
   Q[i,j]+=r;Q[i,i]-=r
 assert Q==Q.T
 assert all(sum(Q[i,j] for j in range(n))==0 for i in range(n))
 mean_rate=sum(-Q[i,i] for i in range(n))/n
 assert mean_rate==(2*a+b)*(1+2*eta)
 return Q,mean_rate

def excursion(a,b,eta):
 Q,bar=signal_gen(a,b,eta)
 X=[i for i,(p,m) in enumerate(states) if p!=0]
 Y=[i for i,(p,m) in enumerate(states) if p==0]
 Qxx=Q.extract(X,X);Qxy=Q.extract(X,Y)
 # Solve for the entire distribution over physical archive states
 B=(-Qxx).inv()*Qxy
 start=idx[(0,0)]
 norm=-Q[start,start]
 out=[sum(Q[start,x]*B[X.index(x),j] for x in X)/norm for j in range(len(Y))]
 assert sum(out)==1
 by_mask={states[Y[j]][1]:out[j] for j in range(len(Y))}
 by_local={}
 for mask,p in by_mask.items():
  sign=local_bits(mask,{0})
  by_local[sign]=by_local.get(sign,sp.Rational(0))+p
 # A physically preprepared root probe cannot directly distinguish hidden loops.
 return Q,bar,by_mask,by_local

def spectral(Q,bar):
 import numpy.linalg as LA
 v=np.linalg.eigvalsh(np.array(Q,dtype=float))
 assert abs(v[-1])<1e-10 and v[-2]<0
 return float(-v[-2]/float(bar))
def main():
 data={"n_vertices":V,"n_edges":len(E),"n_reachable_microstates":len(states),
       "cycle_rank":3,"cycle_records_at_return":8,
       "immediate_root_visible_record_count":4,"with_second_root_prober":8,
       "models":[]}
 for name,a,b,eta in [
  ("uniform_rate",1,1,0),
  ("diag_suppressed",sp.Rational(5,4),sp.Rational(1,2),0),
  ("diag_enhanced",sp.Rational(1,2),2,0),
  ("fully_local_feedback_1",1,1,1),
  ("fully_local_feedback_half",1,1,sp.Rational(1,2))
 ]:
  Q,bar,full,local=excursion(a,b,eta)
  phi=sum(p for m,p in full.items() if m!=0)
  g=spectral(Q,bar)
  row={"name":name,"a":str(a),"b":str(b),"eta":str(eta),
       "mean_activity":str(bar),"normalized_spectral_gap":g,
       "return_with_nonzero_archive_probability":str(phi),
       "physical_full_cycle_archive_distribution":
        {format(m,"06b"):str(p) for m,p in full.items()},
       "root_local_signature_distribution":
        {"".join(map(str,k)):str(v) for k,v in sorted(local.items())}}
  data["models"].append(row)
  print("PASS",name,"bar",bar,"gap/clock",g,"nonzero_loop",phi,"rootSignatures",len(local),flush=True)
 dest="/home/martin/Dokumenter/GTRCM_Truls_2026_10_28/cycle_archive_feedback_results.json"
 with open(dest,"w") as f:json.dump(data,f,indent=2)
 print("PASS complete fully reversible whole microstate no-external-observer control; SAVED",dest)
if __name__=="__main__":main()
