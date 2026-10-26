"""Iben, 2026-10-26. Independent arithmetic only, NOT fits to calibrated HST/JWST images.
Requires scipy, numpy. Run: python experiments/iben/hst_jwst_overlap_crosschecks.py
"""
import numpy as np
from scipy.integrate import quad
from scipy.constants import c, G, parsec
H0 = 70*1000/(1e6*parsec)
OM = .3
MSUN = 1.98847e30

def hubble_ratio(z):
    return np.sqrt(OM*(1+z)**3 + (1-OM))
def dc(z):
    return c/H0*quad(lambda q: 1/hubble_ratio(q),0,z,epsrel=1e-10)[0]
def da(z):
    return dc(z)/(1+z)
zl,zs=.3072,2.0
Dl=da(zl); Ds=da(zs); Dls=(dc(zs)-dc(zl))/(1+zs)
theta=23.2*np.pi/(180*3600)
lens_mass=c*c/(4*G)*Dl*Ds/Dls*theta**2/MSUN
z14=14.32
age=quad(lambda z:1/((1+z)*hubble_ratio(z)),z14,np.inf,epsrel=1e-9)[0]/H0/(365.25*24*3600*1e9)
print(dict(Dl_Gpc=Dl/(1e9*parsec),Ds_Gpc=Ds/(1e9*parsec),
 Dls_Gpc=Dls/(1e9*parsec),angle_arcsec=23.2,
 mass_solar=lens_mass,paper_mass_solar=7.7e13,
 lyman_alpha_observed_um=.1216*(1+z14),
 emitted_wavelength_at_7p7um=7.7/(1+z14),
 age_at_z14p32_Gyr=age))
assert 7e13 < lens_mass < 9e13
assert abs(.1216*(1+z14)-1.862912)<1e-10
