#!/usr/bin/env python3
"""R29: a Lorentz SIGNATURE in RESPONSE-PARAMETER SPACE from spectral comparison.

Under fixed selected local CFS correlation X=diag(2,-1), any other selfadjoint
2x2 operator Y=a I + b_x sigma_x + b_y sigma_y + b_z sigma_z gives

Delta := Tr(XY)^2 - 4 det(XY)
       = (3a+b_z)^2 - 8(b_x^2+b_y^2).

This is degenerate Lorentzian quadratic form (1 positive, 2 negative,
1 null direction) on the four comparison-response coefficients. On the
CFS admissible indefinite-Y sector (det Y<0), det(XY)>0, therefore:
  Delta>0: timelike, CFS L=Delta/2
  Delta<=0: spacelike, CFS L=0.
Crucial: algebraic Delta=0 is STILL classified CFS 'spacelike', NOT the
separate spectral 'lightlike' class. It is a causal boundary but not a
Minkowski physical cone or spacetime, nor an actual natural law.
"""
import json
from pathlib import Path
import sympy as s

a,bx,by,bz=s.symbols("a bx by bz",real=True)
X=s.diag(2,-1)
Y=s.Matrix([[a+bz,bx-s.I*by],[bx+s.I*by,a-bz]])
VARS=(a,bz,bx,by)

def theoretical():
    P=X*Y
    d=s.factor(s.trace(P)**2-4*P.det())
    expected=(3*a+bz)**2-8*(bx**2+by**2)
    assert s.simplify(d-expected)==0
    # Quadratic spectral-null surface: rank three signature (+,--,0).
    h=s.hessian(d,VARS)/2
    assert h.rank()==3
    eigen=h.eigenvals()
    signs={"positive":0,"negative":0,"zero":0}
    for e,m in eigen.items():
        if e.is_positive:signs["positive"]+=m
        elif e.is_negative:signs["negative"]+=m
        else:
            assert s.simplify(e)==0
            signs["zero"]+=m
    assert signs=={"positive":1,"negative":2,"zero":1},signs
    return d,h,signs

def example(vals):
    W=Y.subs(vals)
    det=s.factor(W.det())
    assert det<0  # exactly 1 positive + 1 negative eigenvalue
    P=X*W
    delta=s.simplify(s.trace(P)**2-4*P.det())
    roots=list(P.eigenvals().keys())
    assert len(roots) in (1,2)
    eigenvalues=[]
    for root,num in P.eigenvals().items():eigenvalues.extend([root]*num)
    assert len(eigenvalues)==2
    mods2=[s.simplify(s.expand_complex(s.conjugate(v)*v)) for v in eigenvalues]
    same=s.simplify(mods2[0]-mods2[1])==0
    allreal=all(s.simplify(s.im(s.expand_complex(v)))==0 for v in eigenvalues)
    category="spacelike" if same else ("timelike" if allreal else "lightlike")
    assert category==("timelike" if delta>0 else "spacelike"),(vals,delta,category)
    lag=s.simplify(s.Max(delta,0)/2)
    return {"Y":[[str(W[i,j]) for j in range(2)] for i in range(2)],
            "det_Y":str(det),"spectrum_xy":[str(v) for v in eigenvalues],
            "discriminant":str(delta),
            "causal_spectral_class":category,
            "CFS_Lagrangian":str(lag)}

def run():
    d,h,signs=theoretical()
    tests={
        "timelike":example({a:s.Rational(1,2),bz:s.Rational(3,2),bx:0,by:0}),
        "spacelike":example({a:0,bz:0,bx:1,by:0}),
        "spectral_boundary":example({a:0,bz:2*s.sqrt(2),bx:1,by:0}),
    }
    assert tests["timelike"]["CFS_Lagrangian"]=="9/2"
    assert tests["spacelike"]["CFS_Lagrangian"]=="0"
    assert tests["spectral_boundary"]["discriminant"]=="0"
    assert tests["spectral_boundary"]["causal_spectral_class"]=="spacelike"
    # A simultaneous re-description cannot change actual product spectrum.
    U=s.Matrix([[s.Rational(3,5),-s.Rational(4,5)],
                [s.Rational(4,5),s.Rational(3,5)]])
    assert U.T*U==s.eye(2)
    for vals in ({a:s.Rational(1,2),bz:s.Rational(3,2),bx:0,by:0},
                 {a:0,bz:0,bx:1,by:0},
                 {a:0,bz:2*s.sqrt(2),bx:1,by:0}):
        W=Y.subs(vals)
        Q=(U*X*U.T)*(U*W*U.T)
        assert Q==U*(X*W)*U.T
        assert Q.charpoly().as_expr()==(X*W).charpoly().as_expr()
    result={
      "status":"R29 exact REP/DER/DEM; no physical spacetime or CFS dynamics GEN",
      "chosen_fixed_local_response":"X=diag(2,-1), spin n=1 indefinite correlation operator",
      "generic_other_response":"Y=a*I + bx*sigma_x + by*sigma_y + bz*sigma_z, detY<0",
      "spectral_discriminant":str(d),
      "response_quadratic_signature":signs,
      "effective_cone_coordinates":"u=3a+bz, v=sqrt(8)bx, w=sqrt(8)by => Delta=u^2-v^2-w^2",
      "CFS_L_on_indefinite_sector":"Max(Delta,0)/2",
      "exact_examples":tests,
      "simultaneous_unitary_relabeling_invariant":True,
      "boundary_caution":"Delta=0 is spectral CFS spacelike; at n=1 there is no distinct CFS lightlike class, despite an effective algebraic Lorentz-null boundary.",
      "physical_limits":[
          "Response-coordinate Lorentzian signature 1+2 is a quotient parameter-space quadratic, NOT physical 2+1 or 3+1 spacetime.",
          "The local operators with indefinite (+,-) signature and the complex coefficient algebra were CHOSEN.",
          "The label comes from spectral comparison; a physically coupled responder/witness is not automatically created (GTRCM P6).",
          "No metric distance, causal time orientation, action minimizer, Dirac, Einstein, Born or empirical dimension followed."]
    }
    Path(__file__).with_name("r29_discriminant_response_cone.json").write_text(
       json.dumps(result,ensure_ascii=False,indent=2)+"\n")
    print("PASS R29: exact Lorentz-signature discriminant from two selfadjoint correlations.")
    print("PASS R29: timelike Delta>0 / spacelike Delta<=0; CFS L=max(Delta,0)/2.")
    print("PASS R29: spectral boundary is NOT CFS lightlike; unitary-basis invariance.")
    return result
if __name__=="__main__":run()
