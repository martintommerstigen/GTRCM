#!/usr/bin/env python3
"""R22: [covariant response_i, response_j] defines F_ij antisymmetric;
the Jacobi identity yields geometric Bianchi dF=0 even when the
source-free Maxwell equation div F=0 is FALSE. Hence curvature from
noncommuting relational comparisons is not yet a selected FIELD DYNAMICS.
No assumption of a particle or electric substance is necessary here, but
smooth coordinate readout, local Abelian connection and derivative are REP.
"""
import sympy as S
import json
from pathlib import Path

t,x,y,z=S.symbols("t x y z",real=True)
coords=(t,x,y,z)
eta=S.diag(-1,1,1,1)

def calculate(A):
    F=S.Matrix(4,4,lambda i,j:S.diff(A[j],coords[i])-S.diff(A[i],coords[j]))
    assert F+F.T==S.zeros(4)
    triple=[]
    for i in range(4):
        for j in range(i+1,4):
            for k in range(j+1,4):
                d=S.expand(S.diff(F[j,k],coords[i])+
                           S.diff(F[k,i],coords[j])+
                           S.diff(F[i,j],coords[k]))
                triple.append(d)
    assert triple==[0]*4
    raised=eta*F*eta
    divergence=[S.simplify(sum(S.diff(raised[i,j],coords[i]) for i in range(4)))
                for j in range(4)]
    assert sum(S.diff(divergence[j],coords[j]) for j in range(4))==0
    return F,triple,divergence

def run():
    flatA=(S.Integer(0),S.Integer(0),S.Integer(0),S.Integer(0))
    nonflatA=(S.Integer(0),S.Integer(0),x*x,S.Integer(0))
    F0,B0,D0=calculate(flatA)
    F1,B1,D1=calculate(nonflatA)
    assert D0==[0]*4
    assert F1[1,2]==2*x
    assert D1==[0,0,2,0]
    gaugephase=t*x*x
    gauge=tuple(S.diff(gaugephase,v) for v in coords)
    F2,B2,D2=calculate(tuple(nonflatA[i]+gauge[i] for i in range(4)))
    assert F2==F1 and D2==D1

    # A physical source J_y=2 can satisfy Maxwell, but value is an
    # independent physical input, not selected by Bianchi/Jacobi.
    J=S.Matrix(D1)
    assert J[2]==2

    result={
      "status":"R22 exact DER/NEG, not a microscopic Maxwell-law generator",
      "geometric_identity":"F_ij=partial_i A_j-partial_j A_i and partial_[i F_jk]=0 for every smooth A",
      "selected_connection":"A_y=x², other components zero",
      "induced_curvature":"F_xy=2x, other independent components zero",
      "Jacobi_Bianchi_all_zero":True,
      "source_free_Maxwell_divergence":["0","0","2","0"],
      "source_free_Maxwell_fails":True,
      "gauge_relabeling":"A_i->A_i+partial_i(t*x²)",
      "curvature_and_divergence_unchanged":True,
      "conditional_source_to_restore_Maxwell":"J_y=2",
      "no_go":"Operational loop curvature and local phase gauge redundancy force Bianchi, NOT dynamical source-free Maxwell; field equation/source requires another physical constitutive condition.",
      "assumptions":"chosen differentiable 3+1 Lorentz representation, local U(1) connection and a scale; no physical charge or actual matter mechanism generated"
    }
    Path(__file__).with_name("r22_bianchi_not_maxwell.json").write_text(
        json.dumps(result,indent=2,ensure_ascii=False)+"\n")
    print("PASS: geometric Bianchi/Jacobi always, while source-free Maxwell violated by J_y=2.")
    print("PASS: an independent local gauge re-description leaves all effects unchanged.")
    return result
if __name__=="__main__":run()
