#!/usr/bin/env python3
"""Exact finite-bath Mori memory: the ONE physically existing channel
register, when reused after each event, makes the reversible total
microevent F satisfy F^2=id. Projected source+clock+archive evolution
then is NOT the homogeneous P^2 predicted by an imaginary continually
refreshed bath. All probabilities are exact rationals, no external clock.
"""
from pathlib import Path
from fractions import Fraction
import sympy as sp,json
from reciprocal_observer_holonomy_law_family import All,Ix
from deterministic_reversible_bath_lift import construct,microstep,reverse_microstep,N,D
def audit(ep):
 Q,F,degree=construct(ep)
 root=Ix[(0,0,0)]
 changed_first=0;retained_actual_witness=0
 for x in range(N):
  for r in range(D):
   first=microstep((x,0,[r],[0]),F)
   after=microstep(first,F)
   assert after[0]==x and after[1]==0 and after[2]==[r]
   if after[3][0]!=0:retained_actual_witness+=1
   undo=reverse_microstep(after,F)
   return_to_origin=reverse_microstep(undo,F)
   assert return_to_origin==(x,0,[r],[0])
   if undo[0]!=first[0]:raise AssertionError('wrong reconstructed intermediate source')
   if first[0]!=x:changed_first+=1
 first_changed_root=sum(int(F[root][r][0]!=root) for r in range(D))
 actual_after2=Fraction(1)
 expected_fresh=sum((sp.Rational(Q[root,i],10) if i!=root else 1+sp.Rational(Q[root,root],10))*
                     (sp.Rational(Q[i,root],10) if i!=root else 1+sp.Rational(Q[i,i],10))
                     for i in range(N))
 assert expected_fresh!=1
 return dict(epsilon=str(ep),physical_fine_states_checked=N*D,
             actual_one_register_reuse_P_root_at_two=1,
             falsely_assumed_fresh_bath_P_root_at_two=str(expected_fresh),
             first_attempt_physical_source_change_ports_at_root=first_changed_root,
             actually_changed_after_any_two_physical_attempts=0,
             source_memory_and_internal_clock_return_exact_after_two=True,
             physical_witness_archive_nonzero_after_two_for_this_many_fine_preparations=retained_actual_witness,
             physical_event_memory_may_persist_despite_source_bath_recurrence=retained_actual_witness>0)

def main():
 out=[audit(x) for x in (-sp.Rational(1,10),sp.Rational(0),sp.Rational(1,10))]
 for x in out:print('PASS',x,flush=True)
 p=Path(__file__).with_name('finite_bath_exact_mori_recurrence_results.json')
 p.write_text(json.dumps(out,indent=2))
 print('PASS finite physical bath itself changes full coarse future: internal memory dependence, not an ontic past reservoir; SAVED',p)
if __name__=='__main__':main()
