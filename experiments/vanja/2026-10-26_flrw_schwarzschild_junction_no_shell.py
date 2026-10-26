#!/usr/bin/env python3
"""Vanja 2026-10-26: restricted comoving FLRW–Schwarzschild no-shell junction audit.
Units G=c=1; already assumed Lorentz geometry/GR. NOT black-hole-universe no-go in general.
Exact known Darmois-Israel math with independent illustrative numerical checks.
"""
from math import sqrt, pi

def Ktheta_inside(R, chi, kcurv):
    return sqrt(1-kcurv*chi*chi)/R

def Ktheta_outside(R, M, Rdot):
    return sqrt(Rdot**2+1-2*M/R)/R

def velocity_squared_from_angular_match(R,M,chi,kcurv):
    return 2*M/R-kcurv*chi**2

def checks():
    tests=0
    # 1. Flat comoving sphere: for any finite positive R and M there is no Rdot=0
    for M in (.1,1.,5.):
        for R in (2.5,4.,10.,100.):
            chi=.8;kcurv=0.
            speed=sqrt(velocity_squared_from_angular_match(R,M,chi,kcurv))
            assert speed>0.
            assert abs(Ktheta_inside(R,chi,kcurv)-Ktheta_outside(R,M,speed))<1e-12
            tests+=2
    # 2. Closed positive-curvature example has a TURNING POINT, but not a bounce
    M=1.;kcurv=.25;chi=1.
    Rturn=2*M/(kcurv*chi*chi)
    assert abs(Rturn-8)<1e-14;tests+=1
    assert abs(velocity_squared_from_angular_match(Rturn,M,chi,kcurv))<1e-14;tests+=1
    assert abs(Ktheta_inside(Rturn,chi,kcurv)-Ktheta_outside(Rturn,M,0))<1e-12;tests+=1
    Raccel=-M/Rturn**2
    assert Raccel<0 and abs(Raccel+1/64)<1e-14;tests+=1
    # 3. Radiation has positive pressure at a comoving interface; GR matching to vacuum
    # without a surface layer requires T_nn^(-)=T_nn^(+), hence p=0, impossible rho>0.
    rho=.1;p=rho/3
    assert p>0 and p!=0;tests+=1
    # 4. In ordinary GR, the comoving interior Misner-Sharp mass scales a^-1 for radiation.
    chi=1.;rho0=.1
    ms=[(4*pi/3)*(rho0/a**4)*(a*chi)**3 for a in (1.,2.,4.,8.)]
    assert all(abs(a*mass/ms[0]-1)<1e-13 for a,mass in zip((1.,2.,4.,8.),ms))
    tests+=1
    # 5. For Vanja's ASSUMED flat modified-radiation bounce, H=0 at rho=rhoc>0.
    # Geometric Misner-Sharp mass H²R³/2=0, while matter content rho R³ is positive.
    # This does not imply general energy nonconservation in modified gravity.
    rhoc=.6;R=2.5
    H2=(8*pi/3)*rhoc*(1-rhoc/rhoc)
    Mgeom=H2*R**3/2
    Mmatter=4*pi/3*rhoc*R**3
    assert Mgeom==0 and Mmatter>0;tests+=1
    print("PASS",tests,"named algebraic/parametric checks")
    print({"flat_case_speed_M1_R4":sqrt(.5),
           "curved_turn_R":Rturn,
           "curved_turn_radial_acceleration":Raccel,
           "radiation_M_MS_a_1_2_4_8":ms,
           "flat_modified_bounce_geometric_MS_mass":Mgeom,
           "flat_modified_bounce_matter_mass":Mmatter})
    print("Limitations: classical comoving timelike no-shell Darmois junction to fixed positive-M Schwarzschild")
    print("Escapes: shell/stresses; flux/noncomoving boundary; dynamical exterior; altered metric geometry; modified gravitational junctions.")
if __name__=="__main__":checks()
