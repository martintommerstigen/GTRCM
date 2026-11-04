#!/usr/bin/env python3
"""Kime R88: a stronger source-vs-instrument nonidentifiability that
survives LOCAL SENSOR CALIBRATION and NONTRIVIAL CHANGING SOURCES.

Model S (source n-way interaction):
  CTMC subset-flip rates r_+(S)=1+delta (-1)^|S|, delta=.01.
  Sensor readout y_i = x_i(t_i) XOR z_i; noise z_i INDEPENDENT,
  P(z_i=1)=eps=.2.

Model I (instrument n-way shared ancilla):
  CTMC subset-flip rates r_0(S)=1 (delta=0); source still actively
  changes and has exactly the same EVERY PROPER timed-record law.
  Sensors locally report y_i = x_i(t_i) XOR z_i. Noise is shared
  nontrivially:
    q_theta(z)=q_independent(z)+theta * chi_N(z)/2^n.
  Every PROPER noise marginal and every local eps=.2 is IDENTICAL
  to q_independent (by Walsh orthogonality). The only sensor difference
  is the full n-channel error parity. q_theta remains strictly
  positive for the selected small physical theta.

Choose theta=v*(C_source/C_base-1), v=(1-2eps)^n,
C_source=exp(-2^n*tlast+2^n delta*tfirst),
C_base=exp(-2^n*tlast).
Then all proper and full output WALSH moments agree, so every passive
joint record probability is identical even though the correlated
source vs correlated instrument are physically different.

A same-baseline HARD RESET of WORLD to zero BETWEEN first and second
local records destroys source-only n-way correlations (each temporal
group is a proper subsystem with identical laws). The shared
instrument's n-way error remains, allowing a difference detectable
only by FULL joint comparison after reset.
The reset is invasive and must not alter instrument shared noise.

This proves observed collective parity plus all local error
calibrations cannot select the cause without source-provenance-correct
intervention. It does not imply actual sensor conspiracies or P0-GEN.
"""
from itertools import product
from math import exp,isclose
from collections import defaultdict
import numpy as np
from scipy.linalg import expm

def Q(n,delta):
    size=1<<n
    out=np.zeros((size,size))
    for x in range(size):
        for m in range(1,size):
            out[x,x^m]=1+delta*(-1)**m.bit_count()
        out[x,x]=-sum(out[x,y] for y in range(size) if y!=x)
    assert np.max(abs(out.sum(axis=1)))<1e-12
    return out

def timed(n,times,delta,reset=None):
    size=1<<n
    mat=np.zeros((size,size))
    mat[0,0]=1.
    events=[(t,'read',i) for i,t in enumerate(times)]
    if reset is not None:events.append((reset,'reset',None))
    events.sort(key=lambda x:x[0])
    g=Q(n,delta)
    last=0
    for t,kind,index in events:
        mat=expm(g.T*(t-last))@mat
        if kind=='reset':
            mat[0,:]=mat.sum(axis=0)
            mat[1:,:]=0
        else:
            nxt=np.zeros_like(mat)
            for world in range(size):
                for record in range(size):
                    nxt[world,record^(((world>>index)&1)<<index)]+=mat[world,record]
            mat=nxt
        last=t
    p=mat.sum(axis=0)
    assert isclose(sum(p),1.,abs_tol=1e-10)
    return p

def noise(n,eps,theta=0):
    size=1<<n
    out=np.array([np.prod([eps if z>>i&1 else 1-eps
                           for i in range(n)])
                  +theta*(-1)**z.bit_count()/size
                  for z in range(size)],float)
    assert np.min(out)>0 and abs(out.sum()-1)<1e-12,(n,theta,min(out))
    return out

def obs(p,q):
    n=int(np.log2(len(p)))
    return np.array([sum(p[x]*q[y^x] for x in range(1<<n))
                     for y in range(1<<n)])

def walsh(p,mask):
    return sum(((-1)**(x&mask).bit_count())*p[x] for x in range(len(p)))

def tv(p,q):return float(np.sum(abs(p-q))/2)

def marginal(p,n,subset):
    out=defaultdict(float)
    for x,v in enumerate(p):out[x&subset]+=v
    return out

def verify(n,times,reset,eps=.2,delta=.01):
    size=1<<n
    Psrc=timed(n,times,delta)
    Pbase=timed(n,times,0)
    Csrc=exp(-size*max(times)+size*delta*min(times))
    Cbase=exp(-size*max(times))
    assert abs(walsh(Psrc,size-1)-Csrc)<1e-12
    assert abs(walsh(Pbase,size-1)-Cbase)<1e-12
    for mask in range(1,size-1):
        assert tv(np.array(list(marginal(Psrc,n,mask).values())),
                  np.array(list(marginal(Pbase,n,mask).values())))<1e-11
    vind=(1-2*eps)**n
    theta=vind*(Csrc/Cbase-1)
    Qind=noise(n,eps,0)
    Qcorr=noise(n,eps,theta)
    for mask in range(1,size-1):
        a=marginal(Qind,n,mask)
        b=marginal(Qcorr,n,mask)
        assert all(abs(a[k]-b[k])<1e-14 for k in a)
    base_source=obs(Psrc,Qind)
    base_instr=obs(Pbase,Qcorr)
    assert tv(base_source,base_instr)<1e-11
    assert min(Qcorr)>0
    # Deterministic initial bit translations remain indistinguishable.
    for shift in range(size):
        a=np.array([base_source[y^shift] for y in range(size)])
        b=np.array([base_instr[y^shift] for y in range(size)])
        assert tv(a,b)<1e-11
    reset_source_world=timed(n,times,delta,reset)
    reset_base_world=timed(n,times,0,reset)
    assert tv(reset_source_world,reset_base_world)<1e-11
    outsrc=obs(reset_source_world,Qind)
    outinstr=obs(reset_base_world,Qcorr)
    assert tv(outsrc,outinstr)>0
    for mask in range(1,size-1):
        a=marginal(outsrc,n,mask);b=marginal(outinstr,n,mask)
        assert all(abs(a[k]-b[k])<1e-11 for k in a)
    analytic=.5*abs(theta*walsh(reset_base_world,size-1))
    assert isclose(tv(outsrc,outinstr),analytic,rel_tol=1e-7,abs_tol=1e-12)
    print('n',n,'sigma source delta',delta,'noise flip eps',eps,
          'sensor common cause theta=',round(theta,12))
    print('   source CTMC full moment',round(Csrc,12),
          'base-source CTMC full moment',round(Cbase,12))
    print('   PASSIVE full output TV=',round(tv(base_source,base_instr),14),
          'n local sensor error marginals identical')
    print('   RESET at',reset,'after first record: source-world full TV',
          round(tv(reset_source_world,reset_base_world),13))
    print('   POST-RESET full output TV=',round(tv(outsrc,outinstr),12),
          'analytic=',round(analytic,12))
    return tv(outsrc,outinstr)

def main():
    a=verify(3,(.1,.15,.2),.125)
    b=verify(4,(.08,.12,.16,.2),.1)
    assert a>1e-4 and b>1e-5
    print('PASS identical passive complete records in two fully dynamic'
          ' source models with identically calibrated all proper sensor noises.')
    print('Only a physically controlled world reset plus n-way final comparison'
          ' distinguishes source-vs-instrument attribution in these models.')
    print('LIMIT: selected shared noise distribution and reset causal isolation are'
          ' unverified physical assumptions; no actual natural-law selection.')
if __name__=='__main__':main()
