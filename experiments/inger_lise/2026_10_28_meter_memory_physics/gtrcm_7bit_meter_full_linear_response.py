#!/usr/bin/env python3
"""Exact 7-channel projected response of Inger Lise's physically embedded
reversible 7bit gate m'=m XOR n0(s), s'=C_{m'}(s).
Source code: original existing hex_collision_tables.cuh, NOT fitted to
the 5 CUDA seed datasets. Expand on the physically included meter instead
of silently treating it as an oracle.
Equilibrium Bernoulli(p)^6 x uniform m is EXACT stationary measure
under local gate, since N(s) conserved and gate bijective.
Streaming transports field channels but keeps m attached to site.
The 7x7 J is an explicit equilibrium projection; long wavelength
molecular-chaos closure is an added approximation, NOT full dynamics.
"""
from pathlib import Path
import re,numpy as np,sympy as S
p=Path(__file__).resolve().parent
src=(p/'hex_collision_tables.cuh').read_text()
tables={m.group(1):[int(z) for z in m.group(2).split(',')]
 for m in re.finditer(r'COLL_(\w+)\[64\] = \{([^}]+)',src)}
C0=np.array(tables['MIXED'],dtype=np.int16)
C1=np.array(tables['REVERSE'],dtype=np.int16)
assert all(C0[C1]==np.arange(64)) and all(C1[C0]==np.arange(64))
bits=np.array([[(s>>j)&1 for j in range(6)] for s in range(64)],dtype=np.int32)
vel=np.array([(1,0),(0,1),(-1,1),(-1,0),(0,-1),(1,-1),(0,0)],dtype=float)
Q=np.array([[2/3,-1/3],[-1/3,2/3]],float)
# physical input x=(field 6 occupation bits, local meter)
input=np.zeros((128,7),dtype=np.int64)
output=np.zeros_like(input)
for s in range(64):
 for m in range(2):
  row=s*2+m
  mm=m^int(bits[s,0])
  ss=int(C0[s] if mm==0 else C1[s])
  input[row,:6]=bits[s];input[row,6]=m
  output[row,:6]=bits[ss];output[row,6]=mm
assert len({tuple(z) for z in output})==128
for a,b in zip(input,output):
 assert sum(a[:6])==sum(b[:6])
 assert all((a[:6]@vel[:6,i])==(b[:6]@vel[:6,i]) for i in range(2))
p0=S.Rational(17,50)
states=[int(sum(input[r,:6])) for r in range(128)]
w=S.Matrix([p0**N*(1-p0)**(6-N)*S.Rational(1,2) for N in states])
assert sum(w)==1
variables=[p0]*6+[S.Rational(1,2)]
base=S.Matrix([[int(input[s,i])-variables[i] for i in range(7)] for s in range(128)])
out=S.Matrix([[int(output[s,i])-variables[i] for i in range(7)] for s in range(128)])
D=S.diag(*[1/(v*(1-v)) for v in variables])
J=(out.T*S.diag(*w)*base*D)
Jnp=np.array(J,dtype=float)
print('J_7x7_exact_rational_p0_17_50')
for row in J.tolist():print([str(S.factor(x)) for x in row])
charge=np.array([np.ones(6),vel[:6,0],vel[:6,1]],dtype=float).T
collected=np.vstack([charge,np.zeros((1,3))])
assert np.max(abs(collected.T@Jnp-collected.T))<1e-12
eig=np.linalg.eigvals(Jnp)
print('LOCAL_METER_ACTIVATED_COLLECTIVE_EIGS',np.round(eig,12))
assert np.count_nonzero(abs(eig-1)<1e-9)==3
print('SPECTRAL_GAP',1-max(abs(z) for z in eig if abs(z-1)>1e-9))
# Independently obtain projected velocity onto weighted conserved algebra.
# conserved e=(1,vx,vy,0) is invariant channel basis.
A=collected
P=A@np.linalg.inv(A.T@A)@A.T
for k in [(1,0),(0,1),(1,-1),(0.37,.42)]:
  speed=np.linalg.eigvals(np.linalg.inv(A.T@A)@(A.T@np.diag(vel@np.array(k))@A))
  target=np.array([-np.sqrt(np.array(k)@Q@np.array(k)),0,np.sqrt(np.array(k)@Q@np.array(k))])
  assert np.max(abs(np.sort(speed)-np.sort(target)))<1e-12,(k,speed,target)
print('PASS protected first-order sector speed sqrt(k.T Q k), despite meter coupling, PROVIDED local projected gap and chosen stream.')
# Actual no-fit 7x7 projection prediction at selected k0, compare passive
K=16*2*np.pi/2048
for k in [K/4,K/2,K,2*K,4*K]:
  U=np.diag(np.exp(-1j*k*vel[:,0]))@Jnp
  vals=np.linalg.eigvals(U)
  c=np.sqrt(2/3)
  osc=[z for z in vals if np.angle(z)>0]
  wave=min(osc,key=lambda z:abs(np.angle(z)-c*k))
  print('k',k,'omega',np.angle(wave),'damping',-np.log(abs(wave)),
        'c',np.angle(wave)/k,'damping_over_k2',-np.log(abs(wave))/k**2)
# Full 128x128 "molecular chaos" collision Markov operator has unit peripheral
# eigenvalues because micro-mapping is a permutation. The gap in J is
# a projection artifact of unresolved correlations, NOT microscopic loss.
import json
outp=p/'gtrcm_7bit_meter_full_linear_response_results.json'
outp.write_text(json.dumps({'status':'REP/DER/DEM, not GEN','p0':'17/50',
 'seven_by_seven_J_exact':[[str(S.factor(J[i,j])) for j in range(7)] for i in range(7)],
 'eigenvalues_7x7':[[float(z.real),float(z.imag)] for z in eig],
 'micro_gate_full_128_state_bijective':True,'exact_conservation':True,
 'projected_gap':float(1-max(abs(z) for z in eig if abs(z-1)>1e-9)),
 'scope':'stationary local Bernoulli x uniform meter; projected molecular chaos not exact spatial process'},indent=2))
print('PASS complete exact 128-state reversible local meter gate, equilibrium 7-mode Jacobian and protected hydrodynamic speed')
