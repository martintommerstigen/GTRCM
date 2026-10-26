#!/usr/bin/env python3
"""GTRCM spectral/path checks for a CHOSEN observational representation.
Does not process telescope spectra and does not derive physical ontology.
NumPy and SciPy are used for independently checkable linear-algebra tests.
"""
import json
import numpy as np
from scipy.stats import chi2

P,L=3,4
G=np.array([1/(1+5.0),1/(1+5.001),1/(1+5.002)]) # effective path scaling (assumed)
s=np.array([1.0,1.00005,0.99995,1.00002]) # local-transition ratios (assumed)
nu=np.outer(G,s)
# To keep ratios independent of raw spectral line wavelengths, nu is normalized by local reference.
def loops(x):
    a=np.log(x)
    return a[1:,1:]-a[1:,[0]]-a[[0],1:]+a[0,0]

def additive_remainder(x):
    a=np.log(x)
    return a-a.mean(axis=0,keepdims=True)-a.mean(axis=1,keepdims=True)+a.mean()

assert np.max(np.abs(loops(nu))) < 1e-12
assert np.max(np.abs(additive_remainder(nu))) < 1e-12
# Gauge: multiply all path factors by h and divide all line factors by h;
# every normalized observation is exactly unchanged.
h=37.0
assert np.allclose(np.outer(G*h,s/h),nu,atol=1e-14,rtol=1e-14)
# Real non-separability, e.g. path-specific line centroid shift.
interact=np.ones((P,L));interact[1,2]=np.exp(.018)
nu_modified=nu*interact
assert abs(loops(nu_modified)[0,1]-.018)<1e-12
# Controlled noise with fixed seed. Statistical test assumes i.i.d. Gaussian errors in log ratios
# and FIXED known line/path identities; not an astronomical fit.
rng=np.random.default_rng(20261026)
sigma=.002
noise=rng.normal(0,sigma,size=(P,L))
data_null=nu*np.exp(noise)
data_alt=nu_modified*np.exp(noise)
dof=(P-1)*(L-1)

def stat(x):
    resid=additive_remainder(x)
    chisq=float(np.sum((resid/sigma)**2))
    return {'chi2':chisq,'dof':dof,'p_conditional':float(chi2.sf(chisq,dof)),
            'max_abs_loop':float(np.max(np.abs(loops(x))))}

# For flux, F_pi=mu_p L_i T_pi. Two magnification and source terms cancel in Q
mu=np.array([2.,4.,.8]); intrinsic=np.array([1.2,2.0,.7,1.7]);T=np.ones((P,L));T[1,2]=.76
F=np.outer(mu,intrinsic)*T
flux_q=(F[1,2]/F[0,2])/(F[1,0]/F[0,0])
assert abs(flux_q-.76)<1e-12
# If source emission epochs differ, wavelength-dependent source evolution mimics chromatic Q.
# With L_i/L_j proportional to exp(gamma*t), time-delay dt gives exp(gamma*dt).
gamma=.05; dt=.2
fake_q=np.exp(gamma*dt)
assert abs(fake_q-np.exp(.01))<1e-13
# Independent arithmetic check of Iben interface published R=.243723807347 at k=.3 and R=.0063540008924 at k=1
Iben_T03=1-.243723807347; Iben_T1=1-.0063540008924
q_iben=Iben_T03/Iben_T1
result={'status':'mathematical REP DER DEM, synthetic toy data, not astrophysical validation',
        'P_paths':P,'L_lines':L,'independent_log_loop_constraints':dof,
        'max_exact_separable_log_loop':float(np.max(abs(loops(nu)))),
        'common_scale_gauge_invariant':True,
        'injected_chromatic_log_shift':.018,
        'null_simulation':stat(data_null),
        'chromatic_simulation':stat(data_alt),
        'ideal_flux_cross_ratio':float(flux_q),
        'unmatched_emission_epoch_spurious_flux_cross_ratio':float(fake_q),
        'iben_independent_transmission_cross_ratio':float(q_iben),
        'max_unitarity_error':'not computed; see Iben forward/backward solver',
        'sources':{'Iben':'research/iben/2026-10-26_operativ_regimebro_bulk_lik_grense_ulik.md',
                   'Vanja':'research/vanja/2026-10-26_hubble_jwst_felles_himmelfelt_og_gtrcm.md',
                   'Tuva':'notes/2026-10-21_tuva_clock_holonomy_and_response.md',
                   'Kaja':'research/kaja_lokal_holonomi/README.md'}}
print(json.dumps(result,ensure_ascii=False,indent=2))
