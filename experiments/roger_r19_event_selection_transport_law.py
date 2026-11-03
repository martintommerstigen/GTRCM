#!/usr/bin/env python3
"""Roger R19 — same reversible local F, different EVENT SELECTION -> different transport.

Exact conditional continuous-time dynamics on a four-state d=1 source-mediator
cycle. A single F is bijective; a Poisson event scheduler is an EXTRA assumption.
Uses SymPy only for symbolic ODE/observable solution checks.
"""
import json
import sympy as sp
from itertools import product
from math import factorial,exp,cos,sin,pi

mu=sp.symbols("mu",real=True,nonnegative=True)
one=sp.Integer(1)
def F(s):
    a,b,m=s
    d=a^b
    v=m&d
    return (a^v,b^v,m^d)

def symbolic_audit():
    # four physical configurations, identified by their forward F orbit
    cycle=[(0,1,0)]
    for _ in range(3):cycle.append(F(cycle[-1]))
    assert len(set(cycle))==4 and F(cycle[-1])==cycle[0]
    assert cycle==[(0,1,0),(0,1,1),(1,0,0),(1,0,1)]

    # Generator Q's rows are transitions OUT of state, so the column
    # probability p obeys p'=Q^T p.
    Qf=sp.Matrix(4,4,lambda i,j: int(j==(i+1)%4)-int(i==j))
    Qb=sp.Matrix(4,4,lambda i,j:
        sp.Rational(1,2)*(int(j==(i+1)%4)+int(j==(i-1)%4))
        -int(i==j))
    ef=sp.exp(-mu)
    e2=sp.exp(-2*mu)
    c=sp.cos(mu)
    s=sp.sin(mu)
    forward=sp.Matrix([
        (1+e2+2*ef*c)/4,
        (1-e2+2*ef*s)/4,
        (1+e2-2*ef*c)/4,
        (1-e2-2*ef*s)/4
    ])
    bidir=sp.Matrix([
        (1+2*ef+e2)/4,
        (1-e2)/4,
        (1-2*ef+e2)/4,
        (1-e2)/4
    ])
    for Q,p in ((Qf,forward),(Qb,bidir)):
        assert all(sp.simplify(x)==0 for x in p.diff(mu)-Q.T*p)
        assert all(sp.simplify(x)==0 for x in p.subs(mu,0)-sp.Matrix([1,0,0,0]))
        assert sp.simplify(sum(p)-1)==0
    swapped_f=sp.simplify(forward[2]+forward[3])
    swapped_b=sp.simplify(bidir[2]+bidir[3])
    assert sp.simplify(swapped_f-(1-ef*(c+s))/2)==0
    assert sp.simplify(swapped_b-(1-ef)/2)==0

    # Physical positive-time observations reveal different laws.
    assert swapped_f.subs(mu,0)==swapped_b.subs(mu,0)==0
    assert sp.diff(swapped_f,mu).subs(mu,0)==0
    assert sp.diff(swapped_b,mu).subs(mu,0)==sp.Rational(1,2)
    assert swapped_f.subs(mu,sp.pi)>sp.Rational(1,2)
    assert swapped_f.subs(mu,2*sp.pi)<sp.Rational(1,2)
    assert sp.simplify(sp.diff(swapped_b,mu)-ef/2)==0

    # Independent Poisson-sum numerical validation, not used to derive result.
    for x in (0,0.1,0.5,1,2,3.141592653589793,6.283185307179586,10):
        pf=sum(exp(-x)*x**n/factorial(n)
               for n in range(100) if n%4 in (2,3))
        assert abs(pf-float(swapped_f.subs(mu,x)))<1e-11
    # Both generators preserve uniform steady-state, but only Qb obeys
    # detailed balance: Qf contains forward-only zero reverse entries.
    pi=sp.Matrix([[sp.Rational(1,4)]*4])
    assert pi*Qf==sp.zeros(1,4)
    assert pi*Qb==sp.zeros(1,4)
    assert Qb==Qb.T and Qf!=Qf.T

    # This model's hidden physical mediator prevents a universal Markov
    # dynamics on node occupancy alone. Initial 01,m=0 has zero instant
    # swap rate under forward-only F, whereas initial 01,m=1 has rate one.
    assert F((0,1,0))[:2] == (0,1)
    assert F((0,1,1))[:2] == (1,0)

    return {
      "status":"REP/DER/DEM/NEG; Poisson scheduling and unit rate are extra assumptions",
      "F_four_cycle":cycle,
      "forward_only_P_swap":"(1 - exp(-mu)*(cos(mu)+sin(mu)))/2",
      "symmetric_forward_reverse_P_swap":"(1 - exp(-mu))/2",
      "forward_only_initial_swap_derivative":0,
      "bidirectional_initial_swap_derivative":"1/2",
      "forward_only_probability_overshoots_equilibrium":True,
      "bidirectional_probability_monotone":True,
      "both_global_stationary_uniform":True,
      "forward_only_time_reversal_symmetry":False,
      "bidirectional_detailed_balance":True,
      "same_node_marginal_different_hidden_mediator_future":True,
      "missing":"Actual forward/reverse event rates and the reason they occur cannot be deduced from F's invertibility."
    }

def main():
    output=symbolic_audit()
    print(json.dumps(output,indent=2,ensure_ascii=False))
    print("R19 SYMBOLIC ODE AND POISSON CHECKS PASS")
if __name__=="__main__":main()
