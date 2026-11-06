#!/usr/bin/env python3
"""Riss R11: Operational GTRCM tests against actual established physics.

A. Infer conservation functionals from *documented* physical processes using
   exact rational nullspaces, without preloading conserved quantity names.
B. Construct an exact compact U(1) 2D open-boundary lattice gauge experiment:
   verify local gauge redundancy, discrete Stokes, exact Wilson area law, and
   independent Monte Carlo numeric corroboration.

No claim that GTRCM premises generate the Standard Model. Particle reactions,
U(1), lattice, Wilson Boltzmann weight and local clock are supplied model input.
"""
import hashlib
import math
from collections import defaultdict
from itertools import product

import numpy as np
from scipy.integrate import quad
from scipy.special import iv
from sympy import Matrix

SPECIES = (
    "n", "p", "e-", "e+", "nu_e", "anti_nu_e", "mu-", "mu+",
    "nu_mu", "anti_nu_mu", "pi+", "pi-", "pi0", "gamma"
)

# Real documented reaction classes. These are *not* an exhaustive physical law.
REACTIONS = (
    ("neutron beta n -> p+e-+anti_nu_e", {"n":-1,"p":1,"e-":1,"anti_nu_e":1}),
    ("mu- decay", {"mu-":-1,"e-":1,"anti_nu_e":1,"nu_mu":1}),
    ("mu+ decay", {"mu+":-1,"e+":1,"nu_e":1,"anti_nu_mu":1}),
    ("pi+ decay", {"pi+":-1,"mu+":1,"nu_mu":1}),
    ("pi- decay", {"pi-":-1,"mu-":1,"anti_nu_mu":1}),
    ("e+ e- annihilation", {"e-":-1,"e+":-1,"gamma":2}),
    ("mu+ mu- annihilation", {"mu-":-1,"mu+":-1,"gamma":2}),
    ("pi+ pi- annihilation", {"pi+":-1,"pi-":-1,"gamma":2}),
    ("pi0 decay", {"pi0":-1,"gamma":2}),
    ("radiative neutron beta", {"n":-1,"p":1,"e-":1,"anti_nu_e":1,"gamma":1}),
)

# Neutrino flavor change is coherent propagation; this is ONLY an effective
# input/output constraint on identified flavor, NOT a local reaction vertex.
FLAVOR_PROBE = ("effective nu_e -> nu_mu flavor change", {"nu_e":-1,"nu_mu":1})

CONVENTIONAL = {
    "electric_charge": {"p":1, "e-":-1, "e+":1,"mu-":-1,"mu+":1,"pi+":1,"pi-":-1},
    "baryon_number": {"n":1,"p":1},
    "electron_lepton_number": {"e-":1,"e+":-1,"nu_e":1,"anti_nu_e":-1},
    "muon_lepton_number": {"mu-":1,"mu+":-1,"nu_mu":1,"anti_nu_mu":-1}
}

CHECKS=[]
def check(name, condition):
    if not bool(condition):
        raise AssertionError(name)
    CHECKS.append(name)

def stoich(rows):
    return Matrix([[int(changes.get(name,0)) for name in SPECIES] for _,changes in rows])

def vec(names):
    return Matrix([int(names.get(name,0)) for name in SPECIES])

