#!/usr/bin/env python3
"""Selje 2026-10-28: one shared, chosen radiation-shielding-chemistry-
transport law yields multiple effective regimes and observable closure gaps.
REP->DER/DEM/NEG; NOT empirical fit to Horsehead or GTRCM GEN.

A single continuous normalized H2-like fraction f is formed from a
reservoir with rate a, radiatively dissociated by b*exp(-kappa*f),
and exchanged with an external physical reservoir f_in at rate mu:
 df/ds = a*(1-f)-b*f*exp(-kappa*f)+mu*(f_in-f).
Photons, flow, dust shielding and H/H2 chemistry are represented by
selected functions, not derived from GTRCM. s is model clock.
The stationary rate balance gives a fold condition in (f,b):
 C=a+mu*f_in, A=a+mu, F=C-A f-b f exp(-kappa*f).
 b(f)=(C-A f)exp(kappa*f)/f.
 db/df=0 <=> kappa A f^2-kappa C f+C=0.
 Two possible turns only if kappa C>4A.
 This by itself is NECESSARY but not sufficient for 3 physical roots at
 a particular chosen b. Verify all physical roots and their stability.

REGIME COUPLING: a chosen 2-zone chemical/radiation/heat network
with y=(f1,f2,T1,T2), I1=exp(-k*f1), I2=exp(-k*(f1+f2)),
a_i(T)=a*exp(gamma*(T_i-1)).
 d f_i/ds = a_i*(1-f_i)-b*I_i*f_i+mu*(f_j-f_i)+J_i
 d T_i/ds = (Tbg_i+chi*b*I_i*f_i-T_i)/tau_T
             +nu*(T_j-T_i)
 J_i = local reservoir mixing mu_ext*(f_in-f_i).
This includes cross-zone transport, radiative nonlocal coupling
and thermal feedback to chemical rate, but not MHD, gravity or true
photon energy conservation. Numeric demonstration only.

Most important: exact scalar fold + explicit 2-zone physics shows why
one fixed set of constructed microprocess rules admits different
effective state responses. It does not derive the source laws.
"""
import json,math
from pathlib import Path
import numpy as np
from scipy.optimize import brentq,root
from scipy.integrate import solve_ivp

a,b,kappa,f_in=1.,40.,8.,.05
def F(f,mu):
    return a*(1-f)-b*f*np.exp(-kappa*f)+mu*(f_in-f)
def Fp(f,mu):
    return -(a+mu)-b*np.exp(-kappa*f)*(1-kappa*f)
def folds(mu):
    A=a+mu;C=a+mu*f_in
    disc=C*C-4*A*C/kappa
    if disc <= 0:return []
    fs=[(C-math.sqrt(disc))/(2*A),(C+math.sqrt(disc))/(2*A)]
    bs=[(C-A*f)*math.exp(kappa*f)/f for f in fs]
    return [{"f":f,"b_required":bb} for f,bb in zip(fs,bs)]
def roots_scalar(mu):
    fs=np.linspace(0,1,4001)
    rr=[]
    for x,y in zip(fs[:-1],fs[1:]):
        if F(x,mu)*F(y,mu)<0:
            r=brentq(lambda z:F(z,mu),x,y,xtol=1e-14)
            if not rr or abs(rr[-1]["f"]-r)>1e-7:
                rr.append({"f":r,"derivative":Fp(r,mu),"stable":bool(Fp(r,mu)<0)})
    assert all(0<r["f"]<1 for r in rr)
    return rr
def thermo_rhs(s,y,mu,nu,gamma=.08,chi=.35,tau=2.,mu_ext=.05):
    f1,f2,T1,T2=y
    ff=np.array([f1,f2]);tt=np.array([T1,T2])
    I=np.exp(-kappa*np.array([f1,f1+f2]))
    af=a*np.exp(gamma*(tt-1))
    formation=af*(1-ff)
    dissociation=b*I*ff
    chem=formation-dissociation
    mix=mu*(ff[::-1]-ff)
    bath=mu_ext*(f_in-ff)
    dff=chem+mix+bath
    heat=np.array([.6,.4])+chi*dissociation
    dtt=(heat-tt)/tau+nu*(tt[::-1]-tt)
    return [dff[0],dff[1],dtt[0],dtt[1]]
def solve_zone(mu,nu,f_start,mu_ext=.05):
    init=[f_start,f_start,1.,1.]
    sol=solve_ivp(lambda t,y:thermo_rhs(t,y,mu,nu,mu_ext=mu_ext),
       (0,80),init,method="BDF",rtol=2e-10,atol=1e-12)
    assert sol.success
    eq=sol.y[:,-1]
    residual=thermo_rhs(80,eq,mu,nu,mu_ext=mu_ext)
    assert np.linalg.norm(residual)<1e-7,(mu,f_start,eq,residual)
    assert all(0<=v<=1.000001 for v in eq[:2])
    return {"initial_f":f_start,
      "final_f1":float(eq[0]),"final_f2":float(eq[1]),
      "final_T1":float(eq[2]),"final_T2":float(eq[3]),
      "max_final_residual":float(max(abs(x) for x in residual))}
