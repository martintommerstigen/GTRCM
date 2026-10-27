#!/usr/bin/env python3
"""Ronja 27 Oct: different stable hidden-mode spectra; same first two
collective response moments. Fully rational, standard-library only.
This is conditional Hamiltonian math, not GTRCM GEN or physical gravity.

For 1/2*M0*Xdot^2 + sum[1/2*ydot_i^2 +
  1/2*lambda_i*(y_i+c_i X/lambda_i)^2] + tau*X^2/2,
  Mapp(s)=M0+sum c_i^2/[lambda_i*(lambda_i-s)], tau=s Mapp(s).
Moments are M=M0+sum c_i²/lambda_i²,
A=sum c_i²/lambda_i³, B=sum c_i²/lambda_i⁴.
The response s=tau/M - A tau²/M³ + O(tau³).
Two different internal spectra share (M,A) but not B.
"""
from fractions import Fraction as F

M0=F(1)
ONE=((F(4),F(4)),)
TWO=((F(2),F(1,3)),(F(8),F(32,3)))

def moments(terms):
    return tuple((M0 if k==0 else F(0))+
                 sum((c2/l**(k+2) for l,c2 in terms),F(0))
                 for k in range(3))

def response(terms,s):
    return M0+sum((c2/(l*(l-s)) for l,c2 in terms),F(0))

def soft(terms,tau):
    m,_,_=moments(terms)
    lo=F(0);hi=tau/m
    assert hi<min(l for l,_ in terms)
    for _ in range(180):
        middle=(lo+hi)/2
        if middle*response(terms,middle)<tau:lo=middle
        else:hi=middle
    return (lo+hi)/2

m1,a1,b1=moments(ONE);m2,a2,b2=moments(TWO)
assert (m1,a1)==(m2,a2)==(F(5,4),F(1,16))
assert (b1,b2)==(F(1,64),F(3,128))
for tau in (F(1,10),F(1,2),F(1)):
    p,q=soft(ONE,tau),soft(TWO,tau)
    assert p!=q
    print('tau',tau,'A',float(p),'B',float(q),
          'shared second order',float(tau/m1-a1*tau*tau/m1**3))
print('PASS: identical leading and O(tau²) response,')
print('but distinct O(tau³) and larger-probe frequencies.')
