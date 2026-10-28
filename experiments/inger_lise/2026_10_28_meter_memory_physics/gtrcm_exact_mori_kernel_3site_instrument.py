#!/usr/bin/env python3
"""Exact finite equilibrium projection-memory return within 7bit/site
3-site ring, 2^21 full reversible microstates. No stochastic simulations.

Represent physical one-site Fourier observables as:
A_j = 2 b_{j,0}-b_{j,1}-b_{j,2}
B_j = b_{j,1}-b_{j,2}
Z_j = (A_j + i sqrt(3) B_j)/2 (k=2pi/3).
At p=.5 all 2^21 worlds have equal weight. Fourier observable
covariance C_t[i,j]= E[Z_i(t) conj(Z_j(0))]/(3/4).
Use exact integer dot products (within 2^53) for numerators.
The discrete projected memory is:
 A=C_1;
 M_0=C_2-A^2
 M_1=C_3-A C_2-M_0 A
 ...
The full microscopic map is permutation/unitary; nonzero M_k means
a 7-observable Boltzmann/Markov projection discards physically active
correlations. NOT a fundamental photon/spin2 mechanism.
"""
import numpy as np,re,json,math
from pathlib import Path
p=Path(__file__).resolve().parent
src=(p/'hex_collision_tables.cuh').read_text()
tables={z.group(1):np.array([int(a) for a in z.group(2).split(',')],np.uint8)
 for z in re.finditer(r'COLL_(\w+)\[64\] = \{([^}]+)',src)}
v=np.array([(1,0),(0,1),(-1,1),(-1,0),(0,-1),(1,-1),(0,0)],dtype=int)
L=3;N=1<<21
world=np.arange(N,dtype=np.uint32)
bits7=np.array([[(a>>j)&1 for j in range(7)] for a in range(128)],dtype=np.int8)
def registers(a):
  bits=np.stack([bits7[((a>>(7*j))&127)] for j in range(L)],axis=1)
  A=(2*bits[:,0,:]-bits[:,1,:]-bits[:,2,:]).astype(np.float64)
  B=(bits[:,1,:]-bits[:,2,:]).astype(np.float64)
  return A,B
A0,B0=registers(world)
result={}
for mode in (0,1):
  lut=np.empty(128,dtype=np.uint8)
  for s in range(64):
    for m in (0,1):
      mm=(m^(s&1)) if mode else m
      ss=int((tables['REVERSE'] if mm else tables['MIXED'])[s]) if mode else int(tables['MIXED'][s])
      lut[s+(m<<6)]=ss|(mm<<6)
  def evolve(states):
    fromstates=np.stack([((states>>(7*j))&127).astype(np.uint8) for j in range(L)],axis=1)
    col=lut[fromstates]
    nxt=col&64
    for i,(dx,dy) in enumerate(v[:6]):
      nxt|=np.roll(col,-int(dx),axis=1)&(1<<i)
    out=np.zeros(len(states),dtype=np.uint32)
    for i in range(L):out |= nxt[:,i].astype(np.uint32)<<(7*i)
    return out
  cur=world.copy()
  C=[]
  table=[]
  for t in range(7):
    At,Bt=registers(cur)
    aa=At.T@A0
    bb=Bt.T@B0
    ba=Bt.T@A0
    ab=At.T@B0
    # all exact integer entries via float64 dot of small-valued integer arrays
    scale=3*N
    Cn=(aa+3*bb + 1j*np.sqrt(3)*(ba-ab))/scale
    C.append(Cn)
    if t==0:assert np.max(abs(Cn-np.eye(7)))<1e-12
    cur=evolve(cur)
  # The Markov 7x7 matrix must match exact microscopic 1-step C1
  b=np.array([[(st>>j)&1 for j in range(7)] for st in range(128)],float)
  out=b[lut]
  J=((out-.5).T@(b-.5))/128/.25
  k=2*np.pi/3
  # Fourier covariance sign from an evolved row observable is -k.
  expected=np.diag(np.exp(-1j*k*v[:,0]))@J
  assert np.max(abs(C[1]-expected))<1e-12
  M=[]
  for n in range(0,5):
    # C_(n+2)= A C_(n+1)+ sum_{j=0}^{n} M_j C_(n-j)
    resid=C[n+2]-C[1]@C[n+1]
    for j in range(n):
      resid=resid-M[j]@C[n-j]
    M.append(resid)
  density=np.array([1,1,1,1,1,1,0],float)
  def projected_density(t):
    return float(np.real(density@C[t]@density/6))
  print('LAW',mode,'EXACT_ROUNDTRIP_MICRO_2POW21_STATES','R1_against_U',np.max(abs(C[1]-expected)))
  for t in range(7):
    print('t',t,'FULL_DENSITY_CORR',round(projected_density(t),10),
        '7CHANNEL_MARKOV',round(float(np.real(density@np.linalg.matrix_power(C[1],t)@density/6)),10))
  for t,matrix in enumerate(M):
    print('MEMORY_OPERATOR',t,'frobenius_norm',round(float(np.linalg.norm(matrix)),10),
          'density_direction_real',round(float(np.real(density@matrix@density/6)),10))
  assert any(np.linalg.norm(mat)>1e-7 for mat in M)
  result[mode]={'exact_one_step_maxerr':float(np.max(abs(C[1]-expected))),
   'memory_operator_norms':list(map(lambda m:float(np.linalg.norm(m)),M)),
   'first_strong_memory_index':next(j for j,mat in enumerate(M) if np.linalg.norm(mat)>1e-8),
   'density_full_correlations':[projected_density(t) for t in range(7)],
   'density_7channel_markov':[float(np.real(density@np.linalg.matrix_power(C[1],t)@density/6)) for t in range(7)]}
outpath=p/'gtrcm_exact_mori_kernel_3site_instrument_results.json'
outpath.write_text(json.dumps({'status':'REP/DER/DEM/NEG','N_exact_microstates':N,'L':L,
   'all_micro_dynamics_permutation':True,'all_full_equilibrium_measure_stationary':True,
   'passive':result[0],'active':result[1]},indent=2))
print('PASS exact microscopic projection-memory nonzero despite whole-world invertibility')