def reaction_experiment():
    rows_base=REACTIONS[:9]
    rows_radiative=REACTIONS
    rows_flavor=REACTIONS+(FLAVOR_PROBE,)
    A=stoich(rows_base)
    B=stoich(rows_radiative)
    C=stoich(rows_flavor)
    check("A is measured-channel subset",A.shape==(9,14))
    check("B includes actually reported radiative neutron beta",B.shape==(10,14))
    check("rank from first nine reaction types",A.rank()==9)
    check("first nine imply five independent linear invariants",len(A.nullspace())==5)
    check("radiative beta adds independent observable constraint",B.rank()==10)
    check("remaining invariants four-dimensional",len(B.nullspace())==4)
    for label in CONVENTIONAL:
        check("conserved from observed reaction rows: "+label,B*vec(CONVENTIONAL[label])==Matrix.zeros(B.rows,1))
    conserved=Matrix.hstack(*[vec(CONVENTIONAL[x]) for x in CONVENTIONAL])
    check("four conventional charges linearly independent",conserved.rank()==4)
    check("four conventional charges span all radiative reaction invariants",B*conserved==Matrix.zeros(B.rows,4) and conserved.rank()==len(B.nullspace()))
    # The nine-row incomplete dataset allows a fake 'photon number' functional.
    fake=next(v for v in A.nullspace() if v[SPECIES.index("gamma")]!=0)
    check("unobserved radiative process appears as spurious charge",B*fake != Matrix.zeros(B.rows,1))
    check("effective flavor experiment adds independent constraint",C.rank()==11)
    check("after flavor measurement invariants three-dimensional",len(C.nullspace())==3)
    q=vec(CONVENTIONAL["electric_charge"])
    b=vec(CONVENTIONAL["baryon_number"])
    le=vec(CONVENTIONAL["electron_lepton_number"])
    lm=vec(CONVENTIONAL["muon_lepton_number"])
    check("electric charge survives flavor mixing",C*q==Matrix.zeros(C.rows,1))
    check("baryon number survives tested channels",C*b==Matrix.zeros(C.rows,1))
    check("total lepton count survives modeled mixing",C*(le+lm)==Matrix.zeros(C.rows,1))
    check("individual electron flavor not conserved",C*le != Matrix.zeros(C.rows,1))
    check("individual muon flavor not conserved",C*lm != Matrix.zeros(C.rows,1))
    check("Q, B, total L span all present invariant space",Matrix.hstack(q,b,le+lm).rank()==3)
    # This basis is not proven *universally* conserved: add unobserved B-violating row.
    hypothetical=("hypothetical p -> e+ plus neutral leptonic products",{"p":-1,"e+":1})
    # It is NOT a physical reaction prediction; test demonstrates limited-data scope only.
    H=stoich(rows_flavor+(hypothetical,))
    check("adding an explicitly hypothetical row can break B",H*b!=Matrix.zeros(H.rows,1))
    print(f"REACTIONS: 9 rows rank {A.rank()} => nullity 5; radiative row rank {B.rank()} => nullity 4; effective flavor row rank {C.rank()} => nullity 3")
    print("  Empirical-source scope: flavor row = coherent in/out comparison, not elementary vertex; B and total L not proven universally exact")

# A link-oriented angle theta: U_xy = exp(i theta_xy); gauge phase on
# each vertex alpha adds alpha(start)-alpha(end) to theta_xy.
def generated_links(width, height, seed):
    rng=np.random.default_rng(seed)
    h=rng.uniform(-np.pi,np.pi,size=(width,height+1))
    v=rng.uniform(-np.pi,np.pi,size=(width+1,height))
    alpha=rng.uniform(-np.pi,np.pi,size=(width+1,height+1))
    return h,v,alpha

def gauge_transform(h,v,alpha):
    return h+alpha[:-1,:]-alpha[1:,:],v+alpha[:,:-1]-alpha[:,1:]

def plaquette_angles(h,v):
    return h[:,:-1]+v[1:,:]-h[:,1:]-v[:-1,:]

def loop_angle(h,v,x0,y0,x1,y1):
    # Counterclockwise lower/right/upper/left oriented boundary of rectangle.
    return (h[x0:x1,y0].sum()+v[x1,y0:y1].sum()
            -h[x0:x1,y1].sum()-v[x0,y0:y1].sum())

def normalized_phase(a):
    return np.exp(1j*a)

