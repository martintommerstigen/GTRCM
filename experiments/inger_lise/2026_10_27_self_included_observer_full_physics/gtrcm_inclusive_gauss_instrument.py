#!/usr/bin/env python3
"""
GTRCM conditional inclusive Gauss+energy instrument ledger.
One chosen finite connected oriented graph with:
  E_e: integer electric-flux analogue; rhoS_v: system source charge;
  rhoA_v: apparatus/instrument charge; m_v: instrument record bit;
  d_e: direction-memory bit controlling a reversible edge transport;
  R: physically represented nonnegative energy reserve.

G_v=(B E)_v - rhoS_v - rhoA_v, H=sum_e E_e^2+R.
A) physically conditioned sensor m_v ^= (rhoS_v mod2);
B) instrument receives rhoS charge m_v*k: rhoS -= k*m;rhoA+=k*m;
C) reversible energy-controlled edge current delta=1-2d_e:
   E_e += delta, rhoS += delta B_e, R -= (Enew^2-Eold^2),
   d_e ^=1 (if R' >=0; else do nothing).
Every primitive selected event is invertible, respects G and H,
and the instrument is an actual participant in every update.
No free source-only conservation when the meter takes charge.
Not claiming this is a fundamental Maxwell/Einstein/quantum law.
"""
from pathlib import Path
import random,json,hashlib
import numpy as np
rng=random.Random(271027)
N=40
# connected ring plus randomly connected chords
edges=[(i,(i+1)%N) for i in range(N)]
existing={tuple(sorted(e)) for e in edges}
while len(edges)<N*4:
 a,b=rng.sample(range(N),2)
 k=tuple(sorted((a,b)))
 if k not in existing:
  existing.add(k);edges.append((a,b))
M=len(edges)
adj=[[] for _ in range(N)]
for j,(a,b) in enumerate(edges):
 adj[a].append(j);adj[b].append(j)
B=np.zeros((N,M),np.int64)
for j,(u,v) in enumerate(edges):B[u,j]=-1;B[v,j]=1
assert np.all(np.sum(B,axis=0)==0)
E=np.array([rng.randrange(-2,3) for _ in range(M)],np.int64)
rhoS=B@E
rhoA=np.zeros(N,np.int64)
meter=np.array([rng.randrange(2) for _ in range(N)],np.int64)
direction=np.array([rng.randrange(2) for _ in range(M)],np.int64)
R=10000
start={'E':E.copy(),'rhoS':rhoS.copy(),'rhoA':rhoA.copy(),
       'meter':meter.copy(),'direction':direction.copy(),'R':R}
H0=int(E@E)+R
assert H0>=0
def invariant():
 return B@E-rhoS-rhoA
def charge_instrument(v,k,reverse=False):
 # step A sensor m ^= (rhoS[v] &1) then B transfer; inverse B first, A last
 if not reverse:
  meter[v]^=int(rhoS[v]&1)
  dq=k*int(meter[v])
  rhoS[v]-=dq;rhoA[v]+=dq
 else:
  dq=k*int(meter[v])
  rhoS[v]+=dq;rhoA[v]-=dq
  meter[v]^=int(rhoS[v]&1)
def edge_event(e):
 global R
 delta=1-2*int(direction[e])
 old=int(E[e])
 new=old+delta
 energy_delta=new*new-old*old
 if R-energy_delta<0:return False
 E[e]=new
 u,v=edges[e]
 rhoS[u]-=delta;rhoS[v]+=delta
 R-=energy_delta
 direction[e]^=1
 return True
events=[]
meter_nonzero=0
for t in range(100000):
 v=rng.randrange(N)
 e=rng.choice(adj[v])
 k=1 if t%3 else 2
 # Physical joint record/source transfer followed by a local edge flux
 charge_instrument(v,k)
 accepted=edge_event(e)
 assert not np.any(invariant())
 assert int(E@E)+R==H0
 assert int(rhoS.sum()+rhoA.sum())==0
 if np.any(B@E-rhoS):meter_nonzero+=1
 events.append((v,e,k,accepted))
# Exact reverse, including the conditional flipped edge-direction bit.
for v,e,k,accepted in reversed(events):
 if accepted:
  assert edge_event(e)
 charge_instrument(v,k,reverse=True)
assert all(np.array_equal(globals()[name],start[name]) for name in ('E','rhoS','rhoA','meter','direction'))
assert R==start['R']
assert not np.any(invariant())
assert int(E@E)+R==H0
print('NODES',N,'EDGES',M,'LOCAL_JOINT_MEASUREMENT_AND_EDGE_EVENTS',len(events),
      'FIELD+INSTRUMENT_GAUSS_INVARIANT=EXACT', 'TOTAL_INTEGER_ENERGY',H0)
print('SOURCE_ONLY_APPARENT_GAUSS_MISMATCH_DURING_EXPERIMENT',meter_nonzero,'/',len(events),
      'BUT_INCLUSIVE_GAUSS_ZERO_AT_EVERY_EVENT')
print('FULL_EVENT_SEQUENCE_EXACT_INVERSE_100000_EVENTS_PASS',
      'NONSOURCE_INSTRUMENT_CHARGE_RESTORED_PASS')
print('IMPORTANT WARNING all graph/charge/energy/register objects and chosen gates are REP; P0/P6 do not generate them.')
out=Path(__file__).with_name('gtrcm_inclusive_gauss_instrument_results.json')
out.write_text(json.dumps({'nodes':N,'edges':M,'events':len(events),'total_H':H0,
 'omitting_meter_charge_false_violations':meter_nonzero,'inclusive_G_all_zero':True,
 'total_H_every_event_exact':True,'sequence_inversion_exact':True,
 'scientific_status':'conditional REP/DER/DEM/NEG; not physical GTRCM GEN'},indent=2))
