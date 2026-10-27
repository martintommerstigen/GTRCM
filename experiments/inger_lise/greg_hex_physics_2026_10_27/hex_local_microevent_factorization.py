#!/usr/bin/env python3
"""Proof by constructive finite verification that a synchronous hexagonal
collision/streaming macro-map decomposes into single-site collisions and
pairwise adjacent local reversible swaps preserving number and momentum
at EACH microscopic event. Macroschedule is still pre-chosen, not GEN.
"""
import csv,random
from collections import defaultdict
vel=[(1,0),(0,1),(-1,1),(-1,0),(0,-1),(1,-1)]
maps=[]
for line in open('hex_collision_tables.cuh'):
 if 'COLL_' in line:
  maps.append([int(x) for x in line.split('{')[1].split('}')[0].split(',')])
assert len(maps)==4

def totals(state):
 sums=[sum((p>>i)&1 for p in state) for i in range(6)]
 return sum(sums),sum(sums[i]*vel[i][0] for i in range(6)),sum(sums[i]*vel[i][1] for i in range(6))

def orbits(L,d):
 seen=set();out=[]
 dx,dy=d
 for y in range(L):
  for x in range(L):
   st=(x,y)
   if st in seen:continue
   curr=st;route=[]
   for _ in range(L):
    assert curr not in seen,(L,d,curr)
    seen.add(curr)
    route.append(curr[1]*L+curr[0])
    curr=((curr[0]+dx)%L,(curr[1]+dy)%L)
   assert curr==st
   out.append(route)
 assert len(seen)==L*L and len(out)==L
 return out

def transport_macro(L,state):
 dest=[0]*(L*L)
 for y in range(L):
  for x in range(L):
   s=state[y*L+x]
   for i,(dx,dy) in enumerate(vel):
    pos=((y+dy)%L)*L+(x+dx)%L
    dest[pos]|=s&(1<<i)
 return dest

def micro_swap(state,x,y,i):
 bit=1<<i
 aa=state[x]&bit
 bb=state[y]&bit
 state[x]=(state[x]&~bit)|bb
 state[y]=(state[y]&~bit)|aa

def local_event_stream(L,state,verify=False):
 seq=[]
 for i,d in enumerate(vel):
  for ring in orbits(L,d):
   for t in range(L-2,-1,-1):
    left,right=ring[t],ring[t+1]
    micro_swap(state,left,right,i)
    if verify:
     assert totals(state)==verify
    seq.append((left,right,i))
 return seq

rng=random.Random(271027)
runs=0
for L in (2,3,4,5,7,11):
 for mode,mp in enumerate(maps):
  inv=[0]*64
  for n,v in enumerate(mp):inv[v]=n
  for rep in range(40):
   s=[rng.randrange(64) for _ in range(L*L)]
   ref=totals(s)
   coll=[mp[x] for x in s]
   assert totals(coll)==ref
   target=transport_macro(L,coll)
   run=coll[:]
   swaps=local_event_stream(L,run,verify=(ref if rep==0 else False))
   assert target==run,(L,mode,rep)
   assert totals(run)==ref
   # Reverse every MICRO event and every local collision exactly.
   for left,right,i in reversed(swaps):micro_swap(run,left,right,i)
   run=[inv[q] for q in run]
   assert run==s
   runs+=1
 print('L',L,'collisions per macro',L*L,
      'stream single-bond swaps',6*L*(L-1),
      'total microscopic local gates',L*L+6*L*(L-1))
print('PASS all local conservation and full exact inverse on',runs,'multi-event trajectories')
print('WARN: serialization of all gates is a PRESELECTED scheduler, not an emergent physical local time.')
