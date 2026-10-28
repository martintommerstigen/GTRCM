#!/usr/bin/env python3
"""SELECTOR CANDIDATE (not a physical derivation):
An alias-INVARIANT strictly concave path-entropy functional on the ACTUAL
physical 64-state transition graph at fixed ALL 64 exit rates has a UNIQUE
epsilon optimum in (-4/5,2/5). This repairs a purely nominal event-alphabet
problem of naive MaxCal but needs independent physical justification for
entropy objective + choice of actual microevent graph.
"""
from fractions import Fraction
from math import log
from scipy.optimize import brentq
from pathlib import Path
from reciprocal_observer_holonomy_law_family import All,Ix,local_events
from fixed_local_escape_kinetic_kernel import orbits,edges,move_orbits
from strict_local_fixed_exit_kernel import N
from strict_local_detector_exact import rateQ,first_detector
import json,math
terms=[]
all_terms=[]
for i,orb in enumerate(orbits):
 r=float(edges[orb[0]][1])
 d=0. if i not in move_orbits else float(N[0][move_orbits.index(i)])
 all_terms.append((r,d,len(orb),i))
 if d:terms.append((r,d,len(orb),i))
assert len(terms)==12
Nstates=64
lamref=3.0
def h(eps):
 return 2/Nstates*sum(mult*(r+eps*d)*(1-log((r+eps*d)/lamref)) for r,d,mult,i in all_terms)
def hprime(eps):
 return -2/Nstates*sum(mult*d*log((r+eps*d)/lamref) for r,d,mult,i in terms)
def hsecond(eps):
 return -2/Nstates*sum(mult*d*d/(r+eps*d) for r,d,mult,i in terms)
eps=brentq(hprime,-0.79999,0.39999,xtol=1e-14)
assert abs(hprime(eps))<1e-12 and hsecond(eps)<0
assert abs(sum(mult*d for r,d,mult,i in terms))<1e-12
# This functional explicitly ignores clock rates, because they are constant
# across epsilon; their contributions shift h by same constant.
print('CONDITIONAL alias-invariant MaxCal optimum',eps,'d2h',hsecond(eps),'dH',hprime(eps))
for e in (-.1,0,eps,.1):
 print('candidate',e,'h_source_phys',h(e),'d1',hprime(e),flush=True)
Q=rateQ(Fraction.from_float(eps).limit_denominator(10**9))
pblank=float(first_detector(Q,0)[0])
phidden=float(first_detector(Q,56)[0])
out=dict(eps_selector=eps,rate_entropy_at_selector=h(eps),
    physical_transition_entropy_second_derivative=hsecond(eps),
    physical_blank_detector_prediction=pblank,
    physical_hidden_triangle_detector_prediction=phidden,
    source_exit_rate_fixed_each_microstate=True,
    source_event_channels_physically_distinct_not_analytical_aliases=True,
    note='This selector is unique only under a POSTULATED maximum physical Markov transition entropy on a PRECHOSEN 64-state event graph with ALL current microstate exit rates fixed. Not a physical law generated from P0.')
path=Path(__file__).with_name("physical_transition_maxcal_conditional_results.json")
path.write_text(json.dumps(out,indent=2))
print('PASS uniqueness within stronger selection objective; physical meaning of maximizing the objective is NOT derived. SAVED',path)
