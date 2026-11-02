#!/usr/bin/env python3
"""R47: exact FULL CFS Euler–Lagrange test for R46 positive rank-one H=C3 2-design.

At trace=1, CFS spin n=1, rho0=(1/12)*sum_12 delta_{P_i} on H=C3.
Q2=Pi_sym/6 (established in R46), S0=1/12, T0=1/6.

For EVERY admissible self-adjoint X with eigenvalues (1+b,-b,0),
b>=0, including arbitrary relative subspace directions:
    L(X,P)=0.5 (Tr XP)^2; rank(XP)<=1
    ell0(X)=E_{rho0} L(X,P)
           =[ (TrX)^2+TrX^2 ]/24
           =(1+b+b^2)/12.
Hence ell0(X)-S0=(b+b^2)/12 >=0 with equality iff b=0,
i.e. X positive rank-one. This is the FULL GENERAL necessary
CFS Euler–Lagrange inequality with kappa=0 in the trace1 sector,
not just operator or weight tangents on the old support.

A NEW atom epsilon at X changes S with derivative
    2(ell0(X)-S0)=(b+b²)/6.
Replacing ONE existing atom P0 by X_b=(1+b)P0-bQ (Q⊥P0)
changes action EXACTLY by
    (2b+3b²)/144.
Both changes penalize b>0, with boundedness still <2 for
sufficiently small epsilon/b. Rank-one support changes have
zero first variation but positive second-order penalty per
one-atom perturbation (even though global 2-design-family
deformations can be action-flat).

This proves R46 is EL-stationary against all new rank-two
trace1 CFS probe operators, not a global all-signature CFS
MINIMIZER or a microscopic evolution rule. Theoretically EL
is necessary but not sufficient for nonlinear causal action.
"""
import json
from pathlib import Path
import sympy as s
from soelve_r46_H3_projective_design import bases

b,eps=s.symbols("b epsilon",real=True,nonnegative=True)
N=12; w=s.Rational(1,N)
S0=s.Rational(1,12);T0=s.Rational(1,6)
V=[v for basis in bases() for v in basis]
assert len(V)==N

def trace_norm(a,bv):
    z=(a.H*bv)[0]
    return s.simplify(s.expand_complex(z*s.conjugate(z)))

def direct_ell(B,Q):
    """Independently sum all 12 original squared spectral cross traces."""
    U=s.eye(3)[:,0]
    assert s.simplify((U.H*Q)[0])==0
    assert s.simplify((Q.H*Q)[0]-1)==0
    result=s.S.Zero
    for v in V:
        za=trace_norm(U,v)
        zq=trace_norm(Q,v)
        response=(1+B)*za-B*zq
        result+=s.Rational(1,2)*response*response/N
    return s.factor(s.simplify(s.expand_complex(result)))

def ell_formula(B):
    return (1+B+B*B)/12

def insertion_action(B,E):
    ell=ell_formula(B)
    LXX=(1+2*B)**2/2
    return s.factor((1-E)**2*S0+2*E*(1-E)*ell+E**2*LXX)

def insertion_T(B,E):
    ell=ell_formula(B)
    TXX=((1+B)**2+B**2)**2
    return s.factor((1-E)**2*T0+4*E*(1-E)*ell+E**2*TXX)

def replacement_action(B):
    """One of 12 atoms changes P0 to X_b; all 11 others unchanged."""
    return s.factor(S0+(2*B+3*B*B)/144)

