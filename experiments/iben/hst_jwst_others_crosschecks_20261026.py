#!/usr/bin/env python3
"""Iben 2026-10-26: checks redshift ratios and conditional BH-growth
numbers in companion source audit. NO FITS analysis. Requires scipy.
Run python experiments/iben/hst_jwst_others_crosschecks_20261026.py
"""
import math
from scipy.integrate import quad
from scipy.constants import c, parsec

OM, OR = 0.315, 9.2e-5
OL = 1 - OM - OR
H0 = 67.4 * 1000 / (1e6 * parsec)
MYR = 365.25 * 86400 * 1e6

def age_myr(z):
    a = 1 / (1 + z)
    q = quad(lambda x: x / math.sqrt(OR + OM*x + OL*x**4),
             0, a, epsrel=1e-11)[0]
    return q / H0 / MYR

z_c, err_c = 14.178, 0.013
z_o, err_o = 14.1793, 0.0007
delta = (z_c-z_o)/(1+z_o)
sigma = math.hypot(err_c,err_o)/(1+z_o)
print("C/O fractional delta", delta, "sigma", sigma,
      "zscore", delta/sigma, "velocity km/s",delta*c/1000)
print("NOTE: C/O different source zones; not a precise alpha limit")

print("ages", {z:age_myr(z) for z in [30,20,14.1793,10.054,7.04]})
for z_obs, m_obs, evidence_status in [
    (10.054, 1e8, "UHZ1 hypothetical: contested inferred BH mass"),
    (7.04, 5e7, "QSO1 rotation-derived BH mass (modeled)")]:
    delta_t=age_myr(z_obs)-age_myr(20)
    for f in [1,.7]:
        seed_min=m_obs*math.exp(-f*delta_t/45)
        print(evidence_status,"z_obs",z_obs, "duty",f,
              "available_myr",delta_t,"seed_min_Msun",seed_min)
    assert delta_t>0

assert abs(delta-(-8.564294796194466e-5))<1e-12
assert abs(age_myr(14.1793)-289.5798500851121)<.02
assert abs(age_myr(10.054)-466.6501444428315)<.02
assert abs(age_myr(7.04)-752.8667952613547)<.02

# Pure factorization invariance: observation P/s is unchanged by positive h.
P=15.1793
s=[1.0,1.0001,0.99993]
h=3.14159
a=[P/x for x in s]
b=[(h*P)/(h*x) for x in s]
assert max(abs(x-y) for x,y in zip(a,b))<1e-12
print("PASS: conditional arithmetic and common-rescaling ambiguity")
