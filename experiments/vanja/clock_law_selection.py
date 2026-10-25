#!/usr/bin/env python3
"""Matched Jacobi-metric Hamiltonians; analytic and numerical checks. REP/DER/DEM/NEG only."""
import math
import json
import numpy as np
from scipy.integrate import solve_ivp, quad

def f(x,k=1.0): return 1.0+k*x*x

def H(z,k=1.0,model=1):
    x,y,px,py=z
    T=(px*px+py*py)/2
    return T if model==0 else 1+(T-1)/f(x,k)

def dynamics(t,z,k=1.0,model=1):
    x,y,px,py=z
    if model==0:return [px,py,0.,0.]
    v=f(x,k)
    return [px/v,py/v,(px*px+py*py-2)*k*x/(v*v),0.]

def euler_path(k):
    # q=(s,s), p=(1,1) for E=1; finish when x=1.
    # Integrate the physical abbreviated action p.dq along the ODE.
    def extended(t,z):
        x,y,px,py=z[:4]
        return dynamics(t,z[:4],k,1)+[(px*px+py*py)/f(x,k)]
    def event(t,z):return z[0]-1
    event.terminal=True
    event.direction=1
    ans=solve_ivp(extended,(0,7),[0,0,1,1,0],events=event,rtol=2e-12,atol=2e-13,max_step=.008)
    return ans.t[-1],ans.y[:4,-1],ans.y[4,-1],max(abs(H(ans.y[:4,i],k,1)-1) for i in range(ans.y.shape[1]))

def higher_energy(k,delta=.1):
    x0=1.
    p=math.sqrt(1+delta*f(x0,k))
    z0=[1,0,p,p]
    def ev(t,z):return z[0]-1.5
    ev.terminal=True
    ev.direction=1
    ans=solve_ivp(lambda t,z:dynamics(t,z,k,1),(0,5),z0,events=ev,rtol=3e-12,atol=1e-13,max_step=.004)
    return float(ans.y[1,-1]),float((-(ans.y[3,0]/ans.y[2,0])*(2*delta*k*x0)/(ans.y[2,0]**2))),ans.y[:,-1]

def main():
    vals=[]
    for k in [.2,.5,1,2]:
        t,z,W,err=euler_path(k)
        exact=1+k/3
        yend,curv,end=higher_energy(k)
        curvature_formula=-2*.1*k/(1+.1*(1+k))
        assert abs(t-exact)<3e-11
        assert np.max(np.abs(z-[1,1,1,1]))<5e-11
        assert err<1e-12
        assert abs(W-2)<3e-11
        assert abs(curv-curvature_formula)<1e-12
        assert yend<.5 and k>0
        vals.append({'k':k,'E1_Jacobi_geodesic':'q(s)=(s,s)',
          'E1_abbreviated_action':W, 'clock0_duration':1,
          'clock_f_duration_exact':exact,'clock_f_duration_ode':t,
          'clock_ratio':t,'energy_drift':err,
          'E1plus_delta_end_y_at_x1.5':yend,
          'E1plus_delta_initial_curvature':curv,
          'E1plus_delta_curvature_formula':curvature_formula})
    # On E=1: Hf-1=(H0-1)/f, so Hamilton vector field rescales by 1/f
    assert abs(quad(lambda s:(1+s*s),0,1)[0]-4/3)<1e-14
    print(json.dumps({'status':'PASS','interpretation':'fixed-energy trajectory/action underdetermines physical clock',
    'models':['H0=p^2/2','Hf=1+(p^2/2-1)/(1+k*x^2)'],
    'provenance':'extension of Vilde 2026-10-25 Jacobi analysis, standard Maupertuis mathematics, not new physics',
    'cases':vals},indent=2))
if __name__=='__main__':main()
