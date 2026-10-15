#!/usr/bin/env python3
"""GTRCM conditional process-wave test, 2026-10-14.
No claim of ontological GEN or new physics. Standard library only.
"""
from math import sqrt, sin, pi, exp, log
G=6.67430e-11
c_phys=299792458.
M_sun=1.98847e30
R_sun=6.957e8

def dispersion(k,p,omega_star=.7,c=1.):
    return sqrt(omega_star**2/k**2 + c*c*p*p/k**4)

def discrete_dispersion(k,p,h=.05,omega_star=.7,c=1.):
    return sqrt(omega_star**2/k**2 + 4*c*c*sin(p*h/2)**2/(h*h*k**4))

for k in (1.,1.1,2.,4.):
    w=dispersion(k,.3)
    wd=discrete_dispersion(k,.3)
    assert abs(wd/w-1)<2e-6
    assert abs(dispersion(k,0.)-.7/k)<1e-14
    assert abs((1/k**2)*k/(1/k)-1)<1e-14
    print(f'k={k:g}, rest cycle rate={1/k:.9f}, signal speed={1/k**2:.9f}, '
          f'omega_cont={w:.9f}, omega_lattice={wd:.9f}')

# From a common dispersion H^2=omega_*^2/k^2+c^2 p^2/k^4,
# at p=0, x_ddot = c^2 k_x/k^5 independent of omega_*.
k=1.1;dkdx=.02
for omega_star in (.4,.7,1.5):
    dHdp2=1/(omega_star*k**3)  # d²H/dp² at p=0 with c=1
    dHdx=-omega_star*dkdx/k**2
    accel=-dHdp2*dHdx
    assert abs(accel-dkdx/k**5)<1e-14
    print('omega_star',omega_star,'rest acceleration',accel)

A=G*M_sun/c_phys**2
bend=4*A/R_sun*180*3600/pi
R4=-2*exp(-2*A/R_sun)*A*A/R_sun**4
assert abs(bend-1.7512432813682446)<1e-10
assert R4<0 and R4!=0
print('solar leading bending (arcsec)',bend)
print('vacuum scalar curvature R at solar surface (1/m^2)',R4)

# A positive arbitrary multiplier f(k) leaves rest frequency and ray speed unchanged,
# but changes geometric-optics wave amplitude by f^-1/2.
for s in (0,2,-2):
    amp_ratio=2**(-(s+2)/2) # k: 1 -> 2
    print(f'f(k)=k^{s}: wave amplitude ratio k=2/k=1 -> {amp_ratio:.6f}')

# Dynamic k: u_tt+4(k_t/k)u_t+omega_star^2/k^2 u=0,
# with v=k^2 u, v_tt + omega_eff^2 v=0,
# omega_eff^2=omega_star^2/k^2-2 k_tt/k-2(k_t/k)^2.
for omega_drive in (1.,3.):
    epsilon=.1
    k=.9; k_t=0.;k_tt=epsilon*omega_drive**2
    omega_eff2=1/k**2-2*k_tt/k-2*(k_t/k)**2
    print(f'k(t)=1+0.1 sin({omega_drive}t), at minimum k=0.9: '
          f'omega_eff^2={omega_eff2:.9f}')
    assert (omega_eff2<0)==(omega_drive==3.)
print('PASS — all conditional consistency and negative checks')