#!/usr/bin/env python3
"""Finite environment, physically-internal record, no fundamental erasure.

At N=12, a meter bit m meets 12 PRESENT physical bath bits x_j by
reversible controlled-NOT: m <- m XOR x_j. The bath bits themselves
are unchanged by each interaction, but are physically coupled to the
meter; the combined map is a bijection. Without importing an
external infinitely renewed iid bath, apparent Markovian mixing in m
during the forward scan is exactly reversed during a return scan:
all hidden current distinctions were retained in the bath.

At each stage derive I(m_initial;m_now) for initial m uniform and
independent bath bits Bernoulli(p). Can be observed ONLY if additional
physical reference registers were prepared to retain m_initial and
m_now; this is mathematical full-world verification, not free access
for the meter itself. Tie to Selje's idempotent-process roles.
"""
from pathlib import Path
from fractions import Fraction
from itertools import product
import numpy as np,math,json
N=12;p=Fraction(17,50)
w=np.array([float(p**(i.bit_count())*(1-p)**(N-i.bit_count())) for i in range(1<<N)])
assert abs(w.sum()-1)<1e-12
m_initial=np.repeat(np.array([0,1],np.uint8),1<<N)
bath=np.tile(np.arange(1<<N,dtype=np.uint16),2)
m=m_initial.copy()
events=list(range(N))+list(range(N-1,-1,-1))
def h2(x):
 return 0. if x<=0 or x>=1 else -x*math.log2(x)-(1-x)*math.log2(1-x)
rows=[]
for t in range(len(events)+1):
 err=(m!=m_initial)
 error_probability=float(w[err[:1<<N]].sum()) # same for m=1 group
 info=1-h2(error_probability)
 forward=min(t,2*N-t)
 exact_err=(1-(1-2*float(p))**forward)/2
 assert abs(error_probability-exact_err)<1e-12,(t,error_probability,exact_err)
 rows.append([t,forward,error_probability,info])
 if t in (0,1,2,3,5,7,10,12,13,16,20,23,24):
  print('event',t,'unique_forward_contacts',forward,
        'P_meter_flipped',round(error_probability,12),
        'I(initial_meter;current_meter)_bits',round(info,12))
 if t<len(events):
  j=events[t]
  m^=((bath>>j)&1).astype(np.uint8)
assert np.array_equal(m,m_initial)
# Full mixed-state map still a bijection: for each fixed bath word, m
# is XORed with definite parity; no two full states merge. Infinitely
# iterated fresh-bath projection asymptotically acts as an idempotent
# randomizer, but not a bijective microscopic process.
K=np.array([[1-float(p),float(p)],[float(p),1-float(p)]])
P=np.ones((2,2))/2
assert np.allclose(K@P,P) and np.allclose(P@P,P)
for n in (1,2,3,5,10,12):
 assert abs(np.linalg.norm(np.linalg.matrix_power(K,n)-P,ord=2)-abs(1-2*float(p))**n)<1e-12
print('PASS 8192 full states, 24 reversible touches, exact echo, physical current-bath retention, asymptotic projected idempotent')
print('NEG bounded closed world cannot indefinitely supply fresh independent source bits without physical source renewal; apparent relaxation need not be micro-level erasure.')
out=Path(__file__).with_name('gtrcm_finite_internal_meter_bath_echo_results.json')
out.write_text(json.dumps({'status':'REP/DER/DEM/NEG','N':N,'source_p':str(p),
 'first_N_internal_renewed_bath_assumption':'12 currently independent physical bits',
 'echo_after_24_events':True,'exact_joint_micro_reversible':True,
 'effective_2by2_transition':K.tolist(),'limiting_effective_idempotent':P.tolist(),
 'full_observer_reference_not_prepared_in_experiment':True,
 'rows':[{'t':t,'independent_contacts_so_far':a,'flip_probability':e,
          'mutual_info_vs_initial_meter':v} for t,a,e,v in rows]},indent=2))
