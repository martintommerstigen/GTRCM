#!/usr/bin/env python3
"""R24: Explicit 1+1 geometric curvature != Einstein gravitational dynamics.

For g_ab=V(x)diag(-1,+1), V=1+2x+3x², Ricci scalar nonzero.
Yet R_ab - 1/2 R*g_ab = identically ZERO, a 2-dimensional identity.
This falsifies the leap from R20 reconstructed curvature to actual GR,
and makes explicit why dimensionality and physical matter coupling matter.
"""
import json
import sympy as S
from pathlib import Path

t,x=S.symbols("t x",real=True)
coords=(t,x)
V=1+2*x+3*x*x
g=S.diag(-V,V)
ginv=g.inv()
n=2

def christoffel():
    return [[[S.factor(sum(ginv[a,d]*
        (S.diff(g[d,c],coords[b])+
         S.diff(g[d,b],coords[c])-
         S.diff(g[b,c],coords[d]))/2 for d in range(n)))
        for c in range(n)] for b in range(n)] for a in range(n)]

def main():
    gam=christoffel()
    ricci=S.Matrix(n,n,lambda b,d:S.factor(sum(
      S.diff(gam[a][d][b],coords[a]) -
      S.diff(gam[a][a][b],coords[d]) +
      sum(gam[a][a][e]*gam[e][d][b] -
          gam[a][d][e]*gam[e][a][b] for e in range(n))
      for a in range(n))))
    scalar=S.factor(sum(ginv[i,j]*ricci[i,j]
                        for i in range(n) for j in range(n)))
    Ein=S.simplify(ricci-g*scalar/2)
    expected=S.factor((S.diff(V,x)**2-V*S.diff(V,x,2))/V**3)
    assert S.simplify(scalar-expected)==0
    assert scalar.subs(x,0)==-2 and scalar.subs(x,1)==S.Rational(7,54)
    assert Ein==S.zeros(2)
    assert scalar!=0
    data={"status":"R24 exact classical DER/NEG; not GTRCM gravitation law GEN",
      "metric":"g=V(x)*diag(-1,+1), V=1+2x+3x²",
      "scalar_curvature":str(scalar),
      "scalar_at_x0":str(scalar.subs(x,0)),
      "scalar_at_x1":str(scalar.subs(x,1)),
      "Ricci_tensor":[[str(ricci[i,j]) for j in range(n)] for i in range(n)],
      "Einstein_tensor":"identically zero in 1+1 despite nonzero scalar curvature",
      "no_go":"Reconstructing causal cones, physical volume, and curvature is insufficient to infer GR dynamics or a nontrivial Einstein tensor in 1+1. Actual 3+1 field content/action and physical source must still be justified.",
      "assumptions":"2D smooth conformal metric and standard Levi-Civita curvature; nothing about microevent law selection."}
    Path(__file__).with_name("r24_curvature_not_gravity.json").write_text(
       json.dumps(data,indent=2,ensure_ascii=False)+"\n")
    print("PASS: R20 Ricci curvature scalar reconstructed directly from Christoffel symbols.")
    print("PASS: Einstein tensor exactly zero despite curvature -2 at x0.")
    return data
if __name__=="__main__":main()
