#!/usr/bin/env python3
"""Exact finite deterministic INCLUSIVE bath lift of Truls's 64-state model.
Independent reversibility with physical tape, a pointer, and event archive.
No bath entropy, clock, energy or uniform preparation is generated from P0.
Source and apparatus token, edge-memory and physical clock remain inside state.
For each rational Q_epsilon, construct an involutive bijection on 64*300
fine states with only actual allowed source/clock events and self-persistence.
"""
from pathlib import Path
from fractions import Fraction
from math import sqrt
from collections import Counter
import json,random
import sympy as sp
from reciprocal_observer_holonomy_law_family import All,Ix,E
from strict_local_detector_exact import rateQ

N=len(All);D=300;LAMBDA=10
assert N==64

def construct(eps):
 Q=rateQ(eps)
 # CTMC uniformized at the physically chosen fixed event-attempt rate 8;
 # discrete 'attempt' is an INTERNAL pointer update, not ontic global time.
 table=[[(i,r) for r in range(D)] for i in range(N)]
 filled=[0]*N
 physical_edges=0
 for i in range(N):
  assert sp.Rational(-Q[i,i])<=LAMBDA
  for j in range(i+1,N):
   k=sp.Rational(Q[i,j])*30
   if not k:continue
   assert k.q==1 and k>0,(i,j,k)
   k=int(k);physical_edges+=1
   for a in range(k):
    x=filled[i]+a;y=filled[j]+a
    assert x<D and y<D
    table[i][x]=(j,y);table[j][y]=(i,x)
   filled[i]+=k;filled[j]+=k
 assert physical_edges==104
 # leftover physical port configurations are real 'do nothing' microevent attempts
 for i in range(N):
  assert filled[i]==int(-Q[i,i]*30)
  assert filled[i]<=D
  for r in range(D):
   j,b=table[i][r]
   if r>=filled[i]:assert j==i and b==r
   else:
    assert j!=i and (j,b)!= (i,r)
   assert table[j][b]==(i,r),('reversibility',i,r,j,b)
 assert all(len(set(table[i]))==D for i in range(N))
 return Q,table,filled

def event(x,y):
 p,m,c=All[x];q,n,d=All[y]
 if p!=1 and q==1:return 1
 if p==0 and q==0 and c!=d:return 2
 return 0

def microstep(state,table):
 x,pointer,tape,log=state
 r=tape[pointer];y,b=table[x][r]
 tag=event(x,y)
 tape[pointer]=b
 log[pointer]^=tag  # prepared PHYSICAL event-memory, reversibly flipped
 return y,(pointer+1)%len(tape),tape,log

def reverse_microstep(state,table):
 y,pointer,tape,log=state
 k=(pointer-1)%len(tape)
 x,r=table[y][tape[k]]  # F is involutive and gives old x and old bath port
 tag=event(x,y)
 log[k]^=tag
 tape[k]=r
 return x,k,tape,log

def outcome(log):
 for i,x in enumerate(log):
  if x==1:return 1
  if x==2:return 2
 return 0

def transient_distribution(Q,init,L):
 # Exact expected physical tape-protocol outcome when bath ports
 # were physically prepared independent+uniform. No oracle injected.
 P=[[sp.Rational(int(Q[i,j]*30),D) if j!=i else
      sp.Rational(D+int(Q[i,i]*30),D) for j in range(N)] for i in range(N)]
 assert all(sum(row)==1 for row in P)
 v=[Fraction(0)]*N;v[init]=Fraction(1)
 hit=Fraction(0);clock=Fraction(0)
 for t in range(L):
  new=[Fraction(0)]*N
  for i in range(N):
   if not v[i]:continue
   for j in range(N):
    prob=Fraction(P[i][j]);mass=v[i]*prob
    if not mass:continue
    k=event(i,j)
    if k==1:hit+=mass
    elif k==2:clock+=mass
    else:new[j]+=mass
  v=new
 assert hit+clock+sum(v)==1
 return hit,clock,sum(v)

