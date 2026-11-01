#!/usr/bin/env python3
"""R30: CFS actual time-orientation functional and antiunitary conjugation.

SOURCE: official CFS cone page:
    C(x,y)=i Tr(y x P_y P_x - x y P_x P_y)
where P_x projects onto im x. This is separate from the symmetric
pair spectral CFS causal Lagrangian.

Take GNS D3 response space H6 with omega_0 (Gram I6). Embed a selected
rank-2 CFS correlation pair on a 3-dim active response subspace.
X=diag(2,-1,0), Y=U diag(alpha,-beta,0) U^*, where U is normalized
discrete Fourier transform F3, alpha,beta>0. P_x=diag(1,1,0),
P_y=U P_x U^*.

Exact:
    Tr(XY)=(alpha-beta)/3
    Discriminant=(alpha^2-26 alpha beta+beta^2)/9
    C(X,Y)=sqrt(3)(alpha+beta)/3
At alpha=100,beta=1: timelike (discriminant>0), C positive.
Global complex conjugation X,Y -> conjugate(X),conjugate(Y):
    C -> -C, but CFS L, pair causal type, measure trace,
    boundedness, and global causal action unchanged.

This is an exact conditional DEM, not a demonstration of actual
fundamental time, quantum dynamics, cosmology, or a unique arrow.
CFS does not require unique minimizers; conjugated configurations
can be distinct initial/boundary states of ONE dynamical theory.
"""
from pathlib import Path
import json
import sympy as s
from soelve_r27_gns_from_processes import gram

I=s.I
omega=(-1+s.sqrt(3)*I)/2
U=s.Matrix([[omega**(i*j) for j in range(3)] for i in range(3)])/s.sqrt(3)
X=s.diag(2,-1,0)
PX=s.diag(1,1,0)
PY=s.simplify(U*PX*U.H)

def pair(alpha,beta):
    assert alpha>0 and beta>0
    Y=s.simplify(U*s.diag(alpha,-beta,0)*U.H)
    return X,Y,PX,PY

def orientation(A,B,PA,PB):
    return s.simplify(I*s.trace(B*A*PB*PA-A*B*PA*PB))

def spect_pair(A,B):
    AB=A*B
    tr=s.simplify(s.trace(AB))
    t2=s.simplify(s.trace(AB*AB))
    delta=s.factor(2*t2-tr*tr)
    # rank 2, nonzero eigenvalue pair determinant = (tr^2-delta)/4
    product=s.factor((tr*tr-delta)/4)
    assert s.simplify(product)>0
    causal="timelike" if delta>0 else "spacelike"
    lag=s.simplify(s.Max(delta,0)/2)
    spectral_weight=s.sqrt(s.Abs(product))*2 if delta<=0 else s.sqrt(tr*tr)
    # if real eigenvalues have same sign, |λ+|+|λ-|=|tr|.
    return {"trace":tr,"discriminant":delta,"product":product,
            "causal_class":causal,"CFS_L":lag,
            "spectral_weight":s.simplify(spectral_weight)}

def lift(A):
    E=s.zeros(6,3)
    for j in range(3): E[j,j]=1
    return E*A*E.T

