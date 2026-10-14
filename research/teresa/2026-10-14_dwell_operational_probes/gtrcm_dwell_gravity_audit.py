#!/usr/bin/env python3
"""GTRCM research audit: dwell-induced clustering, clock escape, and 1PN comparisons.

All mathematical structures below are explicitly CHOSEN REPRESENTATIONS, not
claims of derivation of gravitational physics from GTRCM's ontology.
Requires numpy/scipy. Run: python gtrcm_dwell_gravity_audit.py
"""
import math
import numpy as np
from scipy.integrate import solve_ivp, quad
from scipy.special import lambertw

G = 6.67430e-11
C = 299_792_458.0
M_SUN = 1.98847e30


def growth(p, a=2., rho0=1., ell=1., D=1.):
    return D*math.exp(-a*rho0)*p*p*(a*rho0*math.exp(-ell*ell*p*p/2)-1)


def linear_instability(a=2., rho0=1., ell=1., D=1.):
    ar = a*rho0
    if ar <= 1:
        return None
    x = 1. - lambertw(math.e/ar).real
    p_star = math.sqrt(2*x)/ell
    p_cut = math.sqrt(2*math.log(ar))/ell
    return p_star, 2*math.pi/p_star, p_cut, growth(p_star,a,rho0,ell,D)


def simulate_clustering(a=2., ell=1., L=64., cells=256, mode=8):
    dx = L/cells
    x = np.arange(cells)*dx
    k = 2*np.pi*np.fft.fftfreq(cells,d=dx)
    khat = np.exp(-.5*(ell*k)**2)
    p = 2*np.pi*mode/L
    ini = 1.+.001*np.cos(p*x)
    def rhs(t, rho):
        bar = np.fft.ifft(np.fft.fft(rho)*khat).real
        flux = rho*np.exp(-a*bar)
        return (np.roll(flux,1)+np.roll(flux,-1)-2*flux)/(dx*dx)
    t_eval = [0, 20, 40, 60, 80, 100, 120]
    sol=solve_ivp(rhs, (0, 120), ini, method='DOP853', t_eval=t_eval,
                  rtol=1e-9, atol=1e-11, max_step=0.5)
    assert sol.success
    print('\nNONLOCAL CLUSTERING INTEGRATION')
    print('t       amplitude       total activity')
    for j,t in enumerate(sol.t):
        rho=sol.y[:,j]
        amp=2*np.abs(np.fft.fft(rho-1)[mode])/cells
        print(f'{t:3.0f}     {amp: .10f}    {np.sum(rho)*dx:.12f}')
    print('linear predicted growth at seeded mode:',growth(p,a,1,ell))


def lapse(r, source_mass, model):
    u=G*source_mass/(r*C*C)
    if model=='exponential': return math.exp(-u)
    if model=='additive': return 1/(1+u)
    if model=='Schwarzschild_GR': return math.sqrt(1-2*u)
    raise ValueError(model)


def escape_vs_clocks():
    objects=[('Earth',5.9722e24,6371000.),('Sun',M_SUN,695700000.),
             ('1.4 M_sun, 12 km',1.4*M_SUN,12000.)]
    print('\nESCAPE FROM CLOCK LAPSE (static energy conservation ASSUMED)')
    print('Object, model, compactness GM/(rc^2), lapse, z, escape speed/c')
    for obj,M,R in objects:
        u=G*M/(R*C*C)
        for model in ('exponential','additive','Schwarzschild_GR'):
            alpha=lapse(R,M,model)
            print(obj, model, f'{u:.10g}', f'{alpha:.10g}',
                  f'{1/alpha-1:.10g}', f'{math.sqrt(1-alpha*alpha):.10g}')


def orbit_precession(model='exponential', rp=800., ra=1200.):
    """Numerical geodesic in ds^2=-k^-2 dt^2+k^2(dr^2+r^2 dOmega^2)
    with geometric source length GM/c^2=1 and c=1. Not GR metric.
    """
    def kk(r):
        u=1/r
        return math.exp(u) if model=='exponential' else 1+u
    def f(r): return 1/kk(r)**2
    def g(r): return 1/(kk(r)**4*r*r)
    L2=(f(ra)-f(rp))/(g(rp)-g(ra))
    E2=f(rp)+L2*g(rp)
    def integrand(theta):
        ss=math.sin(theta)
        cc=math.cos(theta)
        r=rp+(ra-rp)*ss*ss
        dr=2*(ra-rp)*ss*cc
        denom=max(E2-f(r)-L2*g(r),1e-300)
        return math.sqrt(L2)*dr/(kk(r)**2*r*r*math.sqrt(denom))
    ep=1e-5
    radial_angle=2*quad(integrand, ep, math.pi/2-ep,
                        epsabs=1e-10,epsrel=1e-10,limit=300)[0]
    radial_angle+=2*ep*(integrand(ep)+integrand(math.pi/2-ep))
    return radial_angle-2*math.pi


def ppn_comparison():
    # Coordinates for the candidate metrics are isotropic; u=GM/(r c^2).
    print('\nCHOSEN WEAK-FIELD METRICS: metric = -k^-2 dt^2 + k^2 dX^2')
    print('Model       PPN beta   PPN gamma  light/GR   Mercury advance (arcsec/cy)')
    am=57.909e9
    em=.20563
    period_days=87.969
    GR_arcsec=6*math.pi*G*M_SUN/(am*(1-em**2)*C**2)*180/math.pi*3600*(36525/period_days)
    for m,beta,gamma in [('exponential',1.,1.),('additive',1.5,1.)]:
        orbit_ratio=(2+2*gamma-beta)/3
        print(f'{m:13s} {beta:8.3f} {gamma:9.3f} {(1+gamma)/2:9.3f} {GR_arcsec*orbit_ratio:14.6f}')
    print('GR 1PN:     beta=1 gamma=1, Mercury=',GR_arcsec)
    # Independent direct geodesic integration at a=1000, eccentricity=.2
    expected_gr=6*math.pi/(1000*(1-.2**2))
    print('Direct geodesic check, source length=1, a=1000, e=0.2:')
    for model in ('exponential','additive'):
        shift=orbit_precession(model)
        print(model, 'precession(rad/orbit)', shift,
              'ratio vs GR leading-order',shift/expected_gr)


if __name__=='__main__':
    print('ONE SELECTED DYNAMICS, NOT A DERIVATION FROM RELATIONING')
    print('A=2: p_star, preferred wavelength, p_cut, maximum growth:')
    print(linear_instability())
    for p in (0.2,.4,.6,.79362845,1.,1.17741002,1.4,1.6,2.):
        print('p=',p,'growth=',growth(p))
    simulate_clustering()
    escape_vs_clocks()
    ppn_comparison()
