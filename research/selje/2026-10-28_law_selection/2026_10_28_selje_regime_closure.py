#!/usr/bin/env python3
"""Selje 2026-10-28 exact closure obstruction and fast-thermal effective law.

Identified from Svale's Horsehead correction: common ontic world ≠ one
single predictive macro regime. Here one selected 2-zone radiation/chemistry/
transport/thermal law provides exact projection-obstruction and explicit
fast-temperature asymptotic closure. Model illustrative, NOT observationally
calibrated, not genuine MHD, not derived universe GTRCM physics.

Physical variables f1,f2 in [0,1], T1,T2. T and other zone's source
differences affect f1; nonlocal illumination affects f2:
 I1=exp(-k f1), I2=exp(-k(f1+f2))
 f_i'=a exp(gamma(T_i-1))(1-f_i)-b I_i f_i +
       mu_internal(f_j-f_i) + mu_ext(f_in-f_i)
 T_i'=(Tbg_i+chi*b*I_i*f_i-T_i)/tau
      +nu*(T_j-T_i).
Regime reduced if tau finite but small relative to chemical response:
 T*=inverse([[1+tau*nu,-tau*nu],[-tau*nu,1+tau*nu]]) H(f),
 H_i=Tbg_i+chi*b I_i f_i.
Numerical limits and strict closure obstruction via nonzero cross-Jacobian.
No observer external to physical source is asserted; an actual physical
detector is a further coupled process and would change f when loaded.
"""
import json,math
from pathlib import Path
import numpy as np
from scipy.integrate import solve_ivp
a=1.;b=40.;kap=8.;gamma=.08;chi=.35;fin=.05
Tbg=np.asarray([.6,.4])
def illum(f):
  return np.exp(-kap*np.array([f[0],sum(f)]))
def H(f):
  return Tbg+chi*b*illum(f)*f
def therm_eq(f,tau,nu):
  h=H(f);z=tau*nu
  return np.array([(1+z)*h[0]+z*h[1],z*h[0]+(1+z)*h[1]])/(1+2*z)
def chem(f,T,mu_int,mu_ext):
  ff=np.asarray(f);tt=np.asarray(T)
  form=a*np.exp(gamma*(tt-1))*(1-ff)
  destruction=b*illum(ff)*ff
  return form-destruction+mu_int*(ff[::-1]-ff)+mu_ext*(fin-ff)
def full(t,y,tau,nu,mu_int,mu_ext):
  f=np.asarray(y[:2]);T=np.asarray(y[2:])
  return np.r_[chem(f,T,mu_int,mu_ext),
          (H(f)-T)/tau+nu*(T[::-1]-T)]
def reduced(t,f,tau,nu,mu_int,mu_ext):
  return chem(f,therm_eq(f,tau,nu),mu_int,mu_ext)
def integrate(tau,nu,mu_int,mu_ext,init_f):
  ts=np.linspace(0,6,181)
  ff=np.asarray(init_f)
  init=np.r_[ff,therm_eq(ff,tau,nu)]
  sol=solve_ivp(lambda t,y:full(t,y,tau,nu,mu_int,mu_ext),
                 (0,6),init,t_eval=ts,method="BDF",rtol=4e-11,atol=2e-13)
  red=solve_ivp(lambda t,f:reduced(t,f,tau,nu,mu_int,mu_ext),
                 (0,6),ff,t_eval=ts,method="BDF",rtol=4e-11,atol=2e-13)
  assert sol.success and red.success,(sol.message,red.message)
  err=np.max(np.abs(sol.y[:2]-red.y))
  thermal_error=np.max(np.abs(sol.y[2:]-np.asarray([therm_eq(sol.y[:2,i],tau,nu) for i in range(len(ts))]).T))
  return {"tau_T":tau,"max_chemical_traj_error":float(err),"max_T_steady_slaving_error":float(thermal_error),
          "full_final_f":[float(v) for v in sol.y[:2,-1]],
          "reduced_final_f":[float(v) for v in red.y[:,-1]]}