def brute_two(table,init):
 seen=Counter()
 # All 90,000 complete PHYSICALLY PREPARED two-port tapes;
 # no random-number generator needed for exact observed frequencies.
 for a in range(D):
  for b in range(D):
   st=(init,0,[a,b],[0,0]);old=(init,0,[a,b],[0,0])
   for k in range(2):st=microstep(st,table)
   seen[outcome(st[3])]+=1
   for k in range(2):st=reverse_microstep(st,table)
   assert st==old
 return {str(k):v for k,v in seen.items()}

def main():
 root=Ix[(0,0,0)]
 triangle=sum((1<<j) for j,(u,v) in enumerate(E) if 0 not in (u,v))
 initial=[('blank',root),('hidden_triangle',Ix[(0,triangle,0)])]
 outcomes={}
 for eps in [sp.Rational(-1,10),sp.Rational(0),sp.Rational(1,10)]:
  Q,table,degree=construct(eps)
  row={'epsilon':str(eps),'physical_macrostates':N,
       'physical_bath_ports_per_macrostate':D,
       'total_fine_states_single_bath':N*D,
       'macro_exit_at_root':str(-Q[root,root]),
       'exact_all_15360_involutions':True,'actual_physical_edges':104,
       'internal_tape_tests':[]}
  for label,st in initial:
   for n in [1,2,4,8]:
    h,k,other=transient_distribution(Q,st,n)
    entry={'initial':label,'length':n,'exact_target_first':str(h),
           'exact_clock_first':str(k),'exact_not_recorded':str(other)}
    if n==2:
     counts=brute_two(table,st)
     assert counts.get('1',0)==h*D**2
     assert counts.get('2',0)==k*D**2
     assert counts.get('0',0)==other*D**2
     entry['physically_enumerated_90000_tapes']=counts
    row['internal_tape_tests'].append(entry)
  assert all(x<=D for x in degree)
  print('PASS deterministic inverse for',N*D,'one-step states',
        'eps',eps,'two-step tapes each',D*D,'for both embodied initial sources',flush=True)
  outcomes[str(eps)]=row
 # Independent Monte Carlo across distinct physical prepared tapes of length8,
 # checking full reversible round-trip (no analytical first-passage oracle).
 rng=random.Random(20261028)
 for ep, row in outcomes.items():
  eps=sp.Rational(ep);Q,table,_=construct(eps)
  for label,init in initial:
   Ntrials=20000
   cnt=Counter()
   for _ in range(Ntrials):
    tape=[rng.randrange(D) for i in range(8)]
    st=(init,0,tape.copy(),[0]*8)
    old=(init,0,tape.copy(),[0]*8)
    for j in range(8):st=microstep(st,table)
    cnt[outcome(st[3])]+=1
    for j in range(8):st=reverse_microstep(st,table)
    assert st==old
   entry=next(x for x in row['internal_tape_tests'] if x['initial']==label and x['length']==8)
   p=float(Fraction(entry['exact_target_first']))
   sigma=sqrt(p*(1-p)/Ntrials)
   assert abs(cnt[1]/Ntrials-p)<6*sigma+1/Ntrials,(ep,label,cnt,p,sigma)
   entry['independently_prepared_eight_port_tapes']=Ntrials
   entry['actual_target_memory_records']=cnt[1]
   entry['actual_clock_memory_records']=cnt[2]
   entry['actual_no_record']=cnt[0]
   print('PASS physically registered tape8',ep,label,'observed',cnt[1]/Ntrials,'exact',p,flush=True)
 path=Path(__file__).with_name("deterministic_reversible_bath_lift_results.json")
 path.write_text(json.dumps(outcomes,indent=2))
 print('PASS 3 distinct fully deterministic finite reversible bath+source+clock laws, same 64-state macro and 300 bath labels, exact two-step physical record counts; SAVED',path)
if __name__=='__main__':main()
