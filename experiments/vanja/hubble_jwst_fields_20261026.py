#!/usr/bin/env python3
"""Vanja 2026-10-26: HST/JWST same-field cosmic-age, Lyman-break and black-hole growth checks.
Numerical ages use a CHOSEN flat FLRW LCDM model, NOT a GTRCM generation of time.
Requires scipy. No telescope pixel/FITS data analyzed here: redshifts are from cited papers.
"""
import math
from scipy.integrate import quad

H0_km_s_Mpc=67.4
Omega_m=.315
Omega_r=9.2e-5
Omega_Lambda=1-Omega_m-Omega_r
Mpc_km=3.0856775814913673e19
sec_per_Gyr=365.25*86400*1e9
H0=H0_km_s_Mpc/Mpc_km

def age_Gyr(z):
    a=1/(1+z)
    integral=quad(lambda x:x/math.sqrt(Omega_r+Omega_m*x+Omega_Lambda*x**4),
                  0,a,epsabs=1e-11,epsrel=1e-11)[0]
    return integral/(H0*sec_per_Gyr)

# Spectroscopic source redshifts; see matching GitHub research note for evidence/provenance.
sources=[
 ("JADES-GS-z14-0 (JWST/ALMA)",14.1796),
 ("Abell 2744 z13.08 source",13.08),
 ("Abell 2744 UHZ1 HISTORICAL X-ray interpretation; z~10.3",10.3),
 ("Abell 2744 UHZ1 updated 2026 spectroscopic z=10.054; active BH not robust",10.054),
 ("Abell 2744 JD1 (JWST)",9.79),
 ("CEERS 1019 (JWST)",8.679),
 ("Abell 2744-QSO1 (JWST)",7.04)
]
def salpeter_time_myr(seed,target=1e8,fold_myr=45):
    return fold_myr*math.log(target/seed)

def main():
    print("Flat LCDM H0 67.4 km/s/Mpc Om 0.315 Or 9.2e-5; all ages MODEL-DEPENDENT")
    for name,z in sources:
        rest_Lya=0.121567 # micron
        lam=rest_Lya*(1+z)
        print(name, "z",z,"age_Myr",round(1000*age_Gyr(z),3),
              "observed_Lyman_alpha_break_micron",round(lam,4))
    assert abs(1000*age_Gyr(14.1796)-289.57)<.15
    assert abs(.121567*(1+14.1796)-1.8453384332)<1e-9
    assert abs(1000*age_Gyr(10.3)-451.46)<.15
    assert abs(1000*age_Gyr(10.054)-466.65)<.15
    for seed in [100,1e4,1e5,1e6]:
        print("BH mass seed",seed,"target",1e8,
              "Eddington_assumed_45Myr_fold_growth_myr",round(salpeter_time_myr(seed),3))
    assert salpeter_time_myr(100)>1000*age_Gyr(10.054)
    print("UHZ1 UPDATE 2026: no secure massive luminous AGN; do not treat prior growth exercise as established source mass.")
    print("PASS: observational epochs and conditional growth arithmetic")
    print("WARNING: fixed continuous Eddington growth is one model, NOT a disproof of light seeds with other accretion histories.")
if __name__=="__main__":main()