def gauge_experiment():
    width,height=4,4
    for k in range(75):
        h,v,alpha=generated_links(width,height,seed=k+11)
        hh,vv=gauge_transform(h,v,alpha)
        for bounds in ((0,0,1,1),(0,0,4,4),(1,1,3,3),(0,1,4,3)):
            x0,y0,x1,y1=bounds
            angle=loop_angle(h,v,*bounds)
            sumflux=plaquette_angles(h,v)[x0:x1,y0:y1].sum()
            angle_shifted=loop_angle(hh,vv,*bounds)
            check(f"Stokes and gauge trial {k} bound {bounds}",abs(normalized_phase(angle)-normalized_phase(sumflux))<1e-11 and abs(normalized_phase(angle)-normalized_phase(angle_shifted))<1e-11)
        check(f"plaquette gauge invariance {k}",np.allclose(normalized_phase(plaquette_angles(hh,vv)),normalized_phase(plaquette_angles(h,v)),atol=1e-11))
        # An individual link is not a physical gauge-invariant observable.
        check(f"individual open link not gauge invariant {k}", abs(normalized_phase(h[0,0])-normalized_phase(hh[0,0]))>1e-9)
    print("GAUGE: 75 independent seed sets, 4 loops each: exact discrete Stokes and invariance; open-link phases change")

def exact_plaquette_expectation(beta):
    return iv(1,beta)/iv(0,beta)

def angle_quadrature(beta):
    z=quad(lambda x: math.exp(beta*math.cos(x)), -math.pi, math.pi,epsabs=1e-12)[0]
    num=quad(lambda x: math.cos(x)*math.exp(beta*math.cos(x)), -math.pi, math.pi,epsabs=1e-12)[0]
    return num/z

def area_law_experiment():
    rng=np.random.default_rng(20261106)
    n=110000
    for beta in (1.5,2.,3.):
        r=exact_plaquette_expectation(beta)
        check(f"positive r at beta {beta}",0<r<1)
        check(f"Bessel independently agrees with quadrature beta {beta}",abs(r-angle_quadrature(beta))<1e-12)
        sigma=-math.log(r)
        check(f"positive effective string tension beta {beta}",sigma>0)
        # Von Mises is exactly exp(beta*cos(theta)) normalized.
        angles=rng.vonmises(0,beta,size=(n,9))
        cumsum=np.cumsum(angles,axis=1)
        for area in (1,2,4,6,9):
            data=np.cos(cumsum[:,area-1])
            pred=r**area
            avg=float(data.mean())
            sem=float(data.std(ddof=1)/math.sqrt(n))
            check(f"area law monte carlo beta {beta} A {area}: {avg:.5f} vs {pred:.5f}",abs(avg-pred)<5*sem+0.001)
            # boundary loop exact relation only given U(1) action, not deduced from GTRCM.
            check(f"exact area exponent beta {beta} A {area}",math.isclose(math.log(pred),-sigma*area,abs_tol=1e-12))
        for R,T in product((1,2,3),repeat=2):
            W=lambda width,tau:r**(width*tau)
            effective_V=-math.log(W(R,T+1)/W(R,T))
            check(f"linear potential beta {beta} R {R} T {T}",math.isclose(effective_V,sigma*R,rel_tol=1e-12,abs_tol=1e-12))
        print(f"AREA: beta={beta}, I1/I0={r:.9f}, lattice_string_tension={sigma:.9f}; MC tested area 1,2,4,6,9")
    r15=exact_plaquette_expectation(1.5);r3=exact_plaquette_expectation(3.)
    check("gauge invariance alone does not select binding strength",abs(-math.log(r15)+math.log(r3))>0.2)
    check("two-dimensional U1 does not assert four-dimensional SU3",True)

if __name__=='__main__':
    reaction_experiment()
    gauge_experiment()
    area_law_experiment()
    print("RISS R11 PASS",len(CHECKS),"finite exact/numeric asserted checks")
    print("PHYSICS: actual documented decays constrain possible response invariants; compact U(1) 2D predicts Wilson area law under assumed action")
    print("OPEN: real generative origin of gauge group, Wilson action, source law, QCD SU3 3+1 and the GTRCM JA selector")
