#!/usr/bin/env python3
"""A reversible FINITE-energy physical lift of the previously assumed
energy-degenerate 7bit source+meter gate:
  field s sixbits, meter m bit, local battery reserve r>=0.
  H=N(s)+eps*m+r  (all chosen REP, eps=1)
On each isolated local energy shell h=N(s)+E where E=m+r:
 - if E=0: m=r=0, use reversible passive C0 on field.
 - if E>=1: apply active 7bit gate m'=m XOR n0(s),
   s'=C_{m'}(s), battery r'=E-m'.
This gives a bijection of EVERY finite fixed-energy shell and exact
total energy conservation including meter. It does NOT generate a
thermodynamic free energy, reset, 3+1, quantum, gravitation or a
positive dissipated cost per event. It demonstrates that energy
conservation does not select observation/no-observation without
an actually available reservoir.
"""
from pathlib import Path
import re,json
from fractions import Fraction
from math import log2
txt=Path(__file__).with_name('hex_collision_tables.cuh').read_text()
t={m.group(1):tuple(int(z) for z in m.group(2).split(','))
for m in re.finditer(r'COLL_(\w+)\[64\] = \{([^}]+)',txt)}
C0,C1=t['MIXED'],t['REVERSE']
def step(s,m,r):
 E=m+r
 if E==0:
  return C0[s],0,0
 mp=m^(s&1)
 sp=(C1 if mp else C0)[s]
 return sp,mp,E-mp
def inv(sp,mp,rp):
 E=mp+rp
 if E==0:return C1[sp],0,0
 s=(C0 if mp else C1)[sp]
 m=mp^(s&1)
 return s,m,E-m
data=[]
for E in range(0,13):
 states=[(s,m,E-m) for s in range(64) for m in ((0,) if E==0 else (0,1))]
 out=[step(*x) for x in states]
 assert len(set(out))==len(states)
 assert all(inv(*y)==x for x,y in zip(states,out))
 assert all(x[0].bit_count()+x[1]+x[2]==y[0].bit_count()+y[1]+y[2]
            for x,y in zip(states,out))
 if E>=1:
  assert all(x[0].bit_count()==y[0].bit_count() for x,y in zip(states,out))
 data.append({'local_battery_plus_meter_energy_shell':E,
 'worlds':len(states),'exact_energy_and_number_conserved':True,
 'bijective_and_invertible':True,'physical_sensor_active':E>=1})
 print('BATTERY_PLUS_METER_E',E,'local_full_joint_states',len(states),
       'active_meter',E>=1,'INVERSE_AND_H_PASS')
p=Fraction(17,50)
h2=lambda x:-(float(x)*log2(float(x))+(1-float(x))*log2(1-float(x)))
print('PREPARED_m0_r0: sensor unavailable, field C0, information record=0')
print('PREPARED_m0_r1: sensor readout n0, record H2(p)=',h2(p),
      'but battery r1 must be physically prepared and becomes coupled to outcome')
print('ENERGY LIFT DOES NOT ACCOUNT FOR PREPARATION OR BLANK MEMORY ENTROPY.')
Path(__file__).with_name('gtrcm_meter_energy_lift_capacity_results.json').write_text(json.dumps(
{'shell_tests':data,'local_claim':'total H=N+m+r conserved under local chosen gate',
'field_transport_physics':'global H conserved if directed streaming preserves total N and battery/meter stay at site',
'limitations':'a battery and its energy units are selected REP; no meter reset heat theorem, no generated matter or spacetime',
'status':'REP/DER/DEM/NEG'},indent=2))
