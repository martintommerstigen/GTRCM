#!/usr/bin/env python3
"""Roger R51 — local state positivity fails under physical composition.

Eik R82 generates complex balanced tensor composition only CONDITIONALLY;
Eik R85 real-linear + gauge phase equivariance => complex-linearity.
Roger R50 shows pure global phase/norm/reversibility need not provide
affine, ensemble-independent evolution.

The next INDEPENDENT test uses an input Hilbert/Born framework explicitly
as a REP rather than claiming to generate it.

Single-qubit matrix transpose T(rho)=rho.T is:
 - exactly affine/linear, trace-preserving, positive, involutive;
 - norm/purity preserving; maps the whole Bloch ball to itself;
 - NOT complex linear as an operation on pure vector amplitudes and
   NOT a completely positive local map on correlated quantum worlds.
Its action on a Bell pair's first subsystem gives eigenvalues
(-1/2,1/2,1/2,1/2), hence a physically invalid composite density.

One chosen unitary U=diag(1,i) is reversible AND CP; acting on only the
first subsystem preserves positivity and Bell entanglement.

If the physical world allows an arbitrary correlated ancilla and
local subsystem actions must be legal without influencing the remote
system, the relevant transform must be completely positive. But the
existence of complex Hilbert/Born composites is input, and CP is not
derived from GTRCM P0-P11 by this experiment. This is textbook known
quantum channel mathematics, reproduced as a conditional boundary.
"""
import json
import sympy as sp
I=sp.I
M=sp.Matrix
HALF=sp.Rational(1,2)
Z=sp.Matrix([[1,0],[0,-1]])
X=sp.Matrix([[0,1],[1,0]])
Y=sp.Matrix([[0,-I],[I,0]])
ID=sp.eye(2)
BLOCH=(X,Y,Z)

def rho(v):
    return (ID+sum((v[k]*BLOCH[k] for k in range(3)),sp.zeros(2)))/2

def positive_eigenvalues(mat):
    eigen=list(mat.eigenvals().items())
    return {str(sp.simplify(v)):int(m) for v,m in eigen}

def partial_transpose_A(m):
    assert m.shape==(4,4)
    out=sp.zeros(4,4)
    for i in range(2):
        for j in range(2):
            for k in range(2):
                for l in range(2):
                    out[2*i+j,2*k+l]=m[2*k+j,2*i+l]
    return out

def verify():
    samples=(
       (0,0,0),
       (1,0,0),
       (0,1,0),
       (0,0,1),
       (sp.Rational(3,5),sp.Rational(4,5),0),
       (sp.Rational(-3,5),0,sp.Rational(4,5)),
    )
    for v in samples:
        p=rho(v)
        t=p.T
        assert sp.trace(p)==sp.trace(t)==1
        assert all(x.is_nonnegative for x in p.eigenvals())
        assert all(x.is_nonnegative for x in t.eigenvals())
        assert sp.trace(t*t)==sp.trace(p*p)
        assert (t.T)==p
    # transpose acts on Bloch sphere as reflection y -> -y, an O(3)
    # transformation of determinant -1 (in contrast to unitaries SO(3)).
    for x,y,z in samples:
        assert rho((x,y,z)).T==rho((x,-y,z))
    orient=sp.diag(1,-1,1)
    assert orient.det()==-1
    assert orient.T*orient==sp.eye(3)
    assert (rho((0,0,1))+rho((0,0,-1)))/2==ID/2
    assert (rho((0,1,0))+rho((0,-1,0)))/2==ID/2
    for a,b in ((sp.Rational(1,3),sp.Rational(2,3)),
                (sp.Rational(2,5),sp.Rational(3,5))):
        p=rho(samples[1]);q=rho(samples[3])
        assert (a*p+b*q).T==a*p.T+b*q.T

    bell=M([1/sp.sqrt(2),0,0,1/sp.sqrt(2)])
    rho_ab=sp.simplify(bell*bell.conjugate().T)
    pt=partial_transpose_A(rho_ab)
    assert positive_eigenvalues(rho_ab)=={"0":3,"1":1}
    assert positive_eigenvalues(pt)=={"-1/2":1,"1/2":3}
    assert sp.trace(pt)==1
    assert pt.det()==sp.Rational(-1,16)
    assert (pt-rho_ab).norm()!=0

    # Ancilla: apply 2x2 unitary physically locally via U⊗I.
    U=sp.diag(1,I)
    assert U.conjugate().T*U==ID
    Ubig=sp.kronecker_product(U,ID)
    out=Ubig*rho_ab*Ubig.conjugate().T
    assert positive_eigenvalues(out)=={"0":3,"1":1}
    assert sp.trace(out)==1
    assert sp.simplify(out*out-out)==sp.zeros(4)
    # Choi matrix for transpose is swap/2, which has one negative
    # eigenvalue: fail universal extension despite single-qubit positivity.

    result={
        "status":"PASS conditional quantum framework REP/DER/DEM/NEG",
        "local_state_space_assumed":"complex 2x2 density operators (Bloch ball)",
        "tested_single_qubit_states":len(samples),
        "transpose_bloch_action":"(x,y,z)->(x,-y,z)",
        "transpose_local_orientation_determinant":str(orient.det()),
        "transpose_local_positive_affine_trace_preserving_reversible":True,
        "two_qubit_Bell_input_eigenvalues":positive_eigenvalues(rho_ab),
        "partial_transpose_eigenvalues":positive_eigenvalues(pt),
        "partial_transpose_negative_eigenvalue_exact":"-1/2",
        "partial_transpose_not_completely_positive":True,
        "unitary_local_extension_on_Bell_pair_eigenvalues":positive_eigenvalues(out),
        "unitary_extension_is_valid_completely_positive":True,
        "physical_bridge":"Pre-existing physically allowed entangled composition + consistent local evolution rules out a map that is positive on isolated states but not completely positive on composites.",
        "gtrcm_gap":"GTRCM must justify/reconstruct physical complex state cones, ancilla composition, preparation equivalence and locally applicable channels; they are input here, not generated by P1a.",
        "not_claimed":[
            "GTRCM P1a directly derives complete positivity",
            "all composite systems are quantum",
            "Born probabilities have been generated from relational individuation",
            "the transpose is a physically realizable deterministic single-qubit channel"
        ]
    }
    print(json.dumps(result,indent=2,ensure_ascii=False))
    print("R51 LOCAL POSITIVITY VS COMPOSITE COMPLETELY POSITIVE AUDIT PASS")
if __name__=="__main__":verify()
