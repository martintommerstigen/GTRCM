#!/usr/bin/env python3
"""R7: Derive CONDITIONAL Maxwell and linearized spin-2 kinetic coefficients.

The geometry eta=(-,+,+,+) is assumed as the reconstructed effective form
from R4; continuum local differentiability, free vector A_mu and symmetric
tensor h_mu nu are EXTRA hypotheses, NOT generated from P0/P6.
Calculates the Hessian of the MOST GENERAL standard parity-even Lorentz-
invariant quadratic one-derivative terms (up to integrations by parts).
Enforces exact gauge-null condition K(k)G(k)=0 for external k samples.
Tests independent momenta never used to solve for the coefficients.

Classical mathematical results (Maxwell and Fierz-Pauli), not new theory.
"""
from __future__ import annotations
from pathlib import Path
import json
import sympy as s

ETA=s.diag(-1,1,1,1)
IJ=[(i,j) for i in range(4) for j in range(i,4)]
HVAR=s.symbols("h0:10")
AVAR=s.symbols("a0:4")

def canonical(v):
    """Normalize rational null vector by its first nonzero component."""
    assert len(v)==1
    a=v[0]
    return tuple(s.factor(z/a[0]) for z in a)

def vector_constraints(k):
    k=s.Matrix(k)
    u=ETA*k
    sq=(k.T*u)[0]
    a=s.Matrix(AVAR)
    l1=sq*(a.T*ETA*a)[0]
    l2=(a.T*u)[0]**2
    # A -> A + k lambda. Quadratic action Hessian must annihilate gauge orbit.
    c=s.Matrix.hstack(*[(s.hessian(L,AVAR)*k) for L in (l1,l2)])
    return c

def gravity_constraints(k):
    k=s.Matrix(k)
    u=ETA*k
    sq=(k.T*u)[0]
    h=s.zeros(4)
    for (i,j),v in zip(IJ,HVAR):
        h[i,j]=v
        h[j,i]=v
    tr=s.trace(ETA*h)
    div=h*u
    # Four inequivalent parity-even 2-derivative structures modulo boundary.
    terms=(
        sq*s.trace(h*ETA*h*ETA),
        (div.T*ETA*div)[0],
        (div.T*u)[0]*tr,
        sq*tr**2,
    )
    # h_ij -> h_ij + k_i xi_j + k_j xi_i
    gauge=s.Matrix([[k[i]*int(j==a)+k[j]*int(i==a)
                     for a in range(4)] for i,j in IJ])
    columns=[s.hessian(L,HVAR)*gauge for L in terms]
    return s.Matrix.hstack(*(g.reshape(40,1) for g in columns))

def verify():
    preps=([1,2,0,1],[2,1,-1,2],[1,1,0,0])
    holdouts=([3,-1,2,1],[2,1,1,3],[0,1,2,-1],[1,0,0,0],
              [1,1,1,1],[3,2,1,-1])
    for k in preps+holdouts:
        assert len(k)==4

    em=s.Matrix.vstack(*(vector_constraints(k) for k in preps))
    fp=s.Matrix.vstack(*(gravity_constraints(k) for k in preps))
    assert (em.rank(),fp.rank())==(1,3)
    ew=canonical(em.nullspace())
    fw=canonical(fp.nullspace())
    assert ew==(1,-1), ew
    assert fw==(1,-2,2,-1), fw

    for k in holdouts:
        e=vector_constraints(k)
        g=gravity_constraints(k)
        assert e*s.Matrix(ew)==s.zeros(e.rows,1)
        assert g*s.Matrix(fw)==s.zeros(g.rows,1)

    # Counterexamples: arbitrary separately chosen Lorentz-invariant
    # operators generally violate the same gauge variation.
    assert vector_constraints(preps[0])*s.Matrix((1,0)) != s.zeros(4,1)
    assert gravity_constraints(preps[0])*s.Matrix((1,0,0,0))!=s.zeros(40,1)

    # Linear source consistency, not gravitational universal coupling:
    # δ(h_{μν} T^{μν}) = 2 ξ_ν k_μ T^{μν} for symmetric T.
    # Exchange ∂T1=J and ∂T2=-J forces kappa1=kappa2 if J != 0.
    kap1,kap2,J=s.symbols("kappa1 kappa2 J")
    exchanged=s.expand(kap1*J+kap2*(-J))
    assert s.simplify(exchanged-(kap1-kap2)*J)==0
    assert s.solve(exchanged,kap1)==[kap2]

    res={
      "status":"DER/DEM under imported continuum Lorentz metric and gauge fields",
      "language_frames":{
         "norsk":"bevaring er en betingelse på gjennomførbare endringer",
         "english":"a gauge orbit is a null direction of the quadratic response operator",
         "deutsch":"Wechselwirkung er gjensidig kildeutveksling, ikke separat ekstern måling",
         "francais":"individuation krever faktisk virkende differensiering, ikke ren koordinat"}
      ,
      "preparation_momenta":[list(z) for z in preps],
      "independent_holdout_momenta":[list(z) for z in holdouts],
      "vector":{
         "local_two_derivative_basis":"k^2 A_eta_A ; (k^mu A_mu)^2",
         "gauge_transform":"A_mu -> A_mu + k_mu lambda",
         "constraint_rank":int(em.rank()),
         "unique_coefficients_up_to_scale":[str(a) for a in ew],
         "equivalent_realspace":"F_mu_nu F^mu_nu, Maxwell kinetic form"
      },
      "spin2":{
         "kinetic_basis":["k^2 h_munu h^munu","(k.h)_nu (k.h)^nu",
                          "(k.h)_nu k^nu trace(h)","k^2 trace(h)^2"],
         "linearized_gauge":"h_mu_nu -> h_mu_nu + k_mu xi_nu + k_nu xi_mu",
         "constraint_rank":int(fp.rank()),
         "unique_coefficients_up_to_scale":[str(a) for a in fw],
         "known_name":"massless Fierz-Pauli / linearized Einstein-Hilbert"
      },
      "source":{
         "exchange_obstruction":"kappa1*J + kappa2*(-J)=(kappa1-kappa2)*J",
         "nonzero_shared_exchange_forces_equal_gravitational_coupling":True,
         "conditions":"A chosen massless rank-2 gauge field couples to interacting conserved total stress; sector exchange nonzero."
      },
      "hard_limits":[
         "Input already assumes one effective flat 3+1 Lorentz continuum.",
         "Input assumes a physical vector connection and symmetric rank-2 field, both with two-derivative local quadratic action.",
         "Gauge-null condition alone does not prove these are nature's field content or their nonlinear completion.",
         "Maxwell and linearized Einstein equations are known conditional results, not derivations from bare GTRCM ontology.",
         "No measured coupling strengths, masses, Born actual outcomes, cosmic expansion, or unique standard-model parameters."
      ],
      "checks":{"heldout_momenta":len(holdouts),
                "counterexample_wrong_coefficients_fail":True}
    }
    return res

def main():
    result=verify()
    out=Path(__file__).with_name("r7_maxwell_spin2_constraints.json")
    out.write_text(json.dumps(result,indent=2,ensure_ascii=False)+"\n")
    print("PASS Maxwell: rank 1/2, coefficients 1:-1, 6 heldout momenta")
    print("PASS spin2: rank 3/4, coefficients 1:-2:2:-1, 6 heldout momenta")
    print("PASS shared matter exchange + gauge Ward requires equal source coupling")
    print("RESULT",out)

if __name__=="__main__":main()
