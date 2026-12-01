#!/usr/bin/env python3
"""Sharp theorem of recovering a meter's earlier state from CURRENT physical
traces in a finite reversible bath with limited source contact.

Physical world currently (meter m_n, bath bits X0..X(n-1), blank
comparator c=0); previous m_0 is NOT an existing past-state container.
Reversible history constraint:
 m_0 = m_n XOR XOR_j Xj .
A physically available comparator that can encounter only r selected
bath bits by reversible CNOT records
 c' = c XOR m_n XOR XOR_{j in accessible} Xj .
All contacts leave other existing microbits unchanged, changing only
comparator; the full map is bijective, including any initially nonblank
c. If c=0 prepared, the comparator's bit differs from m_0 by parity
of n-r independent unobserved Bernoulli(p) bits. Therefore for uniform
prior m_0, optimal internal guess:
 P_success=(1+|1-2p|^(n-r))/2.
No current matter or signal ever refers to an ontically existing past
state, only the FULL NOW constraint. Access is a physically reachable
contact repertoire and blank preparation, not an outside analyst's list.
"""
from itertools import product
from fractions import Fraction
import math,csv
from pathlib import Path
n=12;p=Fraction(17,50)
w=[p**s.bit_count()*(1-p)**(n-s.bit_count()) for s in range(1<<n)]
assert sum(w)==1
rows=[]
for r in range(n+1):
    # predicted posterior success and exact weighted exhaustive
    # Bayes risk of current physically preparable comparator register
    expected=(1+(1-2*p)**(n-r))/2 # p<1/2
    prob=Fraction(0)
    c0_wrong=Fraction(0)
    for old_meter in (0,1):
      for bath in range(1<<n):
        mn=old_meter^(bath.bit_count()&1)
        observed=(bath&((1<<r)-1)).bit_count()&1
        clean_comparator=mn^observed
        # optimal guess = clean comparator since p=.34<.5.
        prob+=w[bath]*Fraction(1,2)*int(clean_comparator==old_meter)
    assert prob==expected,(r,prob,expected)
    # The complete physical map: (meter_now, bath, c) ->
    # (meter_now, bath, c XOR meter_now XOR parity(accessed bath))
    outs=set()
    for meter_now,bath,c in product((0,1),range(1<<n),(0,1)):
      newc=c^meter_now^((bath&((1<<r)-1)).bit_count()&1)
      out=(meter_now,bath,newc)
      assert (newc^meter_now^((bath&((1<<r)-1)).bit_count()&1))==c
      outs.add(out)
    assert len(outs)==(1<<(n+2))
    rows.append([r,n-r,str(prob),float(prob),str(2*prob-1)])
    if r in (0,1,3,6,8,10,11,12):
      print('physically_contacted_bath_bits',r,'unseen_bits',n-r,
            'EXACT_BAYES_OPTIMAL_SUCCESS',prob,'approx',float(prob),
            'readout_bit_prepared_yes','complete_reversible_probe_yes')
assert rows[-1][3]==1.
assert 0.5<rows[0][3]<0.500001
with Path(__file__).with_name('gtrcm_bounded_bath_history_access_results.csv').open('w',newline='') as f:
  writer=csv.writer(f)
  writer.writerow(['accessible_current_bath_bits','unseen_current_bath_bits',
   'optimal_success_exact_fraction','optimal_success_float',
   'observer_bias_2P_minus_1_exact'])
  writer.writerows(rows)
print('PASS 13 x 16384 EXACT local-comparator-state involutions and 13 exact rational Bayes-risk computations over 8192 physically weighted initial configurations')
print('OPEN: contact radius, duration, information transfer energy and source-lifetime are additional selected physical model assumptions.')
