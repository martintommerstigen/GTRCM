#!/usr/bin/env python3
"""Kime R62: trace-free Einstein dynamics + stress conservation does NOT
determine the numerical cosmological constant Lambda.

External physics comparison: Finster & Fischer, Letters in Mathematical
Physics 116 article 137 (2026), published 2026-10-09,
DOI 10.1007/s11005-026-02168-3. In their causal-fermion continuum
analysis, conditional perturbative EL gives trace-free Einstein equations.
Under constant G, contracted Bianchi identity and conserved T,
Lambda=(d-2)/(2d) R + 8pi G/d * T is constant on connected spacetime.
It is nevertheless an INTEGRATION CONSTANT, not selected by local
trace-free equations.

Here check the algebra symbolically and check 3D,4D,5D sample
trace-free Ricci structures: R_{mu nu}=R/d*g in vacuum solves the same
TF equation for arbitrary constant scalar R (provided compatible
Einstein spaces actually exist; not every arbitrary g is allowed).
Assumes Lorentz spin manifold, Bianchi, conserved stress, fixed G.
"""
import sympy as s

d,R,T,G=s.symbols("d R T G",positive=True,real=True)
lam=(d-2)*R/(2*d)+8*s.pi*G*T/d

def main():
    # Tracefree EFE:
    # Rmunu = (R/d)gmunu +8pi G(Tmunu - (T/d)gmunu)
    # Insert into full Einstein expression:
    # Rmunu - 1/2 R gmunu + Lambda gmunu - 8pi G Tmunu
    residual=s.simplify(R/d-R/2-8*s.pi*G*T/d+lam)
    assert residual==0
    print("exact symbolic tracefree-to-Einstein tensor coefficient:",residual)
    for dimension in (3,4,5,8):
        q=s.factor(lam.subs(d,dimension))
        vacuum=s.simplify(q.subs(T,0))
        assert s.simplify(vacuum-(dimension-2)*R/(2*dimension))==0
        # R can take many distinct constant values; the tracefree equation
        # is insensitive to the scalar Ricci curvature in this conditional
        # algebraic step. Bianchi forces dR=0 in vacuum but not value R.
        values=[s.simplify(vacuum.subs(R,x)) for x in (-12,0,12)]
        assert len(set(values))==3
        print('dimension',dimension,'Lambda=',q,
              'vacuum Lambda at R=-12,0,12:',values)
    # The derivative of Lambda is zero using contracted Bianchi:
    # (d-2)/(2d) dR +8piG/d dT=0 from divergence of TF equation.
    dR,dT=s.symbols('dR dT')
    dLambda=(d-2)/(2*d)*dR+8*s.pi*G/d*dT
    derived_dR=-16*s.pi*G/(d-2)*dT
    assert s.simplify(dLambda.subs(dR,derived_dR))==0
    print('PASS exact Bianchi-conservation integration-constant algebra')
    print('NEG: tracefree equation + conservation fixes Lambda to be constant'
          ' but does not fix its numerical value or topology, dimension, G.')
    print('LIMIT: CFS conditional results import Lorentz spin manifold,'
          ' Dirac/Hadamard and regularization; not a GTRCM micro-law.')
if __name__=='__main__':main()