def main():
  # Same (f1,T1) but different f2 => different f1 continuation whenever
  # real physical cross transport is active.
  f1=.2;T1=1.
  low=np.array([f1,.1]);high=np.array([f1,.7]);temp=np.array([T1,1])
  mu_int=.6;mu_ext=.1
  delta=chem(high,temp,mu_int,mu_ext)[0]-chem(low,temp,mu_int,mu_ext)[0]
  assert abs(delta-.6*mu_int)<1e-12
  # Even zero transport, downstream f2 receives different radiation
  # depending on actual upstream f1 (nonlocal photon shielding).
  fw=np.array([.2,.5]);fe=np.array([.8,.5]); T=np.array([1.,1.])
  d2=chem(fe,T,0,mu_ext)[1]-chem(fw,T,0,mu_ext)[1]
  assert d2>0
  # Same f1 but changed actual local temperature -> changed chemistry.
  t1=np.array([.7,1.]);t2=np.array([1.4,1.])
  DT=chem(fw,t2,mu_int,mu_ext)[0]-chem(fw,t1,mu_int,mu_ext)[0]
  assert DT>0
  results=[]
  for init in ((.12,.6),(.4,.52),(.9,.9)):
    row={"initial_f":list(init),"convergence":[]}
    for tau in (.005,.01,.02,.05,.1,.4,2.):
      q=integrate(tau,.5,.6,.1,init)
      row["convergence"].append(q)
      print("PASS init",init,"tau",tau,
        "max_chem_err",round(q["max_chemical_traj_error"],9),
        "thermal_err",round(q["max_T_steady_slaving_error"],9),flush=True)
    assert row["convergence"][0]["max_chemical_traj_error"] < row["convergence"][-1]["max_chemical_traj_error"]
    results.append(row)
  # Exact fast thermal eigenvalues for frozen f and background sources:
  # D_T = -(I/tau + nu[[1,-1],[-1,1]])
  # relaxation rates 1/tau (common T) and 1/tau+2nu (gradient T).
  nu=.5;tau=.02
  A=np.array([[(1+tau*nu),-tau*nu],[-tau*nu,(1+tau*nu)]])
  eig=np.linalg.eigvalsh(A)
  assert np.max(np.abs(eig-np.array([1,1+2*tau*nu])))<1e-14
  out={"status":["REP","DER","DEM","NEG","OPEN"],
       "source":"Svale 28 Oct full regime program + Astronomy & Astrophysics 704 A202 (Zannese et al, 2025) + physical chemistry/radiation/transport closures",
       "model":"Two-zone dimensionless reactive shielding, thermal memory, internal mixing and external bath",
       "closure_obstructions":{
         "same_f1_T1_different_f2":{"mu_internal":mu_int,"f2_values":[.1,.7],
           "EXACT_f1_prime_difference":delta,
           "identity":"for fixed f1,T1, change f2 by Δ changes f1' by mu_internal*Δ"},
         "downstream_nonlocal_photon_shielding":{"f1_values":[.2,.8],"f2":.5,
            "f2_prime_difference_due_to_f1":d2,
            "mathematical_proof":"I2=exp(-kappa*(f1+f2)), hence d(f2')/d(f1)=mu_internal + kappa*b*I2*f2, at fixed T2 and other variables; positive even if mu_internal=0"},
         "same_f1_different_T1":{"T1_values":[.7,1.4],"f1":.2,
            "f1_prime_difference":DT,
            "mathematical_proof":"d(f1')/d T1=gamma*a*exp(gamma*(T1-1))*(1-f1)>0"}},
       "fast_thermal_effective_law":{
         "T_star":"[(1+tau*nu)*H1+tau*nu*H2, tau*nu*H1+(1+tau*nu)*H2]/(1+2*tau*nu)",
         "f_star":"f' = chem(f,T_star(f))",
         "thermal_relaxation_rates":"1/tau and 1/tau+2nu (if f frozen)",
         "requirements":"thermal variables relax much faster than actual f changes, physical preparation transient allowed, and stable fast fiber; not exact for finite tau or external observers reacting during transient"},
       "trajectories":results,
       "limits":["The whole 4-variable dynamics, radiative shielding function and chemistry rates are selected REP; no complete H2 kinetics, gas momentum, photon conservation, magnetic field or gravity.",
         "The ratios shown are dimensionless thought experiments, not fitted Horsehead physical temperatures, rates or pressures.",
         "Fast slaving error may not be uniform near reaction bifurcations or metastable basin boundaries; domain and timescale matter.",
         "A physical astronomical observer must be modeled with its actual instrument, emission line transfer and costs; analyst f and T access is not the observer's free measurement.",
         "A correct experimental GTRCM effective regime requires predictive closure, consistency on overlaps, transport boundary terms and explicit instrument access."]}
  file=Path(__file__).with_name("2026_10_28_selje_regime_closure_results.json")
  file.write_text(json.dumps(out,indent=2,ensure_ascii=False))
  print("PASS three exact closure obstructions, two thermal eigenmodes, 21 full-vs-reduced trajectories. SAVED",file)
if __name__=="__main__":main()
