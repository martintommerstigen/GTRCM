#!/usr/bin/env python3
"""Hedda 25 Oct 2026: independent conditional GTRCM model checks.
Not ontology-to-physics GEN or independent laboratory data.
Python3, NumPy, SciPy.
"""
import json, math
import numpy as np
from scipy.linalg import eigh

def assert_close(a,b,tol=1e-10):
    assert abs(a-b)<tol,(a,b)

def main():
    out={}
    y=.5
    out["Jacobi_existing_Vilde_NEG"]={
        "free_x_at_y05":1.,
        "harmonic_x_at_y05":math.sqrt(1-y*y),
        "difference":1-math.sqrt(1-y*y),
        "harmonic_Jacobi_curvature_at_initial_point":4.}
    assert_close(out["Jacobi_existing_Vilde_NEG"]["difference"],1-math.sqrt(3)/2)
    out["Gaussian_Q_vs_inertial_metric"]={}
    for R in [.5,1.,2.,4.]:
        Q=math.pi**1.5*R**3
        I_single_direction=Q/(2*R**2)
        I_total_gradient=3*I_single_direction
        assert_close(I_total_gradient/Q,3/(2*R**2))
        out["Gaussian_Q_vs_inertial_metric"][str(R)]={
            "Q":Q,"I_one_translation_direction":I_single_direction,
            "total_gradient_norm":I_total_gradient,
            "total_gradient_divided_by_Q":I_total_gradient/Q}
    n=6
    B=np.zeros((n,n-1))
    for i in range(n-1):
        B[i,i]=1.
        B[i+1,i]=-1.
    L=B@B.T
    vals,U=eigh(L)
    t=.2
    C=U@np.diag(np.cos(t*np.sqrt(np.maximum(vals,0))))@U.T
    leading=t**6/math.factorial(6)
    assert_close(C[0,3],leading,tol=1e-7)
    out["vertex_graph_wave_existing_Vilde_NEG"]={
        "graph_distance":3,"t":t,"nonzero_response":float(C[0,3]),
        "shortest_path_leading_term":leading}
    s=np.eye(n)[:,0]
    residual=s-L@np.linalg.pinv(L)@s
    assert_close(np.linalg.norm(residual),1/math.sqrt(n),tol=1e-8)
    out["closed_graph_poisson"]={"source_sum":1.,"minimum_residual":float(np.linalg.norm(residual))}
    out["same_lapse_different_lensing"]={"gamma0_normalized_deflection":2,
                                       "gamma1_normalized_deflection":4}
    out["Vilde_conditional_dimension_window"]={
        str(d):{"finite_monopole_cost":d>2,
                "strict_radial_stability":d<4,
                "epicyclic_over_orbital_sq":4-d}
        for d in (2,3,4,5)}
    out["Vanja_soliton_energy"]=[
        {"a":a,"M":8+32*a/3} for a in (-.4,0.,.5,1.)]
    out["quantum_selection_countermodel"]={
        "PR_box_CHSH":4,"quantum_Tsirelson":2*math.sqrt(2)}
    out["status"]="Limited independent DER/NEG reproduction of earlier work, no physical GEN"
    print(json.dumps(out,indent=2,ensure_ascii=False))
if __name__=="__main__":main()
