#!/usr/bin/env python3
"""Independent cross-sector checks for the GTRCM open derivation problem.
All laws and geometries below are IMPORTED conventional regimes. REP/DER/NEG.
Never call these GTRCM GEN.
"""
from pathlib import Path
import itertools,json,math
import numpy as np

HERE=Path(__file__).resolve().parent
def gauss_integrals(A,R):
    # Phi=A exp(-r^2/(2R^2)) ; integrate Phi^2 and |grad Phi|^2 over 3D
    r=np.linspace(0.,12*R,50001)
    phi2=A*A*np.exp(-r*r/(R*R))
    q=np.trapezoid(4*math.pi*r*r*phi2,r)
    inert=np.trapezoid(4*math.pi*r**4/(R**4)*phi2,r)
    return q,inert
def prbox():
    # Uniform binary marginals, XOR(a,b)=x*y, CHSH=4.
    p=np.zeros((2,2,2,2))
    for x,y,a,b in itertools.product(range(2),repeat=4):
        if (a^b)==(x*y):p[x,y,a,b]=0.5
    assert np.allclose(p.sum(axis=(2,3)),1)
    assert np.allclose(p.sum(axis=3),.5)
    assert np.allclose(p.sum(axis=2),.5)
    cor=np.zeros((2,2))
    for x,y in itertools.product(range(2),repeat=2):
        cor[x,y]=sum(((-1)**(a+b))*p[x,y,a,b] for a,b in itertools.product(range(2),repeat=2))
    S=cor[0,0]+cor[0,1]+cor[1,0]-cor[1,1]
    assert abs(S-4.)<1e-12
    return p,cor,S
def cycle_source():
    # Closed graph Laplacian, sum residual impossible for positive-only source.
    inc=np.array([[1,0,0,-1],[-1,1,0,0],[0,-1,1,0],[0,0,-1,1]],dtype=float)
    L=inc@inc.T
    assert np.linalg.norm(np.ones(4)@L)<1e-12
    src=np.array([1,0,0,0],dtype=float)
    q=np.linalg.pinv(L)@src
    resid=np.linalg.norm(L@q-src)
    assert abs(resid-.5)<1e-12
    return float(resid)
def main():
    results={"status":["REP","DER","NEG","OPEN"],"source":"explicit chosen 3D Gaussian, quantum box correlations, finite closed graph; not GTRCM laws",
       "quantum":{"no_signaling_pr_box":True},
       "mass":{"three_dimensional_gaussian_profiles":{}},
       "closed_poisson":{"residual_for_single_positive_source":cycle_source()},
       "limits":"All structural laws chosen; no Lorentz/GR/Born/Standard Model derivation."}
    P,E,S=prbox()
    results["quantum"]["correlations"]=E.tolist()
    results["quantum"]["CHSH_PR"]=S
    results["quantum"]["CHSH_classical_limit"]=2.
    results["quantum"]["CHSH_quantum_limit"]=2*math.sqrt(2)
    for R in (1.,2.,4.):
        q,i=gauss_integrals(1.,R)
        q0=(math.pi**1.5)*R**3
        i0=1.5*math.pi**1.5*R
        assert abs(q/q0-1)<1e-10 and abs(i/i0-1)<1e-10
        results["mass"]["three_dimensional_gaussian_profiles"][str(R)]={
           "Q":float(q),"I":float(i),"I_over_Q":float(i/q),"exact_I_over_Q":1.5/R**2}
    # Two distinct models can obey same conservation constraint:
    # qdot=-L q is dissipative, qddot=-Lq is reversible.
    assert np.isclose(results["mass"]["three_dimensional_gaussian_profiles"]["2.0"]["I_over_Q"],.375)
    path=HERE/"cross_sector_obstructions.json"
    path.write_text(json.dumps(results,indent=2))
    print("PASS",path,"CHSH",S,"Poisson residual",results["closed_poisson"]["residual_for_single_positive_source"])
    for R,x in results["mass"]["three_dimensional_gaussian_profiles"].items():
        print("R",R,"Q",round(x["Q"],6),"I",round(x["I"],6),"ratio",round(x["I_over_Q"],8))
if __name__=="__main__":main()
