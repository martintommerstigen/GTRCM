#!/usr/bin/env python3
"""Vanja: ten tests of generalized sine-Gordon kinks.
Chosen Lorentz-invariant (1+1) scalar REP, not physical GTRCM GEN.
Requires numpy and scipy.
"""
import json
import math
import numpy as np
from scipy.integrate import quad
from scipy.linalg import eigh_tridiagonal

def sech(x):
    return 1 / np.cosh(x)

def kink(x):
    return 4 * np.arctan(np.exp(x))

def U(x):
    return 2 * sech(x)**2

def phip(x):
    return 2 * sech(x)

def K(x, a):
    return 1 + a * U(x)

def V(x, a):
    return K(x, a) * U(x)

def mass_exact(a):
    return 8 + 32*a/3

def evaluate(a):
    energy = quad(lambda x: 0.5*K(x,a)*phip(x)**2 + V(x,a), -20, 20, epsabs=1e-12)[0]
    inertia = quad(lambda x: K(x,a)*phip(x)**2, -20, 20, epsabs=1e-12)[0]
    s1 = quad(U, -20, 20, epsabs=1e-12)[0]
    s2 = quad(lambda x: U(x)**2, -20, 20, epsabs=1e-12)[0]
    ell = 1.25
    spread_energy = (4+16*a/3)*(ell+1/ell)
    spread_inertia = (8+32*a/3)/ell
    return dict(a=a,mass=energy,inertia=inertia,analytic=mass_exact(a),
                scalar_source=s1,quadratic_source=s2,source_mass_ratio=s1/energy,
                off_shell_spread_energy=spread_energy,
                off_shell_translation_coefficient=spread_inertia)

def ode_residual(a):
    xs = np.linspace(-12,12,1701)
    f = kink(xs)
    fp = phip(xs)
    fpp = -2*sech(xs)*np.tanh(xs)
    return float(np.max(np.abs(-K(xs,a)*fpp
        - 0.5*a*np.sin(f)*fp**2 + (1+2*a*U(xs))*np.sin(f))))

def spectrum(a, L=18, dx=.035):
    n = int(round(2*L/dx))-1
    h = 2*L/(n+1)
    x = np.linspace(-L+h, L-h, n)
    f = kink(x)
    u = U(x)
    up = np.sin(f)
    upp = np.cos(f)
    kk = 1+a*u
    vp = (1+2*a*u)*up
    vpp = (1+2*a*u)*upp+2*a*up**2
    potential = vpp/kk - (a*up*vp)/(2*kk**2)
    return list(map(float,eigh_tridiagonal(
        2/h**2+potential,-np.ones(n-1)/h**2,
        select='i',select_range=(0,5),check_finite=False)[0]))

def boosted(a,v=.4):
    gamma = 1/math.sqrt(1-v*v)
    def density(x):
        y=gamma*x
        return .5*K(y,a)*gamma**2*(1+v*v)*phip(y)**2 + V(y,a)
    return quad(density,-20,20,epsabs=1e-10)[0],gamma*mass_exact(a)

def run():
    rows=[evaluate(a) for a in [-.4,0,.5,1]]
    tests=[]
    x=np.linspace(-12,12,1001)
    e=float(np.max(abs(.5*phip(x)**2-U(x))))
    tests.append(("01 local kink first integral",e<1e-12,e))
    q=(kink(18)-kink(-18))/(2*np.pi)
    tests.append(("02 topological charge",abs(q-1)<3e-8,float(q)))
    km={str(a):float(K(x,a).min()) for a in [-.4,0,.5,1]}
    tests.append(("03 positive kinetic metric",min(km.values())>0,km))
    residuals={str(a):ode_residual(a) for a in [-.4,0,.5,1]}
    tests.append(("04 Euler-Lagrange residual",max(residuals.values())<1e-12,residuals))
    errs={str(z['a']):abs(z['mass']-z['analytic']) for z in rows}
    tests.append(("05 analytic masses",max(errs.values())<1e-9,errs))
    inertias={str(z['a']):abs(z['inertia']-z['mass']) for z in rows}
    tests.append(("06 on-shell inertial coefficient",max(inertias.values())<1e-9,inertias))
    boosted_results={str(a):boosted(a) for a in [0,.5,1]}
    tests.append(("07 Lorentz boost energy",max(abs(e-g) for e,g in boosted_results.values())<1e-9,boosted_results))
    sources=[abs(z['scalar_source']-4)+abs(z['quadratic_source']-16/3) for z in rows]
    tests.append(("08 scalar-source integrals unchanged",max(sources)<1e-9,sources))
    offshell={str(z['a']):z['off_shell_spread_energy']-z['off_shell_translation_coefficient'] for z in rows}
    tests.append(("09 stretched profiles off-shell",min(offshell.values())>0,offshell))
    spectra={str(a):spectrum(a) for a in [-.4,0,.5,1]}
    tests.append(("10 distinct spectra and zero mode",
      all(abs(v[0])<1e-3 for v in spectra.values()) and abs(spectra['0'][1]-spectra['1'][1])>1e-3,spectra))
    result=dict(audits=tests,rows=rows,all_passed=all(t[1] for t in tests))
    print(json.dumps(result,indent=2,ensure_ascii=False))
    if not result["all_passed"]: raise SystemExit(1)
if __name__=="__main__": run()
