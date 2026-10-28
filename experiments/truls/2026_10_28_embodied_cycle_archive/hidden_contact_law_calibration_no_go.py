#!/usr/bin/env python3
from itertools import product
from collections import Counter
from pathlib import Path
import json
def apply(r,b1,b2,w,which):
    noise=(b1&b2) if which==0 else (b1&(b2^1))
    rn=r^noise
    return (rn,b1,b2,w^rn)
def undo(rn,b1,b2,wn,which):
    noise=(b1&b2) if which==0 else (b1&(b2^1))
    return (rn^noise,b1,b2,wn^rn)
for which in (0,1):
 for z in product((0,1),repeat=4):
  assert undo(*apply(*z,which),which)==z
print('PASS both reversible contact micros across all 16 fine inputs',flush=True)
checks=[]
for d in range(1,9):
 hist=[]
 for which in (0,1):
  a=Counter()
  for prep in product(range(4),repeat=d):
   for r in (0,1):
    trace=[r];witness=[]
    for b in prep:
     b1=b&1;b2=(b>>1)&1
     r,_,_,w=apply(r,b1,b2,0,which)
     trace.append(r);witness.append(w)
    a[(tuple(trace),tuple(witness))]+=1
  hist.append(a)
 assert hist[0]==hist[1]
 assert sum(hist[0].values())==2*4**d
 checks.append({'contacts':d,'preps_per_law':2*4**d,'distinct_report_traces':len(hist[0]),'total_variation':0})
 print('PASS SAME ENTIRE AVAILABLE SOURCE+METER TRACE despite different F at depth',d,flush=True)
for r in (0,1):
 z0=apply(r,1,1,0,0)
 z1=apply(r,1,1,0,1)
 assert z0[0]!=z1[0] and z0[3]!=z1[3]
# Under an operationally new fixed physical contact preparation b1=b2=1
# the two laws can be discriminated by one actual source-meter event.
out={'law_A':'r_new=r XOR (b1 AND b2)','law_B':'r_new=r XOR (b1 AND NOT b2)',
 'meter_witness':'w_new=w XOR r_new','all_fine_events_reversible':True,
 'same_every_observable_trace_for_uniform_fresh_independent_baths':checks,
 'active_prepared_bath_probe':{'b1':1,'b2':1,'physical_one_event_distinguishability':1},
 'status':'strict selected-repertoire non-identifiability; no universally identical laws',
 'regime_limit':'all trace identity is conditional on hidden uniform independent bath controls and fixed available source/meter readouts'}
Path(__file__).with_suffix('.json').write_text(json.dumps(out,indent=2)+'\n')
print('PASS new physical prepared contact makes the laws perfectly distinguishable',flush=True)
