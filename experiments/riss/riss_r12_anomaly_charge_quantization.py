#!/usr/bin/env python3
"""Riss R12: conditional *actual Standard Model physics* charge derivation.

Assumed, NOT GTRCM-derived: SU(3)xSU(2)xU(1) chiral representations of one
Standard Model generation, Higgs SU(2) doublet, gauge-invariant renormalizable
Yukawa terms, quantum gauge-anomaly cancellation. No right-handed neutrino in
minimal field set. Derive hypercharge ratios and actual electric charges from
consistency, not by entering the desired charge assignments as equations.

Counterexample: adding a Dirac right-handed neutrino permits continuous B-L
hypercharge shifts despite the same local perturbative anomaly constraints.
Conditional Majorana mass gauge invariance or exact neutrino neutrality
restores one-parameter ambiguity removal; neither is assumed empirically.
"""
from sympy import symbols, Eq, solve, factor, expand, simplify, Matrix, Rational as F

CHECKS=[]
def check(label,value):
    assert bool(value),label
    CHECKS.append(label)

q,l,u,d,e,h,nu,delta=symbols('q l u d e h nu delta', real=True)

def mixed_color(q,l,u,d,e,nu=None):return 2*q-u-d

def mixed_weak(q,l,u,d,e,nu=None):return 3*q+l

def mixed_gravity(q,l,u,d,e,nu=None):
    return 6*q-3*u-3*d+2*l-e-(nu if nu is not None else 0)

def cubic(q,l,u,d,e,nu=None):
    return 6*q**3-3*u**3-3*d**3+2*l**3-e**3-(nu**3 if nu is not None else 0)

def minimal_generation():
    # Yukawa gauge invariance: y_u=y_q+y_H, y_d=y_q-y_H, y_e=y_l-y_H.
    # SU(2)^2U(1) and mixed gravitational-U(1) anomaly cancellation:
    equations=[u-q-h,d-q+h,e-l+h,mixed_weak(q,l,u,d,e),mixed_gravity(q,l,u,d,e)]
    result=solve(equations,[q,l,u,d,e],dict=True)
    check('unique solution over hypercharge normalization h',len(result)==1)
    s=result[0]
    expected={q:h/3,l:-h,u:4*h/3,d:-2*h/3,e:-2*h}
    for var in expected:
        check('derived symbolic hypercharge '+str(var),simplify(s[var]-expected[var])==0)
    check('color anomaly cancels for symbolic h',simplify(mixed_color(s[q],s[l],s[u],s[d],s[e]))==0)
    check('weak anomaly cancels for symbolic h',simplify(mixed_weak(s[q],s[l],s[u],s[d],s[e]))==0)
    check('gravitational mixed anomaly cancels',simplify(mixed_gravity(s[q],s[l],s[u],s[d],s[e]))==0)
    check('cubic hypercharge anomaly cancels for symbolic h',simplify(cubic(s[q],s[l],s[u],s[d],s[e]))==0)
    check('number of weak left-handed doublets 3 color quark + 1 lepton is even',(3+1)%2==0)
    # A independent derivation using only the other anomaly, not gravity.
    # After Yukawa + SU2, cubic anomaly is (h-3q)^3.
    reduced= factor(cubic(q,-3*q,q+h,q-h,-3*q-h))
    check('cubic factorization forces q=h/3 in real field',simplify(reduced-(h-3*q)**3)==0)
    # Conventional normalization: Higgs hypercharge +1/2, Q=T3+Y.
    charges={
        'up_L': F(1,2)+s[q].subs(h,F(1,2)),
        'down_L':-F(1,2)+s[q].subs(h,F(1,2)),
        'nu_e_L':F(1,2)+s[l].subs(h,F(1,2)),
        'e_L':-F(1,2)+s[l].subs(h,F(1,2)),
        'up_R':s[u].subs(h,F(1,2)),
        'down_R':s[d].subs(h,F(1,2)),
        'e_R':s[e].subs(h,F(1,2)),
    }
    expected_q={'up_L':F(2,3),'down_L':-F(1,3),'nu_e_L':0,'e_L':-1,
                'up_R':F(2,3),'down_R':-F(1,3),'e_R':-1}
    for name,value in expected_q.items():
        check('electric charge emerged '+name,charges[name]==value)
    check('vectorlike equal charges left and right up',charges['up_L']==charges['up_R'])
    check('vectorlike equal charges left and right down',charges['down_L']==charges['down_R'])
    check('vectorlike equal charges left and right electron',charges['e_L']==charges['e_R'])
    check('proton uud charge +1',2*charges['up_L']+charges['down_L']==1)
    check('neutron udd charge 0',charges['up_L']+2*charges['down_L']==0)
    check('pion u anti-d charge +1',charges['up_L']-charges['down_L']==1)
    check('beta neutron->proton + electron + antineutrino conserved',0==1+charges['e_L']+0)
    print('MINIMAL SM: hypercharges in units h=(Higgs hypercharge): q=h/3, l=-h, u=4h/3, d=-2h/3, e=-2h')
    print('NORMALIZATION h=1/2: Q(u)=+2/3, Q(d)=-1/3, Q(e)=-1, Q(nu)=0; proton=1, neutron=0, pion+=1')


