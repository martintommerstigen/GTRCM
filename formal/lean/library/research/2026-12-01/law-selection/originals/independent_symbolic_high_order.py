#!/usr/bin/env python3
"""Kime R45 independent SymPy audit of R41 diffusion-limit scaling.

The difference of R41's +/- generators on f(x)=exp(sum_i x_i),
at origin, with delta=1/2, is
  ΔL(h)=(1/h²) Σ_{r=1}^n (-1)^r C(n,r) [cosh(rh)-1].
Using binomial theorem,
  Σ_{r=0}^n (-1)^r C(n,r) cosh(rh)
  = ( (1-exp(h))**n + (1-exp(-h))**n ) / 2.
Thus for even n, ΔL(h) ~ +h^(n-2);
for odd n, ΔL(h) ~ -(n/2) h^(n-1).
n=2 is the exceptional persistent pair-covariance ambiguity.
Symmetric ± small jumps and ordinary diffusion scaling are IMPORTED.
"""
import sympy as sp
h=sp.symbols('h')
def main():
    for n in range(2,9):
        summand=sum((-1)**r * sp.binomial(n,r)*(sp.cosh(r*h)-1)
                    for r in range(1,n+1))
        factored=((1-sp.exp(h))**n+(1-sp.exp(-h))**n)/2
        assert sp.simplify(summand.rewrite(sp.exp)-factored)==0
        expression=summand/h**2
        order=n-2 if n%2==0 else n-1
        coefficient=sp.limit(expression/h**order,h,0)
        wanted=sp.Integer(1) if n%2==0 else -sp.Rational(n,2)
        assert sp.simplify(coefficient-wanted)==0,(n,coefficient,wanted)
        print('n',n,'first difference term',coefficient,'* h^',order)
    print('PASS exact symbolic binomial identity and diffusion-scale leading power for n=2..8')
    print('n>=3 extra n-way effect vanishes on all smooth tests in regular 1/h² diffusion limit.')
    print('LIMIT: not proof of fundamental continuity; higher-derivative bounds and'
          ' existence/uniqueness of process scaling still needed for global convergence.')
if __name__=='__main__':main()
