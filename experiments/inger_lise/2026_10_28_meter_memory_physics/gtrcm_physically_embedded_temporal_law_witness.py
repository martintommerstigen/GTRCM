#!/usr/bin/env python3
"""Exact temporal sensor-law witness. Same full microscopic equilibrium
for two different reversible local gates; observer has to do a REAL
two-time physical experiment to distinguish. No free time outside the
model: consecutive updates are only a chosen REPRESENTATION of two
locally implementable transition compositions.

Passive field+meter: s'=C0(s), m'=m.
Active: m'=m XOR n0(s), s'=C_m'(s) with C1=C0^-1.
Both preserve entire finite product Bernoulli(p)^6 x uniform m measure
under chosen local collision, and under streaming on finite lattice.
Their local equilibrium entropies, one-time field and meter distributions
are IDENTICAL. But m=m' temporal agreement differs:
 passive P(m'=m)=1, active P(m'=m)=1-p.
Internal physical memory: r'=r XOR m before event; z'=z XOR m'
after; with r=z=0, accessible witness d=r' XOR z'=m XOR m'
 (=0 passive; =n0 active). The total local map is bijective.
"""
from pathlib import Path
import re,math,json
from itertools import product
from fractions import Fraction
import numpy as np
txt=Path(__file__).with_name('hex_collision_tables.cuh').read_text()
maps={m.group(1):tuple(int(v) for v in m.group(2).split(','))
for m in re.finditer(r'COLL_(\w+)\[64\] = \{([^}]+)',txt)}
C0,C1=maps['MIXED'],maps['REVERSE']
assert all(C0[C1[s]]==s and C1[C0[s]]==s for s in range(64))
p=Fraction(17,50)
W={s:p**s.bit_count()*(1-p)**(6-s.bit_count()) for s in range(64)}
assert sum(W.values())==1
H=lambda x:0 if x in (0,1) else -float(x)*math.log2(float(x))-float(1-x)*math.log2(float(1-x))
def map_gate(s,m,mode):
 if mode==0:return C0[s],m
 mm=m^(s&1)
 return (C1 if mm else C0)[s],mm
for mode in (0,1):
    # Exact equilibrium of entire joint 128-state local measure
    outputs={}
    for s,m in product(range(64),range(2)):
      out=map_gate(s,m,mode)
      outputs[out]=outputs.get(out,Fraction(0))+W[s]/2
    assert len(outputs)==128
    assert all(outputs[s,m]==W[s]/2 for s,m in product(range(64),range(2)))
    # Physical two-time probes with r=z=0 on same local event:
    temporal={}
    for s,m in product(range(64),range(2)):
      ss,mm=map_gate(s,m,mode)
      mark=m^mm
      temporal[mark]=temporal.get(mark,Fraction(0))+W[s]/2
    assert temporal.get(1,Fraction(0))==(p if mode==1 else 0)
    if mode==0:assert temporal[0]==1
    else:assert temporal[0]==1-p
    print('LAW',('PASSIVE','ACTIVE')[mode],
          'EXACT_EQUILIBRIUM_JOINT_128_STATES_IDENTICAL_TO_INITIAL=YES',
          'P_m_changes',temporal.get(1,0),
          'I_current_source_meter=0',
          'H_meter_previous_versus_current_mutual',1-(H(p) if mode==1 else 0))
    allout=set()
    for s,m,r,z in product(range(64),range(2),range(2),range(2)):
      r1=r^m
      ss,mm=map_gate(s,m,mode)
      z1=z^mm
      out=(ss,mm,r1,z1)
      allout.add(out)
      if r==z==0:assert r1^z1==(0 if mode==0 else s&1)
    assert len(allout)==512
    print('LAW',mode,'PASS FULL 512-STATE MEASUREMENT+LAW COMPOSITION BIJECTIVE')
success=[{'probes':n,'optimal_equal_prior_success':1-.5*float(1-p)**n,
          'number_of_prepared_temporal_bit_registers':2*n}
          for n in (1,2,3,4,5,10,15)]
print('EXACT_CONDITIONAL_MULTI_SAMPLE_OPTIMAL_SUCCESS',success)
print('NOTE the independence of n probes is an additional world-preparation contract; a single reversible interacting field does not guarantee iid fresh sources.')
Path(__file__).with_name('gtrcm_physically_embedded_temporal_law_witness_results.json').write_text(
 json.dumps({'p':'17/50','uniform_homogeneous_full_joint_measure_invariant_both_laws':True,
 'P_meter_flip_passive':0,'P_meter_flip_active':str(p),
 'meter_temporal_mi_passive':1,'meter_temporal_mi_active':1-H(p),
 'same_single_time_marginals':True,
 'full_four_register_512_worlds_bijective_both_laws':True,
 'conditional_independent_probe_success':success,
 'status':'REP/DER/DEM; not GEN nor universal measurement law'},indent=2))
