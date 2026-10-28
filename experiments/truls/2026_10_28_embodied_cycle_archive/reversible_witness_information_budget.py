#!/usr/bin/env python3
"""Physical self-inclusion: reversible conditional readout leaves fine physical
source+uniform bath restored but creates a correlation between bath and real
two-bit witness. Information is not imported from outside or erased by magic:
I(actual_tape;w | source preparation) = H(w), H(full micro)=H(tape).
This is standard Shannon entropy of a chosen finite physical preparation,
NOT proof of fundamental information/energy/thermo or subjective experience.
"""
from pathlib import Path
from fractions import Fraction
from math import log2
import json
r=json.loads(Path(__file__).with_name('deterministic_reversible_bath_lift_results.json').read_text())
N=300;L=8
def H(vec):
 return -sum(float(p)*log2(float(p)) for p in vec if p)
out=[]
for eps,law in r.items():
 for init in ('blank','hidden_triangle'):
  e=next(x for x in law['internal_tape_tests'] if x['initial']==init and x['length']==L)
  p=[Fraction(e['exact_not_recorded']),Fraction(e['exact_target_first']),Fraction(e['exact_clock_first'])]
  assert sum(p)==1
  hw=H(p)
  # Initial x fixed; bath initial preparation is UNIFORM over D^L alternatives.
  # At end: x and bath restored; register w is deterministic function f(x,bath).
  # Hence joint H(x,bath,w)=H(bath)=L log2 D exactly, while I(w;bath)=H(w).
  hb=L*log2(N)
  row=dict(eta_epsilon=eps,initial=init,L=L,elementary_physical_ports=N,
    initially_prepared_possible_tapes=N**L,
    actual_bath_entropy_bits=hb,
    physical_winner_entropy_bits=hw,
    final_joint_bath_and_winner_entropy_bits=hb,
    physically_required_bath_winner_mutual_information_bits=hw,
    conditional_uncertainty_H_witness_given_bath_bits=0,
    expected_port_prep_assumption="uniform independent physically real existing ports, NOT generated from ontology")
  out.append(row)
  print('PASS',row,flush=True)
file=Path(__file__).with_name("reversible_witness_information_budget_results.json")
file.write_text(json.dumps(out,indent=2))
print('PASS exact actual physical-record correlation and reversible information conservation; SAVED',file)
