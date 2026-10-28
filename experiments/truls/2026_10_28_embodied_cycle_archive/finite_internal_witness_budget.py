#!/usr/bin/env python3
"""Finite INTERNAL resource cost: first actual physical target/clock record under
two finite reversible bath wiring laws at L event attempts.
Exact rational event-distribution per physical tape, no external oracle.
Hellinger affinity multiplicative only for physically INDEPENDENT prepared
tape+recorder copies, an explicit extra resource.
"""
from fractions import Fraction
from math import sqrt,log,ceil
from pathlib import Path
import json
x=json.loads(Path(__file__).with_name('deterministic_reversible_bath_lift_results.json').read_text())
def prob(ep,init,L):
 d=next(s for s in x[ep]['internal_tape_tests'] if s['initial']==init and s['length']==L)
 return [Fraction(d['exact_target_first']),Fraction(d['exact_clock_first']),Fraction(d['exact_not_recorded'])]
def compute(a,b):
 p=list(map(float,a));q=list(map(float,b))
 bc=sum(sqrt(s*t) for s,t in zip(p,q))
 tv=sum(abs(s-t) for s,t in zip(p,q))/2
 kl=sum(s*log(s/t) for s,t in zip(p,q) if s)
 assert 0<bc<=1 and 0<=tv<=1
 # TV(P^M,Q^M)<=sqrt(1-BC^(2M)) for iid physical preparations,
 # hence equal-prior testing error P_error >= (1-sqrt(1-BC^(2M)))/2.
 # For desired error<=0.05, necessary M satisfying BC^(2M)<=0.19.
 M=ceil(log(.19)/(2*log(bc))) if bc<1 else None
 return {'total_variation_single_actual_record':tv,
         'Hellinger_BC_single_record':bc,'KL_p_to_q':kl,
         'necessary_independently_prepared_tapes_for_possible_bayes_error_5pct':M,
         'note':'Necessary, not sufficient, for error<=5%; includes physical preparation/recorder resources'}
def main():
 out={}
 for init in ('blank','hidden_triangle'):
  arr=[]
  for L in (1,2,4,8):
   a=prob('-1/10',init,L);b=prob('1/10',init,L)
   if a==b:
    row=dict(initial=init,attempts=L,exact_same_record_distribution=True,
             necessary_independently_prepared_tapes_for_possible_bayes_error_5pct=None)
   else:
    row=dict(initial=init,attempts=L,exact_same_record_distribution=False,**compute(a,b))
   arr.append(row);print('PASS resource limit',row,flush=True)
  out[init]=arr
 p=Path(__file__).with_name("finite_internal_witness_budget_results.json")
 p.write_text(json.dumps(out,indent=2))
 print('PASS exact physical-record-only distinguishability resource lower bounds; SAVED',p)
if __name__=='__main__':main()
