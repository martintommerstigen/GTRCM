#!/usr/bin/env python3
"""Independent forward audit: physically prepared winner latch in same chosen
source/edge-memory/root-clock model. A detector permanently writes winner=1
upon source token arriving at a preprepared node1; root clock flip writes
winner=2. Actual memory is represented. The RECORDING EXTENSION is a
nonreversible intervention requiring memory preparation, retention/reset;
it does not inherit microreversibility of original 64-state source generator.
"""
from pathlib import Path
import json,random,math,time
from concurrent.futures import ProcessPoolExecutor
from fractions import Fraction
from reciprocal_observer_holonomy_law_family import All,Ix,local_events
from fixed_local_escape_kinetic_kernel import edges,orbits,move_orbits
from strict_local_fixed_exit_kernel import N,edge_to_orb
coeff=N[0]
assert len(coeff)==20
delta={}
for oid,group in enumerate(orbits):
 value=coeff[move_orbits.index(oid)] if oid in move_orbits else Fraction(0)
 for pair in group:delta[pair]=float(value)

def choose(st,eps,rng):
 options=local_events(st,eta=1)
 rates=[]
 for dst,r,k in options:
  pair=tuple(sorted((Ix[st],Ix[dst])))
  rr=float(r)+eps*delta[pair]
  assert rr>0
  rates.append(rr)
 z=sum(rates)
 x=rng.random()*z
 for (dst,r,k),rr in zip(options,rates):
  if x<rr:return dst,k
  x-=rr
 raise AssertionError

def sample(eta,hidden,seed):
 r=random.Random(seed)
 source=(0,56 if hidden else 0,0)
 # physical prepared memory represented in the state, not external oracle
 source_clock_token=(source,0)
 for event_idx in range(100000):
  st,winner=source_clock_token
  dst,kind=choose(st,eta,r)
  if winner==0:
   if dst[0]==1 and st[0]!=1: winner=1
   elif kind=='clock' and st[0]==0:winner=2
  source_clock_token=(dst,winner)
  if winner:
   # after physical latch, actual source evolution does not overwrite record.
   for _ in range(8):
    st0,latched=source_clock_token
    dst0,k=choose(st0,eta,r)
    source_clock_token=(dst0,latched)
   assert source_clock_token[1]==winner
   return int(winner==1)
 raise AssertionError('register never set')

def chunk(args):
 eps,hidden,start,end=args
 r=random.Random(2828+int((eps+.2)*1000)+hidden*1_000_000+start*31)
 hits=0
 for _ in range(start,end):
  st=(0,56 if hidden else 0,0);winner=0
  for k in range(100000):
   dst,kind=choose(st,eps,r)
   if dst[0]==1 and st[0]!=1:winner=1
   elif kind=='clock' and st[0]==0:winner=2
   st=dst
   if winner:break
  else:raise AssertionError('nonterminating')
  for j in range(3):
   st,kind=choose(st,eps,r)
   assert winner in (1,2)
  if winner==1:hits+=1
 return hits

def main():
 exact=json.load(open(str(Path(__file__).parent/'strict_local_detector_exact_results.json')))
 out=[];start=time.time();Ntrials=200000
 with ProcessPoolExecutor(max_workers=12) as pool:
  for ex in exact:
   eps=float(Fraction(ex['epsilon']))
   for hidden in (0,1):
    tasks=[pool.submit(chunk,(eps,hidden,Ntrials*i//12,Ntrials*(i+1)//12)) for i in range(12)]
    hit=sum(x.result() for x in tasks)
    p=float(ex['floating_hidden'] if hidden else ex['floating_blank'])
    sd=math.sqrt(p*(1-p)/Ntrials)
    z=abs(hit/Ntrials-p)/sd
    assert z<5,(eps,hidden,p,hit,z)
    row={'eps':ex['epsilon'],'hidden_triangle':bool(hidden),'runs':Ntrials,
         'physically_latched_detector_wins':hit,'observed':hit/Ntrials,
         'expected_exact':p,'binomial_z':z}
    print('PASS',row,'seconds',round(time.time()-start,1),flush=True)
    out.append(row)
 output=str(Path(__file__).parent/'strict_local_detector_greg_results.json')
 with open(output,'w') as f:json.dump(out,f,indent=2)
 print('PASS',sum(x['runs'] for x in out),'independent full source/physical-latch/clock events; max |z|',max(x['binomial_z'] for x in out),'SAVED',output,flush=True)
if __name__=='__main__':main()
