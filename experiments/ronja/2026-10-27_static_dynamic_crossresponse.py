#!/usr/bin/env python3
"""Ronja 2026-10-27: an independently testable static/dynamic bridge.

Chosen model: positive M,T diagonal, connected weighted sector-Laplacian C.
Define u=ones, a=u.T T u/(u.T M u), f=(T-aM)u (so u.T f=0).
Acoustic w²(ell)=a ell - beta ell² + O(ell³), with
beta=f.T C^+ f/(u.T M u).
Static f-source susceptibility chi(ell)=f.T (C+ell T)^(-1) f,
lim_(ell->0+) chi=(u.T M u) beta and d chi / d ell <=0.

A conditional familiar spectral identity, NOT proof of fundamental
relational dynamics, emergent metric, massless spin-2, or universal gravity.
"""
import sympy as S
import numpy as np
M=S.diag(2,1,3);T=S.diag(1,4,9)
C=S.Matrix([[2,-2,0],[-2,5,-3],[0,-3,3]])
u=S.ones(3,1);a=S.cancel((u.T*T*u)[0]/(u.T*M*u)[0])
f=(T-a*M)*u;assert (u.T*f)[0]==0
Cp=(C+u*u.T/3).inv()-u*u.T/3
beta=S.factor((f.T*Cp*f)[0]/(u.T*M*u)[0])
assert a==S.Rational(7,3) and beta==S.Rational(145,108)
h=S.symbols('h',positive=True)
chi=S.factor((f.T*(C+h*T).inv()*f)[0])
assert S.simplify(chi-S.Rational(35,9)*(45*h+58)/(12*h*h+43*h+28))==0
assert S.limit(chi,h,0)==S.Rational(145,18)
assert S.simplify(S.diff(chi,h)+70*(270*h*h+696*h+617)/(9*(12*h*h+43*h+28)**2))==0
mm=np.array(M,float);tt=np.array(T,float);cc=np.array(C,float)
mi=np.diag(1/np.sqrt(np.diag(mm)))
for ell in (.08,.04,.02,.01,.005,.002):
    actual=np.linalg.eigvalsh(mi@(cc+ell*tt)@mi)[0]
    first=float(a)*ell;second=first-float(beta)*ell**2
    assert actual>0 and abs(actual-second)<abs(actual-first)
    print('ell',ell,'actual',round(actual,12),
          'first',round(first,12),'second',round(second,12))
print('PASS exact beta=145/108, static susceptibility limit=145/18.')
print('NEG: this assumes a physically accessible signed contrast probe.')