def verify():
    assert s.simplify(s.diff(insertion_action(b,eps),eps).subs(eps,0)
                      -(b+b*b)/6)==0
    assert s.simplify(s.diff(replacement_action(b),b).subs(b,0)
                      -s.Rational(1,72))==0
    assert s.simplify(insertion_action(b,0)-S0)==0
    assert s.simplify(replacement_action(0)-S0)==0
    assert s.simplify(ell_formula(b)-S0-(b+b*b)/12)==0

    # Independent 12-source comparison for an arbitrary orthogonal
    # complement: this is not merely using the assumed moment identity.
    e0,e1,e2=[s.eye(3)[:,i] for i in range(3)]
    different_Q=[e1,(e1+s.I*e2)/s.sqrt(2),(e1+e2)/s.sqrt(2)]
    for Q in different_Q:
        for B in (s.S.Zero,s.Rational(1,5),s.Rational(1,2)):
            assert s.simplify(direct_ell(B,Q)-ell_formula(B))==0

    for B in (s.Rational(1,100),s.Rational(1,5),s.Rational(1,2)):
        assert insertion_action(B,s.Rational(1,100))>S0
        assert replacement_action(B)>S0
        assert insertion_T(B,s.Rational(1,100))<2
    # Explicit independent finite 12x12 action check on a rank2
    # changed existing atom, without relying on the analytic delta:
    U=e0;Q=e1
    B=s.Rational(1,5)
    # old-old pair action depends on overlaps; changed delta only
    # references one row and diagonal: exact independent computation.
    P0=s.eye(3)[:,0]
    P=s.eye(3)[:,1]
    extra=s.S.Zero
    for v in V[1:]:
        a0=trace_norm(P0,v)
        aq=trace_norm(P,v)
        new=(1+B)*a0-B*aq
        extra+=2*w*w*(new*new-a0*a0)/2
    self_change=w*w*((1+2*B)**2-1)/2
    assert s.simplify(self_change+extra-
         (replacement_action(B)-S0))==0

    return {"all_12_source_ell_checks":True,
         "all_traceone_CFS_EL_condition":"ell(X)-S0=(b+b²)/12",
         "new_atom_first_variation":"(b+b²)/6",
         "one_existing_atom_replacement_exact_excess":"(2b+3b²)/144",
         "boundedness_slack_for_small_insertion":True}

def run(out="r47_full_trace1_EL_rank2_stability.json"):
    proof=verify()
    cases=[]
    for B in (s.S.Zero,s.Rational(1,20),s.Rational(1,5),
              s.Rational(1,2),s.S.One):
        E=s.Rational(1,100)
        cases.append({"negative_eigenvalue_magnitude_b":str(B),
           "EL_support_gap":str(s.factor(ell_formula(B)-S0)),
           "new_atom_action_epsilon_1_over_100":str(insertion_action(B,E)),
           "new_atom_boundedness_T":str(insertion_T(B,E)),
           "one_atom_replacement_action":str(replacement_action(B))})
    result={
     "status":"R47 exact DER/NEG: R46 12-atom positive rank1 design satisfies complete trace1 CFS Euler-Lagrange NECESSARY condition against any indefinite rank2 insertion",
     "source_measure":"12-state complete MUB projective-2-design on H=C3, spin n=1, all atoms P rank1 trace1",
     "scope":"all traceone H=C3 admissible CFS operator candidates (one positive and at most one negative eigenvalue), kappa=0 with boundedness T0=1/6<2",
     "global_on_original_rank1_sector_S0":"1/12",
     "external_EL_potential":"ell(X)=((TrX)^2+TrX²)/24=(1+b+b²)/12 for eig(X)=(1+b,-b,0)",
     "EL_equality_iff_positive_rank1":True,
     "checked_direct_full_12_source_means_for_three_different_orthogonal_Qs":True,
     "exact_proof":proof,
     "examples":cases,
     "CRUCIAL_LIMIT":"EL equality/inequality is a necessary criticality condition, NOT a proof of unrestricted CFS global minimizer; positive rank1 support is not self-sufficient time-oriented physics.",
     "not_claimed":["No timelike chronology has been generated.","No actual stochastic/deterministic physical source update derived.","No global CFS all-measures minimization or second-variation positivity proven.","No empirical GTRCM quantum/GR/Born selection established."],
     "source":"https://causal-fermion-system.com/theory/math/el-equations/"
    }
    Path(out).write_text(json.dumps(result,ensure_ascii=False,indent=2)+"\n")
    print("PASS R47: complete trace1 CFS EL inequality from 2-design, all rank2 insertions.")
    print("PASS R47: independently verified 12-source quadratic response across 3 Q choices.")
    print("PASS R47: actual one-atom replacement strictly penalizes negative eigenvalue b>0.")
    return result
if __name__=="__main__":run()
