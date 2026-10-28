#!/usr/bin/env python3
"""Independent cross-audit of Truls 2026-10-28 physically distinct
channel law vs pure-label splitting, with physically available meter.

Truls original result: two living-front q-tree port microevents:
  lambda=q!, T_m=m(m+1)/2, mu=T_m, rho=1
  P_m=(T_m+lambda P_(m-1))/(2lambda+T_m+1).
The birth-event rate must be a measure on PHYSICALLY DIFFERENTIATED
micro-opportunities, not a count of arbitrary aliases:
 refactor lambda into d sublabels with rate lambda/d each leaves
 the exact same physical event generator and all physical records.
 Naively lambda per sublabel changes an OBSERVABLE prediction.

If label L is physically distinguishable by an implemented reference
register r (r'=r+L mod d, a reversible gate) it no longer is 'just gauge'
under the expanded physically feasible contact repertoire.
Pure prep r=0 -> I(L;r')=log2 d. Uniform unknown r -> I=0
for label independent of r. This is standard reversible information,
not new gauge physics. The event/record protocol itself is a REP.
"""
from fractions import Fraction
from math import factorial,log2
import json
from pathlib import Path
def hit(q, source_total,signal_scale=1,reference=1):
 lam=Fraction(source_total)
 rho=Fraction(reference)
 pi=Fraction(0)
 for m in range(1,q-1):
  T=m*(m+1)//2
  nu=signal_scale*T
  pi=(nu+lam*pi)/(2*lam+nu+rho)
 return pi
results=[]
for q in range(3,11):
 lam=factorial(q)
 p=hit(q,lam)
 for clone in (2,3,5):
  # Correct split: d physically redundant names, hazard lam/d per
  # sublabel so pushforward remains original total lam.
  measure=sum((Fraction(lam,clone) for _ in range(clone)),Fraction(0))
  assert measure==lam
  after=hit(q,measure)
  assert after==p
  naive=hit(q,lam*clone)
  assert naive<p
  results.append({'q':q,'original_source_micro_rate':lam,'label_factor':clone,
   'correct_physical_probability_exact':str(after),
   'naive_equal_per_label_probability_exact':str(naive),
   'correct_float':float(after),'wrong_float':float(naive)})
 print('TRULS_PORT_PAIR q',q,'physically_correct_P',p,float(p),
       'naive_doubled_source_label_rate_P',hit(q,2*lam))
for d in (2,3,4,5):
 def map_label(L,r):
  return L,(r+L)%d
 outputs=set(map_label(L,r) for L in range(d) for r in range(d))
 assert len(outputs)==d*d
 assert all(((r+L)%d-L)%d==r for L in range(d) for r in range(d))
 print('FULL_REVERSIBLE_PREPARED_LABEL_GATE cardinality',d,'prepared_reference_label_I',log2(d),
       'unprepared_uniform_reference_label_I',0)
Path(__file__).with_name('gtrcm_observer_channel_gauge_refinement_exact_results.json').write_text(
json.dumps({'status':'independent REP/DER/DEM/NEG using Truls source original',
'source':'Truls Rolf 2026-10-28 moving_front_embodied_observer_information_horizon.md',
'physical_total_event_rate_pushforward_invariant':True,'naive_gauge_refinement_inconsistent':True,
'physical_accessibility_depends_on_register_preparation':True,'data':results},indent=2))
print('PASS 24 source alias refinements and four physically registered-gauge conditional access gates; Truls priority preserved')
