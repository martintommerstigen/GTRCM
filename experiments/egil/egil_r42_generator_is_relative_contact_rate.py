#!/usr/bin/env python3
"""Egil R42: the Hamiltonian is the generator of an already-accessible contact process.

Conditional theorem in a CHOSEN two-dimensional Hilbert space:
If U(a) is differentiable, reversible/unitary and a is a physical contact
comparison parameter, K_a = i (dU/da) U† is Hermitian and operationally
generates the comparisons. Under a relabelled clock b=f(a), K_b=(da/db)K_a.
A common phase shift changes K by a multiple of the identity, unobservable
without a reference that makes it *relative*. The actual K, clock and
couplings do NOT follow from these facts.

Reference: Stone's theorem for strongly continuous unitary groups
and Hamiltonian identification; this finite case needs no general theorem.
"""
import json
import sympy as s
a,w,g,lam=s.symbols('a w gamma lambda', real=True)
I=s.I

def simplify_matrix(A):
    return A.applyfunc(lambda z:s.simplify(s.trigsimp(z)))

def generator(U,z):
    return simplify_matrix(I*s.diff(U,z)*U.conjugate().T)

def run():
    U=s.diag(1,s.exp(-I*w*a))
    assert simplify_matrix(U.conjugate().T*U)==s.eye(2)
    K=generator(U,a)
    assert K==s.diag(0,w)
    assert simplify_matrix(K.conjugate().T-K)==s.zeros(2)

    # Parameter-free: each local physical clock has its own conversion
    # to a chosen mathematical auxiliary lambda, not a global master clock.
    b=a+a**3
    dbda=s.diff(b,a)
    Kb=simplify_matrix(K/dbda)
    assert Kb==s.diag(0,w/(1+3*a*a))
    assert simplify_matrix(Kb*dbda-K)==s.zeros(2)
    assert simplify_matrix(Kb.subs(a,s.Rational(1,2)) -s.diag(0,4*w/7))==s.zeros(2)

    # A common arbitrary phase changes the generator by gamma * identity.
    V=s.exp(-I*g*a)*U
    Kv=generator(V,a)
    assert simplify_matrix(Kv-K-g*s.eye(2))==s.zeros(2)
    plus=s.Matrix([1,1])/s.sqrt(2)
    probe_plus=plus
    pU=s.simplify(s.expand_complex((probe_plus.conjugate().T*U*plus)[0] *
          s.conjugate((probe_plus.conjugate().T*U*plus)[0])))
    pV=s.simplify(s.expand_complex((probe_plus.conjugate().T*V*plus)[0] *
          s.conjugate((probe_plus.conjugate().T*V*plus)[0])))
    assert s.simplify(pU-pV)==0
    assert s.simplify(pU-(1+s.cos(w*a))/2)==0

    # Time-dependent, *basis-relabel* W(a) generates an additional
    # connection term, requiring instruments to transform as well.
    W=s.diag(s.exp(-I*lam*a), s.exp(I*lam*a))
    VW=W*U
    Knew=generator(VW,a)
    conn=simplify_matrix(I*s.diff(W,a)*W.conjugate().T)
    assert simplify_matrix(Knew-(W*K*W.conjugate().T+conn))==s.zeros(2)
    assert conn==s.diag(lam,-lam)
    return {'status':'PASS','original_generator':str(K),
        'nonlinear_clock_b':'a+a^3',
        'generator_per_clock_b':str(Kb),
        'gauge_shift_generator':str(Kv),
        'arbitrary_common_phase_gamma_is_operatively_invisible':True,
        'comparison_P_Xplus':str(pU),
        'moving_contact_basis_connection':str(conn),
        'limitation':'Chosen Hilbert space, differentiable unitary contacts and clock. No physical value of w, gamma, energy or absolute rate is generated.'}

if __name__=='__main__':
    print(json.dumps(run(),indent=2))
