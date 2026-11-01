#!/usr/bin/env python3
"""R19: blind reconstruction of 3+1 Lorentz quadratic form from response-null cones,
then fix the remaining scale from an independent local volume response.
R20: in 1+1, identical causal cones can conceal different scalar curvature;
blind local response-density samples can reveal it under continuum assumptions.

No primitive particles, spacetime points or measurement oracle asserted.
Rays/coordinates, continuum, quadratic form, chosen physical probes and density
calibration are REP assumptions. These cannot select actual Einstein dynamics.
All arithmetic in SymPy exact rational; no random or floating-point fitting.
"""
import json
from pathlib import Path
from fractions import Fraction
import sympy as S

eta=S.diag(-1,1,1,1)
T=S.Matrix([[1,1,0,0],[0,1,1,0],[0,0,1,1],[0,0,0,1]])
G=T.T*eta*T
P=[(i,j) for i in range(4) for j in range(i,4)]
VARS=S.symbols("b0:"+str(len(P)))
B=S.zeros(4)
for (i,j),z in zip(P,VARS):
    B[i,j]=z;B[j,i]=z

def unit(r,s):
    r,s=S.Rational(r),S.Rational(s)
    d=1+r*r+s*s
    return S.Matrix([1,(1-r*r-s*s)/d,2*r/d,2*s/d])

def ray(r,s):
    return T.inv()*unit(r,s)

def fit_null_cone(train):
    tests=[S.expand((v.T*B*v)[0]) for v in train]
    C=S.Matrix([[S.diff(expr,z) for z in VARS] for expr in tests])
    kernels=C.nullspace()
    assert C.rank()==9 and len(kernels)==1,(C.rank(),len(kernels))
    vec=kernels[0]
    H=B.subs(dict(zip(VARS,vec)))
    assert H[0,0]!=0
    return S.simplify(H*(-1)/H[0,0]), C.rank()

def reconstruct():
    setups=[(0,0),(1,0),(0,1),(1,1),(-1,1),(1,-1),(-1,-1),
            (S.Rational(1,2),0),(0,S.Rational(1,2)),
            (S.Rational(1,2),S.Rational(1,2)),
            (S.Rational(-1,2),S.Rational(1,3)),
            (S.Rational(2,3),S.Rational(-1,3)),
            (S.Rational(3,5),S.Rational(4,5)),
            (S.Rational(-2,3),S.Rational(-1,2))]
    train=list(map(lambda p:ray(*p),setups[:10]))
    holdout=list(map(lambda p:ray(*p),setups[10:]))
    H,rank=fit_null_cone(train)
    assert H==G,(H,G)
    assert all((v.T*H*v)[0]==0 for v in holdout)
    # Any positive conformal multiple has IDENTICAL null directions.
    q=S.Rational(5,4)
    actual=q*G
    density=S.sqrt(-actual.det())
    assert density==q**2
    assert all((v.T*actual*v)[0]==0 for v in train+holdout)
    # If the local response density is physically measured and calibrated,
    # it picks a positive scale. It is NOT the bare number of assumed nodes.
    chosen=S.sqrt(density/S.sqrt(-H.det()))
    assert chosen==q
    recovered=chosen*H
    assert recovered==actual
    # Two alternative physical worlds: same causal probes, different scale.
    wrong=S.Rational(7,4)*G
    assert all((v.T*wrong*v)[0]==0 for v in train+holdout)
    assert S.sqrt(-wrong.det())!=density
    return {
      "quadratic_dimension":4,
      "train_null_probes":len(train),
      "heldout_null_probes":len(holdout),
      "constraint_rank":rank,
      "metric_conformal_reconstruction":[[str(H[i,j]) for j in range(4)] for i in range(4)],
      "blind_observed_volume_density":str(density),
      "recovered_positive_conformal_factor":str(chosen),
      "physical_metric_recovered_exactly":True,
      "same_cones_different_volume_countermodel":True}

def curvature():
    x=S.symbols("x",real=True)
    # 1+1 g=V(x) diag(-1,+1), so sqrt(-det g)=V.
    V=1+2*x+3*x*x
    assert S.discriminant(V,x)<0
    # For g=e^{2 sigma} eta, sigma=1/2 ln(V), scalar curvature
    # R=-2/V Box_eta sigma = -2/V sigma'' for static V(x).
    R=S.factor((S.diff(V,x)**2-V*S.diff(V,x,2))/V**3)
    assert S.simplify(R+2*S.diff(S.log(V)/2,x,2)/V)==0
    assert R.subs(x,0)==-2
    assert R.subs(x,1)==S.Rational(7,54)
    # Sample ONLY independent volume response at 3 calibration locations.
    sample_x=[-1,0,1]
    sample_y=[V.subs(x,k) for k in sample_x]
    a,b,c=S.symbols("a b c")
    sol=S.solve([a*k*k+b*k+c-y for k,y in zip(sample_x,sample_y)],(a,b,c),dict=True)
    assert len(sol)==1 and sol[0]=={a:3,b:2,c:1}
    blind=a*x*x+b*x+c
    blind=S.simplify(blind.subs(sol[0]))
    assert blind==V
    heldouts=[S.Rational(-3,2),S.Rational(1,2),S.Rational(3,2),S.Rational(2)]
    assert all(blind.subs(x,k)==V.subs(x,k) for k in heldouts)
    # Causal null condition -(dt)^2+(dx)^2=0 is unchanged for ALL V>0.
    # But curvature is not identically zero, unlike V=1.
    assert R!=0
    return {
      "representation":"1+1 Lorentz metric, smooth static conformal V(x)>0; physical response-density samples are assumed",
      "metric_family":"g=V(x) diag(-1,+1)",
      "observable_cone":"dt=±dx, unchanged under every positive V(x)",
      "assumed_volume_response_function":"V(x)=1+2*x+3*x²",
      "three_training_density_pairs":[[str(k),str(v)] for k,v in zip(sample_x,sample_y)],
      "heldout_density_probes":len(heldouts),
      "inferred_scalar_curvature":"((V')^2-V V'')/V^3",
      "curvature_at_x0":str(R.subs(x,0)),
      "curvature_at_x1":str(R.subs(x,1)),
      "null_only_flat_curvature_countermodel":"V(x)=1 gives R=0 with same null rays",
      "not_selected":"Einstein equation, stress tensor, physical 3+1, matter couplings, density calibration."}

def main():
    a=reconstruct();b=curvature()
    out={"status":"R19/R20 REP/DER/NEG, no fundamental law GEN",
         "blind_3plus1_cone_and_volume":a,
         "blind_1plus1_density_and_curvature":b}
    Path(__file__).with_name("r19_r20_causal_geometry.json").write_text(
        json.dumps(out,indent=2,ensure_ascii=False)+"\n")
    print("PASS R19: 10 blinded null probes infer 3+1 conformal metric rank 9/10, 4 holdout rays")
    print("PASS R19: volume response fixes conformal scale 5/4; wrong 7/4 scale falsified")
    print("PASS R20: same causal cone, two different curvatures; 3 volume calibrations + 4 heldouts")
    return out
if __name__=="__main__":main()
