#!/usr/bin/env python3
"""Neo R53: CFS temporal contact under a physically represented pure record.

GTRCM provenance: Martin Tømmerstigen, from Sølve R39--R52.
Status REP/DER/DEM/NEG, not GEN. Requires SymPy; run python3 neo_r53.py.
A selected spin-1 product-register model, not general physical memory.
"""
import json
from fractions import Fraction as F
import sympy as s

def origin():
    w=(-1+s.I*s.sqrt(3))/2
    u=s.Matrix([[1,1,1],[1,w,w*w],[1,w*w,w]])/s.sqrt(3)
    x=s.diag(2,-1,0)
    y=u*s.diag(s.Rational(101,100),-s.Rational(1,100),0)*u.conjugate().T
    px=s.diag(1,1,0)
    py=u*px*u.conjugate().T
    assert s.simplify(u.conjugate().T*u-s.eye(3))==s.zeros(3)
    return x,y,px,py

def C(x,y,px,py):
    return s.simplify(s.I*s.trace(y*x*py*px-x*y*px*py))

def L_timelike(x,y):
    """Valid for verified timelike pairs with two real nonzero eigenvalues."""
    a=x*y
    return s.simplify((2*s.trace(a*a)-s.trace(a)**2)/2)

def checked_pair():
    x,y,px,py=origin()
    c0=C(x,y,px,py)
    l0=L_timelike(x,y)
    assert s.simplify(c0-17*s.sqrt(3)/50)==0
    assert l0==s.Rational(947,22500)
    r=s.Matrix([1,0]);t=s.Matrix([s.Rational(3,5),s.Rational(4,5)])
    R=r*r.T;T=t*t.T
    X=s.kronecker_product(x,R);Y=s.kronecker_product(y,T)
    PX=s.kronecker_product(px,R);PY=s.kronecker_product(py,T)
    overlap=(r.T*t)[0];q=s.simplify(overlap**2); f=q**2
    assert overlap==s.Rational(3,5) and f==s.Rational(81,625)
    assert X.rank()==Y.rank()==2
    assert s.trace(X)==1 and s.simplify(s.trace(Y)-1)==0
    cc=C(X,Y,PX,PY);ll=L_timelike(X,Y)
    assert s.simplify(cc-f*c0)==0
    assert s.simplify(cc-1377*s.sqrt(3)/31250)==0
    assert s.simplify(ll-f*l0)==0
    assert ll==s.Rational(8523,1562500)
    for power in (1,2):
        assert s.simplify(s.trace((X*Y)**power)-
                          q**power*s.trace((x*y)**power))==0
    # Orthogonal records: all cross correlations and C vanish.
    v=s.Matrix([0,1]); Q=v*v.T
    Yo=s.kronecker_product(y,Q);PYo=s.kronecker_product(py,Q)
    assert X*Yo==s.zeros(6)
    assert C(X,Yo,PX,PYo)==0
    return {"base_C":"17*sqrt(3)/50","new_C":"1377*sqrt(3)/31250",
            "base_L":"947/22500","new_L":"8523/1562500",
            "ratio_L_and_C":"81/625","orthogonal_pair_product_zero":True}

def design_bound():
    """A complex projective 2-design has M2=Pi_sym/[d(d+1)/2].
    For a given pure atom of weight a, positivity forces
    a <= 2/[d(d+1)]. This does NOT exclude other CFS minimizers."""
    a=F(1,12)
    out={}
    for d in (3,4,5,33,96,99):
        max_mass=F(2,d*(d+1))
        out[str(d)]={"max_mass":str(max_mass),
                     "a_1_over_12_admissible":a<=max_mass}
    assert out["4"]["a_1_over_12_admissible"]
    assert not out["5"]["a_1_over_12_admissible"]
    assert not out["96"]["a_1_over_12_admissible"]
    n=96*97//2
    a_psd=F(1,2)*(a*a+(1-a)**2/F(n-1))
    assert a_psd==F(199,55860)
    return {"thresholds":out,"dimension_max_for_a_1_over_12":4,
            "H96_PSD_moment_lower_bound":str(a_psd)}

def main():
    # D for two pure record states = sqrt(1-|<r|s>|^2)
    # Thus C_new/C_old = (1-D^2)^2 in this product model.
    records={str(d):str((1-d*d)**2)
             for d in [F(0),F(1,5),F(3,5),F(4,5),F(1)]}
    assert records["4/5"]=="81/625"
    result={"status":"PASS",
            "scope":"Conditional CFS spin-1 pure product register; NOT physical GEN",
            "source":"Neo from Martin Tømmerstigen GTRCM, preserving Sølve R39-R52",
            "rank2_timelike_example":checked_pair(),
            "trace_distance_to_C_ratio":records,
            "design_atom_limit":design_bound(),
            "critical_open":"Autonomous, coupled source-register-apparatus dynamics, full EL stability, actual physical laws and empirical validation"}
    print(json.dumps(result,indent=2,ensure_ascii=False))

if __name__=="__main__":
    main()