def main():
    assert s.simplify(U.H*U-s.eye(3))==s.zeros(3)
    assert gram(0)==s.eye(6)
    assert s.simplify(PY*PY-PY)==s.zeros(3)
    assert s.simplify(PY.H-PY)==s.zeros(3)
    a,b=s.symbols("alpha beta",positive=True)
    A,Y,PA,PB=pair(a,b)
    C=orientation(A,Y,PA,PB)
    tr=s.factor(s.trace(A*Y))
    delta=s.factor(2*s.trace((A*Y)**2)-tr**2)
    assert s.simplify(C-s.sqrt(3)*(a+b)/3)==0
    assert s.simplify(tr-(a-b)/3)==0
    assert s.simplify(delta-(a*a-26*a*b+b*b)/9)==0
    assert s.simplify(orientation(Y,A,PB,PA)+C)==0

    tests=[]
    for al,be in ((2,1),(100,1)):
        x,y,px,py=pair(s.Integer(al),s.Integer(be))
        first=spect_pair(x,y)
        second=spect_pair(y,x)
        assert first==second
        cc=orientation(x,y,px,py)
        assert s.simplify(cc-s.sqrt(3)*(al+be)/3)==0
        conj=lambda Z:Z.conjugate()
        x2,y2,px2,py2=map(conj,(x,y,px,py))
        flipped=orientation(x2,y2,px2,py2)
        assert s.simplify(flipped+cc)==0
        assert spect_pair(x2,y2)==first
        # Complex conjugation of rank2 operator pair changes temporal
        # orientation yet cannot change any action assembled from moduli.
        assert s.simplify(orientation(y,x,py,px)+cc)==0
        # GNS embedding is a genuine 6D response Hilbert representation.
        assert (lift(x)*lift(y)).rank()==2
        tests.append({
          "alpha":al,"beta":be,"C_xy":str(cc),"C_yx":str(-cc),
          "C_after_complex_conjugation":str(flipped),
          "spectral_pair":{k:str(v) for k,v in first.items()},
          "GNS_6D_embedding_checked":True})
    assert tests[0]["spectral_pair"]["causal_class"]=="spacelike"
    assert tests[1]["spectral_pair"]["causal_class"]=="timelike"
    assert tests[1]["C_xy"]=="101*sqrt(3)/3"

    # On a FULL rank model over H2, P_x=P_y=I, so C= i Tr([Y,X])=0.
    x2d=s.diag(2,-1)
    y2d=s.Matrix([[0,1],[1,0]])
    assert orientation(x2d,y2d,s.eye(2),s.eye(2))==0

    # Antiunitary conjugation preserves any rank-restricted CFS causal
    # action and the volume, trace and boundedness constraints because
    # it conjugates the operator product eigenvalues.
    result={
      "status":"R30 exact DER/NEG, conditional CFS time orientation; not a GTRCM natural law",
      "official_orientation":"C(x,y)=i Tr(yx Py Px - xy Px Py)",
      "chosen_GNS_source":"D3 process algebra with positive omega0; complex H6 reconstructed, not ontologically primitive",
      "selected_local_operator_family":"X=diag(2,-1,0), Y=F3 diag(alpha,-beta,0) F3^*, both spin n=1 local CFS correlations",
      "symbolic_trace":"(alpha-beta)/3",
      "symbolic_discriminant":"(alpha²-26 alpha beta+beta²)/9",
      "symbolic_time_orientation":"sqrt(3)(alpha+beta)/3",
      "exact_examples":tests,
      "full_rank_support_orientation_zero":True,
      "time_orientation_changes_sign_under_conjugation":True,
      "spectral_causal_action_unchanged_under_conjugation":True,
      "mathematical_no_go":"The standard CFS causal action and its volume, trace, boundedness constraints are invariant under global complex conjugation, while the anti-symmetric time-orientation functional changes sign. Thus action/constraints alone do not select an absolute arrow between conjugate configurations.",
      "critical_caveats":[
        "CFS defines future/past using the sign of C only for TIMELIKE pair separation; C may be nonzero for spacelike pairs without an oriented causal relation.",
        "Conjugate minima/configurations need not be two FUNDAMENTAL laws; they may be distinct histories/conditions within one law.",
        "Actual CFS chronological relation need not be transitive; no universal master time follows.",
        "The DFT3 local response directions, CFS spin signature, and the complex response phase were selected model ingredients.",
        "No real physical time arrow, irreversibility, thermodynamics, measurement, Dirac matter, or Einstein dynamics were generated."],
      "external_source":"https://causal-fermion-system.com/theory/math/cones/"
    }
    p=Path(__file__).with_name("r30_cfs_time_orientation_reversal.json")
    p.write_text(json.dumps(result,indent=2,ensure_ascii=False)+"\n")
    print("PASS R30: spectral CFS causal type/action symmetric, actual CFS orientation anti-symmetric.")
    print("PASS R30: chosen timelike pair C=101*sqrt(3)/3, orientation flipped by complex conjugation.")
    print("PASS R30: all data embed in process-derived GNS H6; fullrank H2 time-orientation is zero.")
    return result
if __name__=="__main__":main()
