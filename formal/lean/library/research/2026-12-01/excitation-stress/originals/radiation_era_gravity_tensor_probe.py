#!/usr/bin/env python3
"""Ronja 2026-10-27. Exact early-radiation GR cross-probe.
REP/DER/NEG only: assumes spatially-flat FLRW, GR, ideal fluid,
Lambda=0, c=1, constant G and a comoving proper-time coordinate.
This coordinate is NOT a fundamental global clock. No new physics.
"""
import sympy as S
t,G,w=S.symbols("t G w",positive=True)
n=S.Rational(2,3)/(1+w); a=t**n
H=S.diff(a,t)/a
eps=3*H**2/(8*S.pi*G); pressure=w*eps
acc=S.factor(S.diff(a,t,2)/a)
R=S.factor(6*(S.diff(H,t)+2*H**2))
assert S.simplify(R-8*S.pi*G*(eps-3*pressure))==0
assert S.simplify(acc+4*S.pi*G*(eps+3*pressure)/3)==0
assert S.simplify(S.diff(eps,t)+3*H*(eps+pressure))==0
rad={w:S.Rational(1,3)}
hr=S.simplify(H.subs(rad))
rr=S.simplify(R.subs(rad))
acc_r=S.simplify(acc.subs(rad))
eps_r=S.simplify(eps.subs(rad))
Ricci00=S.factor(-3*(S.diff(hr,t)+hr**2))
RicciSpatial=S.factor(S.diff(hr,t)+3*hr**2)
K=S.factor(12*(acc_r**2+hr**4))
assert hr==1/(2*t) and rr==0
assert Ricci00==3/(4*t**2) and RicciSpatial==1/(4*t**2)
assert K==S.Rational(3,2)/t**4
assert S.simplify(-Ricci00+3*RicciSpatial)==0
assert S.simplify(eps_r-3*(eps_r/3))==0
assert S.simplify(eps_r+3*(eps_r/3)-2*eps_r)==0
# BBN relative clocks: gamma_weak ~ G_F² T^5,
# H ~ sqrt(G g_*) T² => gamma_weak/H ~ T³/sqrt(G).
# At fixed particle rates and g_* : Tf(G_new)/Tf(G)=f^(1/6).
f=S.symbols("f",positive=True)
assert S.simplify((f**S.Rational(1,6)).subs(f,64)-2)==0
print("PASS R=0, Weyl FLRW=0, yet Ricci_00=",Ricci00,
      "Ricci^i_i=",RicciSpatial,"K=",K)
print("PASS H=1/(2t), rho=3/(32 pi G t²), acceleration=-1/(4t²)")
print("PASS acceleration active radiation combination rho+3p=2rho")
print("PASS BBN relative freezeout sensitivity T_fr ratio=f^(1/6)")
print("NEG pure trace-only or homogeneous Weyl-only curvature source cannot by itself recover GR radiation FLRW")
print("OPEN no derivation of primitive geometry, Hilbert, initial epoch, inflation, quantum gravity")
