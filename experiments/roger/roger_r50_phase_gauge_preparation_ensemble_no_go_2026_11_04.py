#!/usr/bin/env python3
"""Roger R50 — phase gauge symmetry and norm preservation do NOT imply QM linearity.

Cross-source: Eik R85 (TJ=JT, provided T is real-linear), Andreas G30
(prepared intervention plus physical baseline), Elisabeth's causal-contact
challenge / GTRCM P1a.

On a chosen complex two-level *pure-state* space, define the nonlinear
phase-equivariant, invertible, norm-preserving map

    F(z1,z2) = (p(|z1|²) z1, p(|z2|²) z2),
    p(t) = (1 + i t)/(1 - i t).

It commutes with every global U(1) phase and preserves populations,
but not all inner products or equivalence of different preparation
ensembles of one density matrix.

Two physically possible preparations of the SAME input qubit I/2,
using Z basis and the tilted basis (sqrt3/2, 1/2),
(-1/2, sqrt3/2), result in DIFFERENT output density matrices if
the F rule is applied to each pure member. A device whose access is
only the original density operator cannot implement such a rule
consistently with convex mixture equivalence.

This is a chosen quantum representation and a classical mathematical
counterexample, NOT an actual GTRCM-derived physical law or experimental
superluminal signal. It isolates the *operational premise* that must be
explained: why physical dynamics acts affinely on equivalence classes
of preparations, not only phase-equivariantly on pure state vectors.
"""
import json
import sympy as sp

I=sp.I
sqrt=sp.sqrt
M=sp.Matrix
ZERO=sp.zeros(2)
RHO_HALF=sp.eye(2)/2

def phase(t):
    t=sp.simplify(t)
    out=(1+I*t)/(1-I*t)
    assert sp.simplify(out*sp.conjugate(out))==1
    return sp.simplify(out)

def F(z):
    z=M(z)
    return M([sp.simplify(z[j]*phase(sp.simplify(sp.conjugate(z[j])*z[j])))
              for j in range(len(z))])

def projector(z):
    z=M(z)
    return sp.simplify(z*z.conjugate().T)

def simplify_matrix(x):
    return x.applyfunc(sp.simplify)

def equal(x,y):
    return simplify_matrix(x-y)==sp.zeros(*x.shape)

def direct():
    e0=M([1,0]);e1=M([0,1])
    plus=M([sqrt(3)/2,sp.Rational(1,2)])
    minus=M([-sp.Rational(1,2),sqrt(3)/2])
    pairs=((e0,e1),(plus,minus))
    for a,b in pairs:
        assert sp.simplify((a.conjugate().T*b)[0])==0
        assert equal((projector(a)+projector(b))/2,RHO_HALF)
        assert sp.simplify((F(a).conjugate().T*F(a))[0])==1
        assert sp.simplify((F(b).conjugate().T*F(b))[0])==1

    A=phase(sp.Rational(3,4))
    B=phase(sp.Rational(1,4))
    assert sp.simplify(A-(sp.Rational(7,25)+I*sp.Rational(24,25)))==0
    assert sp.simplify(B-(sp.Rational(15,17)+I*sp.Rational(8,17)))==0

    mix_z=simplify_matrix((projector(F(e0))+projector(F(e1)))/2)
    mix_tilt=simplify_matrix((projector(F(plus))+projector(F(minus)))/2)
    assert equal(mix_z,RHO_HALF)
    delta=simplify_matrix(mix_tilt-mix_z)
    expected=sp.Rational(76,425)*sqrt(3)*I
    assert delta[0,1]==expected and delta[1,0]==-expected
    assert delta[0,0]==delta[1,1]==0
    assert not equal(mix_z,mix_tilt)

    overlap=sp.simplify((F(plus).conjugate().T*F(minus))[0])
    assert overlap==2*expected
    purity_z=sp.simplify(sp.trace(mix_z*mix_z))
    purity_tilt=sp.simplify(sp.trace(mix_tilt*mix_tilt))
    assert purity_z==sp.Rational(1,2)
    assert purity_tilt>purity_z

    # Direct nonlinearity witness: scalar homogeneity already fails.
    # A physical state-amplitude transformation cannot be inferred to be
    # real-linear from norm preservation or phase symmetry.
    assert not equal(F(2*e0),2*F(e0))

    # Explicit projective phase equivariance on 2 components, for phases
    # 1,-1,i,-i; analytic p depends only on |z|² => arbitrary phase.
    samples=(e0,e1,plus,minus,M([1/sqrt(2),I/sqrt(2)]))
    for z in samples:
        for g in (sp.Integer(1),sp.Integer(-1),I,-I):
            assert equal(F(g*z),g*F(z))
        assert sp.simplify((F(z).conjugate().T*F(z))[0]
                            -(z.conjugate().T*z)[0])==0

    # Its inverse is z_j / p(|z_j|²); since |F(z_j)|²=|z_j|²,
    # inverse exists and is smooth. Verify exact sample inverses.
    def inverse(w):
        return simplify_matrix(M([w[j]/phase(sp.conjugate(w[j])*w[j])
                                  for j in range(len(w))]))
    for z in samples:assert equal(inverse(F(z)),z)

    # The output of the coarse "state I/2" now depends on which
    # physically prepared ensemble that same I/2 represented.
    # This violates ensemble-independence, not a general P1a theorem.
    result={
        "status":"PASS NEG/DER/DEM, conditional chosen two-level quantum representation",
        "hypotheses_input":[
          "complex two-level vector representation",
          "componentwise nonlinear F with unit-norm rational phase p",
          "Born density operator used only to test preparation equivalence"
        ],
        "map":"F(z_j)=z_j*(1+i*|z_j|²)/(1-i*|z_j|²)",
        "global_phase_equivariance":"F(e^{i theta} z)=e^{i theta} F(z)",
        "invertible_norm_preserving":True,
        "F_real_linear":False,
        "two_input_ensembles_same_density":"I/2",
        "output_density_from_Z_preparation":"I/2",
        "output_density_from_tilted_preparation":[
            [str(mix_tilt[r,c]) for c in range(2)] for r in range(2)],
        "delta_off_diagonal_exact":"76*sqrt(3)*I/425",
        "after_F_tilted_orthogonal_pair_overlap_exact":str(overlap),
        "purity_Z_exact":str(purity_z),
        "purity_tilted_exact":str(purity_tilt),
        "conditional_operational_conclusion":"Gauge equivariance+norm+reversibility cannot replace ensemble-affinity. Extra physical preparation-noncontextuality or a defensible alternative ontology is required.",
        "not_claimed":[
            "GTRCM has generated a nonlinear physical evolution",
            "Born's rule has been derived",
            "superluminal signaling has been observed",
            "quantum complex Hilbert space follows from P0-P11"
        ]
    }
    print(json.dumps(result,indent=2,ensure_ascii=False))
    print("R50 NONLINEAR PHASE-EQUIVARIANT PREPARATION-DEPENDENCE NEG PASS")

if __name__=="__main__":direct()