def main():
    mu_grid=[0,.05,.1,.2,.3,.5,.7,1,1.2,2,4]
    scalar=[]
    for mu in mu_grid:
        rr=roots_scalar(mu)
        fl=folds(mu)
        scalar.append({"mu":mu,"roots":rr,"folds_for_variable_b":fl,
          "naive_fold_condition":kappa*(a+mu*f_in)>4*(a+mu)})
        print("SCALAR mu",mu,"roots",[(round(x["f"],6),x["stable"]) for x in rr],
           "fold condition",bool(fl),flush=True)
    assert len(scalar[0]["roots"])==3
    assert len(scalar[-1]["roots"])==1
    assert not scalar[-1]["folds_for_variable_b"]
    # Derive exact criterion of NO FOLDS independently of b:
    mu_crit=a*(kappa-4)/(4-kappa*f_in)
    assert abs(mu_crit-10/9)<1e-13
    for mu in (0,mu_crit*0.8):
        assert len(folds(mu))==2
    for mu in (mu_crit,2*mu_crit):
        assert len(folds(mu))==0
    # 2-zone simulated thought experiment; flow weak/strong, same selected
    # chemistry and geometry; one-way incident light with local shielding.
    zones=[]
    for mu_ext in (.05,.3,.5,1.2,3.):
        for mu in (0.0,.6,3.0):
            for nu in (.0,.5):
                low=solve_zone(mu,nu,.005,mu_ext=mu_ext)
                high=solve_zone(mu,nu,.995,mu_ext=mu_ext)
                dist=math.sqrt(sum((low[k]-high[k])**2 for k in ("final_f1","final_f2","final_T1","final_T2")))
                zones.append({"internal_mix_mu":mu,"external_bath_mu_ext":mu_ext,"thermal_exchange_nu":nu,
                    "low_prep":low,"high_prep":high,"attractor_state_distance":dist})
                print("2ZONE mu",mu,"external",mu_ext,"nu",nu,
                    "f(low)",round(low["final_f1"],5),round(low["final_f2"],5),
                    "f(high)",round(high["final_f1"],5),round(high["final_f2"],5),
                    "distance",round(dist,6),flush=True)
    # Regression exact sign of fold at fixed b requires scanning full roots
    # and actual alternative initial states, not just fold discriminant.
    out={"status":["REP","DER","DEM","NEG","OPEN"],
      "source":"Svale Oct 28 Horsehead regime corrections, verified Zannese et al. A&A 704 A202 2025 and Hwang et al. Astronomical Journal 165 198 2023",
      "concept":"One chosen coupled chemistry/radiation/transport rule can yield different effective regimes depending on physically changing inter-process rate ratios, without different fundamental laws.",
      "chosen_chemistry":"F(f)=a*(1-f)-b*exp(-kappa*f)*f+mu*(f_in-f), all physically normalized, a=1,b=40,kappa=8,f_in=.05",
      "folds":"C=a+mu*f_in,A=a+mu, b(f)=(C-Af)exp(kappa*f)/f; 2 folds possible iff kappa C>4A, independently of b; for these parameters mu_crit=10/9. Three roots additionally require chosen b between the fold thresholds.",
      "scalar_mu_crit_no_fold":mu_crit,"scalar_results":scalar,
      "coupled_two_zone":{"equations":"f_i'=a*exp(gamma*(T_i-1))*(1-f_i)-b*I_i*f_i+mu*(f_j-f_i)+.05*(f_in-f_i); T_i'=(T_bg_i+chi*b*I_i*f_i-T_i)/tau+nu*(T_j-T_i), I1=exp(-k*f1),I2=exp(-k*(f1+f2))",
       "parameters":{"a":a,"b":b,"kappa":kappa,"gamma":.08,"chi":.35,"tau_T":2.,"f_in":f_in,"mu_external_bath":.05,
          "background_T":[.6,.4]},"results":zones},
      "limitations":["This is a selected minimal photochemistry-radiation-transport-heat *analogue*, NOT calibrated radiative MHD, stellar astrophysics or a Horsehead prediction.",
       "The shielding function exp(-kappa*f) and local formation rates, graph and clock are put in by hand; they are not a microevent law generated from GTRCM.",
       "No magnetic field, momentum, pressure feedback, ionization, line transfer, real SI units or observed spatial geometry included.",
       "The two-zone radiation treatment is deliberately not enough to explain the December 2025 JWST spectra; quantitative astro constraints require independent modeling.",
       "Mere existence of two effective attractors does not prove autonomous evolution of effective laws. Closed predictive observable and its time scale need independent testing.",
       "An observing instrument, line excitation, beam integration and inverse model are not physically modeled here."],
      "falsifiers":["If a proposed one-regime reduced model predicts a single f at fixed physical params when three stable/unstable fixed points exist, it is invalid without an additional state/history.",
         "If strong mixing turns the scalar threshold off, a model asserting an invariant bistability regardless of environmental transport is refuted.",
         "Even if this analogue matches one gross nebular observable, it does not prove GTRCM fundamental physics."]}
    file=Path(__file__).with_name("2026_10_28_selje_multiregime_horsehead_results.json")
    file.write_text(json.dumps(out,indent=2,ensure_ascii=False))
    print("PASS exact scalar fold + 2ZONE",len(zones),"solutions; SAVED",file)
if __name__=="__main__":main()
