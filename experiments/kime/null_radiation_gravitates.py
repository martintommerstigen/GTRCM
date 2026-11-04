#!/usr/bin/env python3
"""Kime R20: zero invariant photon rest mass != zero GR gravitational source.

Assumed classical Lorentzian metric diag(+---), null-dust stress energy,
and Einstein equations R_mu nu=κ T_mu nu for trace=0, Λ=0.
No metric, c, G, tensor or source law generated from GTRCM P0-P11.
"""
from fractions import Fraction

ETA=(1,-1,-1,-1)

def dot(a,b):
    return sum(ETA[i]*a[i]*b[i] for i in range(4))

def tensor_rho_k(rho,k):
    return [[rho*k[i]*k[j] for j in range(4)] for i in range(4)]

def trace(T):
    return sum(ETA[i]*T[i][i] for i in range(4))

def total_fourmomentum(ps):
    return tuple(sum(p[i] for p in ps) for i in range(4))

def main():
    rho=Fraction(3,2)
    null_direction=(1,1,0,0)
    assert dot(null_direction,null_direction)==0
    T=tensor_rho_k(rho,null_direction)
    assert trace(T)==0
    assert T[0][0]==rho
    # Einstein tensor equation in trace-free matter and Λ=0 implies
    # R_mu nu = κ T_mu nu with non-zero curvature components.
    # This conclusion is conditional on *already assuming GR*.
    assert T[0][0]!=0
    photon1=(1,1,0,0)
    photon2=(1,1,0,0)
    photon3=(1,-1,0,0)
    Pparallel=total_fourmomentum((photon1,photon2))
    Pcounter=total_fourmomentum((photon1,photon3))
    assert dot(Pparallel,Pparallel)==0
    assert dot(Pcounter,Pcounter)==4
    assert Pparallel[0]==Pcounter[0]==2
    print('null dust T^00:',str(rho),'nonzero; trace T:',str(trace(T)))
    print('two same-direction photon total invariant M²:',dot(Pparallel,Pparallel))
    print('two opposing photon total invariant M²:',dot(Pcounter,Pcounter))
    print('both four-momenta energy component: 2')
    print('Conditional Einstein curvature sourced by null T even when photon/system rest mass is zero.')
    print('NEG: gravitational source is not a function only of one scalar invariant mass.')
    print('LIMIT: Lorentz metric, stress-energy, spin-2 coupling, Einstein eq imported.')
if __name__=='__main__':
    main()
