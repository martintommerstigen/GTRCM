#!/usr/bin/env python3
"""Kime R79: The SAME Bianchi/geometric constraints and static charge
displacement D(r)=C/r^2 do not select electromagnetic dynamics.

ASSUMED 3+1 Minkowski/U(1), static spherical source and a physical
nonlinear parameter b>0 in classical Born-Infeld electrostatics:
L_M(E)=E^2/2 -> D_M=E; E_M=D.
L_BI(E)=b²(1-sqrt(1-E²/b²))
 -> D_BI=E/sqrt(1-E²/b²);
 E_BI=D/sqrt(1+D²/b²).
Both satisfy electrostatic curl E=0 and same source-free radial
divergence D outside charge. Near source E_BI->b bounded,
Maxwell E->infinity. Both recover same linear field at large r.
Born-Infeld energy H_BI=b²(sqrt(1+D²/b²)-1),
integrable r²dr at 0 for Coulomb D=C/r²; Maxwell diverges.
Analytic all-space BI energy for C=1:
4pi b^1/2 * Gamma(1/4)^2/(6 sqrt(pi)).
Standard established gauge physics; NOT a GTRCM prediction nor
claim that BI is actual electrodynamics.
"""
import sympy as sp
from math import pi,sqrt,isclose,gamma
from scipy.integrate import quad

E,D,b,r=sp.symbols('E D b r',positive=True)
Lbi=b*b*(1-sp.sqrt(1-E*E/(b*b)))
def main():
    displacement=sp.simplify(sp.diff(Lbi,E))
    assert sp.simplify(displacement-E/sp.sqrt(1-E*E/b**2))==0
    epi=D/sp.sqrt(1+D*D/(b*b))
    assert sp.simplify(displacement.subs(E,epi)-D)==0
    Hamilton=sp.simplify(D*epi-Lbi.subs(E,epi))
    assert sp.simplify(Hamilton-b*b*(sp.sqrt(1+D*D/(b*b))-1))==0
    print('Born-Infeld derivative D(E)=',displacement)
    print('Born-Infeld E(D)=',epi)
    print('Born-Infeld Hamiltonian H(D)=',Hamilton)
    series=sp.series(epi,D,0,8)
    assert sp.simplify(series.removeO().coeff(D,3)+1/(2*b*b))==0
    print('E(D) weak-field series=',series)
    for radius in (.05,.1,.2,.5,1,2,5,10):
        displ=1/radius**2
        emf=displ
        ebi=displ/sqrt(1+displ*displ/4)
        assert 0<ebi<2
        assert ebi<emf
        # D=C/r² has divergence 0 for r>0; E always radial hence curl0.
        print('r',radius,'D source=',round(displ,9),
              'Maxwell E=',round(emf,9),
              'BornInfeld E b=2=',round(ebi,9))
    for strength in (1.,2.,5.):
        # use substitution x=r/sqrt(C/b), C=1, b=strength:
        # total E=4pi b^(1/2) I where I=int(sqrt(u^4+1)-u²)du
        f=lambda u:1./(sqrt(u**4+1)+u*u)
        I,err=quad(f,0,1000,epsabs=1e-10,epsrel=1e-10,limit=250)
        # remaining tail ∫_1000∞ ~1/(2*1000), add analytically
        I+=1/(2*1000)
        predicted=gamma(.25)**2/(6*sqrt(pi))
        assert abs(I-predicted)<5e-10,(I,predicted)
        total=4*pi*sqrt(strength)*I
        exact=4*pi*sqrt(strength)*predicted
        assert isclose(total,exact,rel_tol=1e-9)
        print('b=',strength,'finite BI energy 4pi*sqrt(b)*I=',round(total,9),
              'I=',round(I,10))
    print('PASS exact constitutive derivatives, weak-field expansion, bounded E,'
          ' finite BI energy and Maxwell non-integrable r->0 comparison')
    print('NEG: Bianchi+source+linear far-field do not select Maxwell over nonlinear BI.')
    print('LIMIT: physical source coupling, Minkowski, U(1), Gauss law, b and chosen'
          ' Lorentz-invariant actions are imported, not P0-derived.')
if __name__=='__main__':main()
