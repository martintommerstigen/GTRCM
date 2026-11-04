#!/usr/bin/env python3
"""Kime R56: conditional relativistic mass gaps from DIFFERENCE COUPLINGS,
without bare mass for any uncoupled field.

Four assumed real scalar fields phi_i in already-given 1+1 Minkowski:
 L = 1/2 sum_i[(d_t phi_i)^2-(d_x phi_i)^2]
     - kappa/2 sum_{(i,j) in E}(phi_i-phi_j)^2.
Field equations: phi_tt - phi_xx + kappa L_graph phi=0.
For eigenvector L_graph u=lambda u, dispersion is omega²=k²+kappa*lambda;
m_eff²=kappa*lambda (hbar=c=1).
Different EDGE STRUCTURES, same bare field kinetic energy/coupling kappa,
produce different emergent mode masses; connected graphs always have one
gapless uniform/diagonal shift mode. This is established coupled-field
normal-mode mathematics; interaction IS a relative-field mass term and
the graph is a PRE-GIVEN representation, NOT GTRCM GEN of particle mass.
"""
import sympy as s
import numpy as np

graphs={
    "path4":((0,1),(1,2),(2,3)),
    "cycle4":((0,1),(1,2),(2,3),(3,0)),
    "complete4":tuple((i,j) for i in range(4) for j in range(i+1,4)),
    "disconnected_pair":((0,1),)
}
expected={
    "path4":(0,2-s.sqrt(2),2,2+s.sqrt(2)),
    "cycle4":(0,2,2,4),
    "complete4":(0,4,4,4),
    "disconnected_pair":(0,0,0,2)
}

def graph_lap(edges):
    L=s.zeros(4)
    for i,j in edges:
        L[i,i]+=1; L[j,j]+=1; L[i,j]-=1; L[j,i]-=1
    return L

def main():
    kappa=s.Rational(3,2)
    checks=0
    for name,edges in graphs.items():
        L=graph_lap(edges)
        assert L==L.T
        assert L*s.ones(4,1)==s.zeros(4,1)
        computed=[]
        for lam,mul in L.eigenvals().items():
            computed += [lam]*mul
        actual=tuple(sorted(computed,key=lambda x: float(x)))
        target=expected[name]
        assert len(actual)==len(target)
        for a,b in zip(actual,target):
            assert s.simplify(a-b)==0
            checks+=1
        for wavek in (s.Rational(0),s.Rational(1),s.Rational(7,3)):
            M=wavek**2*s.eye(4)+kappa*L
            values=list(M.eigenvals().items())
            spectrum=sorted([float(val) for val,mul in values for _ in range(mul)])
            predicted=sorted([float(wavek**2+kappa*v) for v in actual])
            assert np.allclose(spectrum,predicted,atol=1e-12)
            checks+=4
        print(name, 'Laplacian eigenvalues',actual,
              'm_eff² for kappa=3/2',tuple(s.simplify(kappa*x) for x in actual))
    # Two uncoupled bare fields have only wave relation omega²=k²
    # but interaction changes relative/anti-symmetric eigenmode.
    two=s.Matrix([[1,-1],[-1,1]])
    assert sorted(two.eigenvals().keys())==[0,2]
    print('two fields interaction-only relative mode: m²=2*kappa, common mode m²=0')
    print('PASS',checks,'exact spectral and independent numerical dispersion checks')
    print('POS: under a Lorentz scalar kinetic completion, relative change'
          ' coupling can produce effective mass gaps with no bare individual mass.')
    print('LIMIT: existing scalar fields, space, clocks, Minkowski, chosen graph and'
          ' kappa, second-order action all ASSUMED. No universal GR mass law GEN.')
if __name__=='__main__':main()