def dirac_neutrino_counterexample():
    # Include right-handed neutrino with Yukawa nu=l+h.
    relation={
        q:h/3+delta,
        l:-h-3*delta,
        u:4*h/3+delta,
        d:-2*h/3+delta,
        e:-2*h-3*delta,
        nu:-3*delta
    }
    for label,eq in [('u yukawa',u-q-h),('d yukawa',d-q+h),
                     ('electron yukawa',e-l+h),('nu yukawa',nu-l-h)]:
        check('dirac extension '+label,simplify(eq.subs(relation))==0)
    for label,eq in [('color',mixed_color(q,l,u,d,e,nu)),
                     ('weak',mixed_weak(q,l,u,d,e,nu)),
                     ('gravitational',mixed_gravity(q,l,u,d,e,nu)),
                     ('cubic',cubic(q,l,u,d,e,nu))]:
        check('dirac extension exact anomaly cancellation '+label,simplify(eq.subs(relation))==0)
    for value in (F(-1,3),F(-1,10),F(0),F(1,12),F(2,3)):
        s={h:F(1,2),delta:value}
        check('entire continuous B-L-family still anomaly free delta '+str(value),
              simplify(cubic(q,l,u,d,e,nu).subs(relation).subs(s))==0)
    check('nonzero Dirac family shift changes neutrino electric charge',
          simplify((nu.subs(relation)).subs({h:F(1,2),delta:F(1,12)}))==-F(1,4))
    # A renormalizable Majorana mass term nu_R nu_R is gauge invariant only if
    # 2*nu=0; this is a *conditional* extra operator/assumption.
    check('gauge invariant RH Majorana mass imposes delta=0',solve(2*relation[nu],delta)==[0])
    # Requiring exact neutrino electric neutrality also imposes delta=0.
    check('exact neutrino charge zero imposes delta=0',solve(relation[nu],delta)==[0])
    print('DIRAC NU_R COUNTEREXAMPLE: arbitrary B-L hypercharge shift delta remains even after all listed perturbative anomaly and Yukawa checks')
    print('Adding a gauge-invariant RH Majorana mass or exact neutrino neutrality fixes delta=0, but this is a separate physical input')

if __name__=='__main__':
    minimal_generation()
    dirac_neutrino_counterexample()
    print('RISS R12 PASS',len(CHECKS),'symbolic exact assertions')
    print('PHYSICS: quantum gauge consistency + selected Standard Model field content/Yukawa structure constrain observed fractional quark/electron charges')
    print('OPEN: why this gauge group/field content/Higgs exists and actual gravitation, particle masses, couplings, quantum JA law are realized')
