#!/usr/bin/env python3
"""Fully physical chosen port-token ledger: pre-existing dormant node slots,
all links and local fuels, source/receiver physical bits and clock pointer.
Formal observer is INSIDE. External audit computes H to VERIFY, not to
provide the in-model observer with a supernatural measurement.
Provenance: Vilde copy-birth; Truls K=2q, Inger Lise q-power observer;
Selje observer and source mutually inside the same process.
"""
import json
from collections import Counter
from itertools import combinations

class Regime:
 def __init__(self,q,k,slots=180):
  self.q=q;self.K=2*q;self.n=2*q+2+k
  assert slots>self.n+q+5
  self.slots=slots
  self.G=[set() for _ in range(slots)]
  for i in range(self.n):
   for j in range(max(0,i-q),i):
    self.G[i].add(j);self.G[j].add(i)
  self.f=[30 for i in range(slots)]  # preexisting dormant slots have actual conserved fuel; H counts it all
  self.receiver_bits=[0]*slots
  self.sender=q-1
  self.sourcebit=1
  self.contact=None
  self.clock_fuel=100
  self.clock_marks=0
  self.H0=self.H()
 def degree(self,v):
  d=len(self.G[v])
  if self.contact and v in self.contact:d+=1
  return d
 def elig(self):
  q=self.q;K=self.K;out=set()
  for lo in range(self.n):
   for e in combinations(range(lo,min(self.n,lo+q+1)),q):
    if all(self.degree(v)<K for v in e) and all(v in self.G[u] for t,u in enumerate(e) for v in e[t+1:]):out.add(e)
  return tuple(sorted(out))
 def H(self):
  links=sum(len(self.G[i]) for i in range(self.n))//2
  return links+sum(self.f)+self.clock_fuel+self.clock_marks+(self.contact is not None)
 def audit(self):
  assert self.H()==self.H0,(self.q,self.n,self.H(),self.H0)
  assert all(x>=0 for x in self.f) and self.clock_fuel>=0
  assert all(not self.G[i] for i in range(self.n,self.slots))
 def snapshot(self):
  return (self.n,tuple(tuple(sorted(g)) for g in self.G),
          tuple(self.f),tuple(self.receiver_bits),self.contact,
          self.clock_fuel,self.clock_marks)
 def measure(self,target):
  assert self.contact is None
  assert target in self.G[self.sender] and self.degree(self.sender)<self.K and self.degree(target)<self.K
  assert self.f[self.sender]>=1 and self.receiver_bits[target]==0
  self.contact=(self.sender,target)
  self.f[self.sender]-=1
  self.receiver_bits[target]^=self.sourcebit
  assert self.receiver_bits[target]==1
  self.audit()
 def unmeasure(self):
  assert self.contact
  a,b=self.contact
  self.receiver_bits[b]^=self.sourcebit
  self.f[a]+=1
  self.contact=None
  self.audit()
 def birth_right(self):
  C=tuple(range(self.n-self.q,self.n))
  assert C in self.elig()
  assert all(self.f[v]>=1 for v in C)
  new=self.n
  assert all(not self.G[new] for _ in [0])
  self.n+=1
  for v in C:
   self.f[v]-=1
   self.G[v].add(new);self.G[new].add(v)
  self.audit()
 def unbirth_right(self):
  new=self.n-1
  assert new>=2*self.q+2
  C=tuple(range(new-self.q,new))
  assert self.G[new]==set(C) and (not self.contact or new not in self.contact)
  for v in C:
   self.G[v].remove(new);self.G[new].remove(v)
   self.f[v]+=1
  self.n-=1
  self.audit()
 def clock(self):
  assert self.clock_fuel>=1
  self.clock_fuel-=1;self.clock_marks+=1
  self.audit()
 def unclock(self):
  assert self.clock_marks>=1
  self.clock_marks-=1;self.clock_fuel+=1
  self.audit()

def test(q,k,j):
 s=Regime(q,k)
 before=s.snapshot()
 assert len(s.elig())==2
 target=s.n-q+j-1
 assert s.degree(s.sender)==2*q-1
 assert s.degree(target)==2*q-j
 s.measure(target)
 sequence=[len(s.elig())]
 births=0
 while s.elig():
  assert len(s.elig())==1
  s.birth_right()
  births+=1
  sequence.append(len(s.elig()))
  assert births<=q
 assert births==j-1,(q,k,j,births,sequence)
 s.clock()
 s.unclock()
 for _ in range(births):s.unbirth_right()
 s.unmeasure()
 assert s.snapshot()==before,(q,k,j)
 return dict(q=q,k=k,j=j,post_measure_births=births,sequence=sequence)

def main():
 results=[];cnt=Counter()
 for q in range(3,18):
  for k in range(q-2):
   for j in range(1,q-k-1):
    results.append(test(q,k,j));cnt[q]+=1
 assert len(results)==680
 path='/home/martin/Dokumenter/GTRCM_Truls_2026_10_28/closed_ledger_probe_results.json'
 with open(path,'w') as f:
  json.dump(dict(status='PASS',tests=len(results),q_by_tests=dict(cnt),
   max_post_contact_births=max(x['post_measure_births'] for x in results),
   sample=results[:10]),f,indent=2)
 print('PASS',len(results),'physical whole-state contacts, birth reversals, clock reversals, exact invariant H, no extra future cliques')
 print('MAX_POST_MEASUREMENT_BIRTHS',max(x['post_measure_births'] for x in results))
 print('SAVED',path)
if __name__=='__main__':main()
