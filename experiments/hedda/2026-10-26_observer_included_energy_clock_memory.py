#!/usr/bin/env python3
"""GTRCM-R observer and clock in a single chosen Hamiltonian constraint.
Independent exact ODE/energy/memory-kernel checks. REP/DER/DEM; NOT physics GEN.
Dependencies: numpy, scipy.
"""
import json
from math import sqrt, sin
import numpy as np
from scipy.integrate import solve_ivp,quad
r3=sqrt(3);r5=sqrt(5)
wh=sqrt((3+r5)/2);wl=sqrt((3-r5)/2)
ah=(1+1/r5)/2;al=(1-1/r5)/2
def exact(t):
    x=1/3+.5*np.cos(t)+np.cos(r3*t)/6
    m=1/3-np.cos(r3*t)/3
    c=1/3-.5*np.cos(t)+np.cos(r3*t)/6
    px=-.5*np.sin(t)-r3*np.sin(r3*t)/6
    pm=r3*np.sin(r3*t)/3
    pc=.5*np.sin(t)-r3*np.sin(r3*t)/6
    return np.array([x,m,c,px,pm,pc])
def rhs(lam,y,variable=False):
    x,m,c,px,pm,pc=y
    N=1+.3*sin(lam) if variable else 1.
    return N*np.array([px,pm,pc,m-x,x-2*m+c,m-c])
def energy(y):
    x,m,c,px,pm,pc=y
    return .5*(px*px+pm*pm+pc*pc+(x-m)**2+(m-c)**2)
def memory(t):
    return ah*np.sin(wh*t)/wh+al*np.sin(wl*t)/wl
y0=np.array([1.,0.,0.,0.,0.,0.])
normal=solve_ivp(rhs,(0,2.5),y0,rtol=2e-12,atol=2e-13,max_step=.005)
rescale=solve_ivp(lambda t,y:rhs(t,y,True),(0,2.5),y0,rtol=2e-12,atol=2e-13,max_step=.005)
assert normal.success and rescale.success
Eerr=max(abs(energy(y)-.5) for y in normal.y.T)
Perr=max(abs(sum(y[3:])) for y in normal.y.T)
Aerr=max(np.max(abs(y-exact(t))) for t,y in zip(normal.t,normal.y.T))
Gerr=max(np.max(abs(y-exact(t+.3*(1-np.cos(t))))) for t,y in zip(rescale.t,rescale.y.T))
Merr=max(abs(quad(lambda s:memory(t-s)*exact(s)[0],0,t,epsabs=1e-12)[0]-exact(t)[1]) for t in (.25,.5,1.,2.))
assert max(Eerr,Perr,Aerr,Gerr,Merr)<1e-9
L=np.array([[1,-1,0],[-1,2,-1],[0,-1,1]],dtype=int)
assert np.allclose(np.linalg.eigvalsh(L),np.array([0.,1.,3.]),atol=1e-14)
assert int(L[2,0])==0 and int((L@L)[2,0])==1
out={'status':'REP/DER/DEM, not fundamental physical GEN',
     'energy_error':Eerr,'total_momentum_error':Perr,
     'analytic_ode_error':Aerr,'reparametrization_error':Gerr,
     'memory_kernel_error':Merr,
     'graph_response_first_order':['X:0','M:2','C:4'],
     'spectral_eigenvalues':[0,1,3]}
print(json.dumps(out,indent=2))
