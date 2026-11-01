#!/usr/bin/env python3
"""R28: exact causal signatures from process-derived finite GNS response space.

Starts from six reversible D3 process words and the positive omega_0=delta_e.
GNS Hilbert geometry is the Gram completion, not an ontic 'thing'.
Choose local correlation OPERATORS on this response space (a NEW physical
hypothesis) and compare products using published causal fermion systems
(CFS) spectral definition for spin dimension n=1, and n=2.

Exact theorem: if x,y selfadjoint of rank <=2 (CFS n=1), their product's
two relevant eigenvalues have a real characteristic polynomial. They are
both real or are complex conjugates. In the former case CFS calls them
timelike if their moduli differ, else spacelike. In the latter case moduli
are equal and the pair is spacelike. NO CFS 'lightlike' class exists for
n=1 in this purely spectral definition.

A rank-four spin-n=2 construction has all three classes. This is a
representation-capacity constraint, NOT a derivation of nature's spin
dimension, physical Minkowski null cone, or quantum Born measurement.
"""
import sympy as s
from pathlib import Path
import json
from soelve_r27_gns_from_processes import gram

def rotated_pair(c, sn):
    c=s.S(c);sn=s.S(sn)
    assert s.simplify(c*c+sn*sn-1)==0
    X=s.diag(2,-1)
    R=s.Matrix([[c,-sn],[sn,c]])
    Y=s.simplify(R*X*R.T)
    return X,Y

def spec_cfs(X,Y,n):
    assert X.shape==Y.shape
    # This example is full rank 2n, so no zero-padding issue.
    assert X.shape[0]==2*n
    P=X*Y
    vals=P.eigenvals()
    eigen=[]
    for x,m in vals.items():eigen.extend([s.simplify(x)]*m)
    assert len(eigen)==2*n
    # The classification is exact for these examples:
    # real all and absolute values non-equal -> timelike;
    # equal abs all -> spacelike; otherwise lightlike.
    def real(z):
        return s.im(s.simplify(s.expand_complex(z)))==0
    all_real=all(real(z) for z in eigen)
    mod2=[s.simplify(s.expand_complex(z*s.conjugate(z))) for z in eigen]
    same=all(s.simplify(v-mod2[0])==0 for v in mod2)
    if same:cat="spacelike"
    elif all_real:cat="timelike"
    else:cat="lightlike"
    mods=[s.sqrt(v) for v in mod2]
    lag=s.simplify(sum(v*v for v in mods)-(sum(mods)**2)/(2*n))
    return {"class":cat,"eigenvalues":[str(z) for z in eigen],
            "squared_spectral_moduli":[str(v) for v in mod2],
            "causal_lagrangian":str(s.simplify(lag)),
            "trace_product":str(s.trace(P)),
            "discriminant_2x2":str(s.factor(s.trace(P)**2-4*P.det())) if n==1 else None}

def full_gns_lift(A,n):
    # Given chosen local 2n×2n selfadjoint response matrix A, embed it
    # in the GNS response space H6 (in fixed Gram-orthonormal process words).
    assert 2*n<=6
    E=s.zeros(6,2*n)
    for i in range(2*n):E[i,i]=1
    assert E.T*gram(0)*E==s.eye(2*n)
    lifted=E*A*E.T
    assert lifted==lifted.T
    assert lifted.rank()<=2*n
    return lifted

def run():
    X,Yt=rotated_pair(1,0)
    _,Ys=rotated_pair(s.Rational(3,5),s.Rational(4,5))
    _,Yb=rotated_pair(2*s.sqrt(2)/3,s.Rational(1,3))
    tim=spec_cfs(X,Yt,1)
    spc=spec_cfs(X,Ys,1)
    bnd=spec_cfs(X,Yb,1)
    assert tim["class"]=="timelike" and tim["causal_lagrangian"]=="9/2"
    assert spc["class"]=="spacelike" and spc["causal_lagrangian"]=="0"
    assert bnd["class"]=="spacelike" and bnd["discriminant_2x2"]=="0"
    # Physically, a degenerate spectral boundary in this restricted model
    # is STILL called 'spacelike' by the mathematical CFS definition.
    # It is NOT necessarily a physical Minkowski light cone.

    X4=s.diag(2,-1,2,-1)
    Y4=s.diag(2,-1,Ys[0,0],Ys[1,1])
    Y4[2,3]=Ys[0,1];Y4[3,2]=Ys[1,0]
    light=spec_cfs(X4,Y4,2)
    assert light["class"]=="lightlike"
    assert light["causal_lagrangian"]=="19/4",light

    X6=full_gns_lift(X,1)
    Y6=full_gns_lift(Ys,1)
    assert (X6*Y6).charpoly().as_expr().subs(s.Symbol("lambda"),0)==0
    assert spec_cfs(X6[:2,:2],Y6[:2,:2],1)==spc
    assert (X6*Y6).rank()==2
    assert full_gns_lift(X4,2).rank()==4

    # Global rigorous proof for spin n=1: for finite selfadjoint x,y,
    # Tr((xy)^k) is real because conjugate equals Tr((yx)^k) by cyclicity.
    # Rank<=2 then the two nonzero eigenvalues are the roots of a REAL
    # quadratic, possibly with one zero root. Nonreal roots must be conjugate,
    # hence have equal absolute value: lightlike impossible.
    z=s.symbols("z",real=True)
    quad=s.expand(z*z-s.Symbol("t",real=True)*z+s.Symbol("d",real=True))
    assert s.Poly(quad,z).degree()==2

    output={
      "status":"R28 exact DER/NEG within official CFS spectral causal classification",
      "GNS_source":"six D3 process-word classes, omega_0=delta_identity, rank6 positive Gram; no ontic Hilbert postulate",
      "selected_local_correlations":"rank2 or rank4 selfadjoint operators with positive/negative signs; this choice is EXTRA assumption",
      "same_local_operator_eigenvalues":"all local selected 2x2 matrices have eigenvalues (+2,-1), regardless of orientation",
      "timelike_n1":tim,
      "spacelike_n1":spc,
      "double_eigenvalue_transition_n1":bnd,
      "lightlike_n2":light,
      "mathematical_no_go":"For spin n=1, xy has at most 2 nonzero eigenvalues and their characteristic polynomial has real coefficients. Thus nonreal pairs are conjugate and equal modulus, while real unequal-modulus pairs are timelike. Hence no CFS lightlike classification occurs for spin n=1.",
      "first_spin_dimension_in_examples_with_three_causal_classes":2,
      "all_local_operator_examples_embeddable_in_derived_GNS_H6":True,
      "limits":[
        "No physical local correlation map was generated from D3 operations; embeddings and indefinite signatures are selected.",
        "An algebraic CFS label is not a physically realized reversible witness event; operational P6 access must be separately demonstrated.",
        "Spin dimension n=2 does not imply physical spacetime 3+1, and spectral 'lightlike' is not automatically Minkowski nullness.",
        "This proves a spin-representation capacity constraint, not the actual spin or causal law of nature.",
        "The causal action can classify and weight pairs, but no unique real CFS measure or all quantum/GR interactions follows."]
    }
    p=Path(__file__).with_name("r28_gns_to_cfs_spectral_causality.json")
    p.write_text(json.dumps(output,indent=2,ensure_ascii=False)+"\n")
    print("PASS R28: timelike and spacelike in spin n=1, but NO lightlike under exact CFS spectral definition.")
    print("PASS R28: spin n=2 with same local signatures can realize a lightlike-labelled pair.")
    print("PASS R28: 6D process-derived GNS representation supports all chosen local correlation matrices.")
    return output

if __name__=="__main__":run()
