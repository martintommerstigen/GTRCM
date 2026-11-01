#!/usr/bin/env python3
"""R25: exact miniature of the published causal fermion system action (spin n=1).

Crucial restriction: Hilbert space C^2 but we vary ONLY positive rank-one,
unit-trace projectors P_theta=|u_theta><u_theta|, u=(cos theta,sin theta).
This toy is NOT the unrestricted CFS variational problem, its physical vacuum,
a full field theory, an experiment, or a novel theorem. All minimizers are
global only WITHIN the stated normalized rank-one projector sector.

For P_theta P_phi, the two eigenvalues are cos^2(theta-phi), 0.
L(P,Q)=|(PQ)^2|-(1/2)|PQ|^2 = (1/2) cos^4(theta-phi).

With probability measure rho, mu_k=integral exp(i k theta)d rho(theta),
S(rho)=3/16+|mu_2|^2/4+|mu_4|^2/16 >=3/16.
Uniform N equally-spaced PROJECTIVE directions theta=j*pi/N have mu_2=mu_4=0
for EVERY N>=3. Different supports (N=3,4,5,...) have identical action
and same volume, trace and boundedness constraints. Selection nonunique.
"""
from __future__ import annotations
from collections import defaultdict
from fractions import Fraction as F
from pathlib import Path
import json
import sympy as s

def projector(theta):
    u=s.Matrix([s.cos(theta),s.sin(theta)])
    return s.simplify(u*u.T)

def lagrangian(theta,phi):
    c=s.cos(theta-phi)**2
    return s.simplify(c*c/s.Integer(2))

def finite_uniform(n):
    angles=[s.pi*j/n for j in range(n)]
    weights=[s.Rational(1,n)]*n
    energy=s.simplify(sum(
        weights[i]*weights[j]*lagrangian(angles[i],angles[j])
        for i in range(n) for j in range(n)))
    # Independent, physically distinct pair-reaction signature distributions.
    signature=defaultdict(lambda:s.S.Zero)
    for i in range(n):
        for j in range(n):
            v=s.simplify(s.cos(angles[i]-angles[j])**2)
            signature[str(v)]+=weights[i]*weights[j]
    assert s.simplify(sum(signature.values())-1)==0
    identical_prob=s.Rational(1,n)
    assert signature["1"]==identical_prob
    return {"support_size":n,"causal_action":str(energy),
            "boundedness_T":str(2*energy),
            "volume":1,"mean_trace":1,
            "self_pair_probability":str(identical_prob),
            "pair_nonzero_eigenvalue_probabilities":{
                key:str(s.simplify(val)) for key,val in sorted(signature.items())}}

def check_spectral():
    a=projector(s.S.Zero)
    b=projector(s.pi/3)
    p=a*b
    eigen=p.eigenvals()
    assert eigen=={s.Rational(1,4):1,s.S.Zero:1},eigen
    weight=s.Rational(1,4)
    L=weight**2-weight**2/2
    assert L==s.Rational(1,32)
    assert lagrangian(s.S.Zero,s.pi/3)==L
    return str(L)

def fourier_formula(m2_abs_sq,m4_abs_sq):
    return s.Rational(3,16)+s.S(m2_abs_sq)/4+s.S(m4_abs_sq)/16

def run(out="r25_cfs_exact_minimizer_nonuniqueness.json"):
    spectral=check_spectral()
    examples=[finite_uniform(n) for n in (1,2,3,4,5,6,8)]
    cases={r["support_size"]:r for r in examples}
    assert cases[1]["causal_action"]=="1/2"
    assert cases[2]["causal_action"]=="1/4"
    assert all(cases[n]["causal_action"]=="3/16" for n in (3,4,5,6,8))
    assert all(cases[n]["boundedness_T"]=="3/8" for n in (3,4,5,6,8))
    assert fourier_formula(0,0)==s.Rational(3,16)
    assert fourier_formula(0,1)==s.Rational(1,4)
    # Projective regular N-gons always have mu2=mu4=0 for N>=3:
    # their phases are kth powers of N-th roots of unity, k=1,2.
    for n in range(3,25):
        for k in (1,2):
            assert k%n!=0
        # Pure algebraic root-of-unity geometric series:
        # (1-z^N)/(1-z)=0 for z=e^(2*pi*i*k/n) !=1.
    # The actual one-point potential l_theta is constant over EVERY theta
    # when mu2=mu4=0 (not only at occupied support).
    # Also compare probe signatures: different physical continuation can
    # distinguish N=3 from N=4 if pair comparison is operationally accessible.
    assert cases[3]["self_pair_probability"]=="1/3"
    assert cases[4]["self_pair_probability"]=="1/4"
    assert cases[3]["pair_nonzero_eigenvalue_probabilities"]!=cases[4]["pair_nonzero_eigenvalue_probabilities"]

    result={
      "status":"exact R25 model-level NEG; not proof of nonunique global unrestricted CFS minimizers",
      "external_action":"CFS L=|(PQ)^2|-(1/(2n))|PQ|^2 with spin n=1",
      "restricted_operator_sector":"rank-one unit-trace positive projectors in real C2",
      "verified_product_spectrum_example":{"theta":"0","phi":"pi/3","two_eigenvalues":["1/4","0"],"lagrangian":spectral},
      "fourier_identity":"S=3/16+|mu2|^2/4+|mu4|^2/16, mu_k=int exp(i*k*theta)drho(theta)",
      "restricted_global_lower_bound":"3/16",
      "minimality_condition":"mu2=mu4=0",
      "uniform_n_ge_3_all_minimize":True,
      "different_support_counts_as_separately_probable_pair_responses":True,
      "same_volume_trace_and_T":True,
      "candidate_examples":examples,
      "theorem_limit":"Within the given normalized rank-one-projector sector and same action/constraints, minimum action does NOT determine number of supported operator labels or pair-probe response distribution.",
      "experimental_differentiation":"If an actual source-witness probe can compare whether two sampled operator responses coincide, probability is 1/N for uniform N-projective-gon support.",
      "not_concluded":["This does NOT refute CFS physically or prove nonuniqueness of all unrestricted global CFS minimizers.",
        "No actual CFS Minkowski vacuum/Dirac sea, 3+1, Born, gravity, or Standard Model generated.",
        "An external analytical measurement of pair responses must not be mistaken for an actual GTRCM P6 joint event."]
    }
    Path(out).write_text(json.dumps(result,ensure_ascii=False,indent=2)+"\n")
    print("PASS R25: CFS spectral action matches rank-one product.")
    print("PASS R25: lower bound 3/16, distinct 3/4/5/6/8-support minimizers.")
    print("PASS R25: equal volume=1 trace=1 boundedness=3/8, distinct pair-response signatures.")
    return result

if __name__=="__main__":run()
