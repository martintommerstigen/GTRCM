#!/usr/bin/env python3
"""Vanja 2026-10-26: one Lorentz-scalar action, two vacuum mass spectra, exact kink,
scattering and nonlinear wall recoil. REP/DER/DEM, NOT GTRCM GEN or cosmology.
Run python experiments/vanja/2026-10-26_common_action_dynamic_kink.py
Requires numpy scipy. Spatial boundaries fixed and unvisited by waves in tested window.
"""
import json
from math import pi, sqrt, sinh
import numpy as np
from scipy.integrate import quad, solve_ivp
G=.4
D=sqrt(2.)

def reflection_formula(w):
    if w*w<=1-G:raise ValueError("Incident channel not open")
    if w*w<1+G:return 1.
    kl=sqrt(w*w-1+G);kr=sqrt(w*w-1-G)
    return (sinh(pi*D*(kl-kr)/2)/sinh(pi*D*(kl+kr)/2))**2

def independent_scattering(w,L=23):
    kl=sqrt(w*w-1+G);diff=w*w-1-G
    def ode(x,y):return [y[1],(1+G*np.tanh(x/D)-w*w)*y[0]]
    if diff<=0:
        kappa=sqrt(-diff);y0=[1+0j,-kappa+0j]
    else:
        kr=sqrt(diff);y0=[np.exp(1j*kr*L),1j*kr*np.exp(1j*kr*L)]
    sol=solve_ivp(ode,(L,-L),y0,rtol=4e-11,atol=5e-12,max_step=.035)
    assert sol.success
    y,yp=sol.y[:,-1]
    ain=(y+yp/(1j*kl))/(2*np.exp(-1j*kl*L))
    bref=(y-yp/(1j*kl))/(2*np.exp(1j*kl*L))
    R=abs(bref/ain)**2
    T=(sqrt(diff)/kl)/abs(ain)**2 if diff>0 else 0.
    assert abs(R+T-1)<3e-8
    assert abs(R-reflection_formula(w))<3e-8
    return {'omega':w,'R':R,'T':T,'analytic_R':reflection_formula(w)}

def nonlinear_recoil(dx=.125,dt=.025,tmax=110.,amplitude=.08):
    extent=80.
    x=np.linspace(-extent,extent,int(round(2*extent/dx))+1)
    dx=float(x[1]-x[0])
    phi=np.tanh(x/D)
    pt=np.zeros_like(x)
    omega=sqrt(.65**2+1-G)
    env=amplitude*np.exp(-.5*((x+37.)/10.)**2)
    chi=env*np.cos(.65*(x+37.))
    ct=env*omega*np.sin(.65*(x+37.))
    chi[0]=chi[-1]=ct[0]=ct[-1]=0.
    def spatial(q):
        z=np.empty_like(q)
        z[1:-1]=(q[2:]-q[:-2])/(2*dx)
        z[0]=(q[1]-q[0])/dx
        z[-1]=(q[-1]-q[-2])/dx
        return z
    def accel(p,c):
        a=np.zeros_like(p);b=np.zeros_like(c)
        a[1:-1]=(p[2:]-2*p[1:-1]+p[:-2])/dx**2-p[1:-1]*(p[1:-1]**2-1)-.5*G*c[1:-1]**2
        b[1:-1]=(c[2:]-2*c[1:-1]+c[:-2])/dx**2-(1+G*p[1:-1])*c[1:-1]-c[1:-1]**3
        return a,b
    def observe(p,c,u,v):
        px=spatial(p);cx=spatial(c)
        Ephi=np.trapezoid(.5*(u*u+px*px)+.25*(p*p-1)**2,x)
        Echi=np.trapezoid(.5*(v*v+cx*cx)+.5*(1+G*p)*c*c+.25*c**4,x)
        Pphi=-np.trapezoid(u*px,x);Pchi=-np.trapezoid(v*cx,x)
        crossings=np.where((p[:-1]<0)&(p[1:]>=0))[0]
        assert len(crossings)==1
        i=crossings[0]
        center=x[i]-p[i]*dx/(p[i+1]-p[i])
        return np.array([Ephi,Echi,Pphi,Pchi,center])
    first=observe(phi,chi,pt,ct)
    ap,ac=accel(phi,chi)
    errE=errP=0.
    steps=int(round(tmax/dt))
    for n in range(steps):
        halfp=pt+.5*dt*ap
        halfc=ct+.5*dt*ac
        phi+=dt*halfp;chi+=dt*halfc
        phi[0]=-1.;phi[-1]=1.;chi[0]=chi[-1]=0.
        ap,ac=accel(phi,chi)
        pt=halfp+.5*dt*ap;ct=halfc+.5*dt*ac
        pt[0]=pt[-1]=ct[0]=ct[-1]=0.
        if n%400==0 or n==steps-1:
            last=observe(phi,chi,pt,ct)
            errE=max(errE,abs((last[0]+last[1]-first[0]-first[1])/(first[0]+first[1])))
            errP=max(errP,abs(last[2]+last[3]-first[2]-first[3]))
    last=observe(phi,chi,pt,ct)
    assert errE<8e-5 and errP<2.5e-4
    assert last[2]>.05 and last[3]<0 and last[4]>1
    names=('Ephi','Echi','Pphi','Pchi','wall_center')
    return {'dx':dx,'dt':dt,'model_time':tmax,'initial':dict(zip(names,map(float,first))),
            'final':dict(zip(names,map(float,last))),
            'max_relative_total_energy_drift':errE,'max_absolute_total_momentum_drift':errP}

def main():
    sigma=2*sqrt(2)/3
    integral=quad(lambda z:.5/np.cosh(z/D)**4,-20,20,epsabs=1e-12)[0]
    assert abs(sigma-integral)<1e-12
    rows=[independent_scattering(w) for w in [.95,1.1,1.19,1.3,1.5,2.]]
    refined=[nonlinear_recoil(dx,dt) for dx,dt in [(.25,.05),(.125,.025),(.0625,.0125)]]
    a,b=refined[1]['final'],refined[2]['final']
    assert abs(a['wall_center']-b['wall_center'])<.02
    assert abs(a['Pphi']-b['Pphi'])<.001
    print(json.dumps({'status':'PASS',
      'two_vacua_chi_mass_squared':[1-G,1+G],
      'phi_mass_squared_both':2,
      'static_kink_tension_exact':sigma,'kink_tension_independent_integral':integral,
      'scattering':rows,'nonlinear_recoil':refined,
      'assumption_limits':[
        'Minkowski 1+1 dimensions, two fields, canonical Lorentz Lagrangian are imported.',
        'The exact kink is a solution at chi=0; frequency-domain scattering linearized.',
        'Finite-amplitude recoil integrated for the complete coupled field equations.',
        'Different effective spectra and a responsive wall are not separate universes.',
        'A low-energy reflecting wall is NOT a one-way causal/event horizon.',
        'No physical gravitational, QCD, Born, Einstein or black-hole genesis law derived.'
      ]},indent=2))
if __name__=='__main__':main()
