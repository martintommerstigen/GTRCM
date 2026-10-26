#!/usr/bin/env python3
"""Hedda, 2026-10-26. Independent cross-check of Iben's regime-interface.
Represents a CHOSEN static 1+1 classical field, not observed cosmic boundaries.
Integrates a purely right-outgoing Jost solution BACKWARD; distinct from
Iben's left incoming/outgoing forward basis propagation.
Requires numpy and scipy. Execute: python experiments/hedda/2026-10-26_cross_regime_doubleratio.py
"""
import json, math
import numpy as np
from scipy.integrate import solve_ivp

BETA=math.log(4)

def K(x,w):
    return np.exp(.5*BETA*(1+np.tanh(x/w)))

def scatter_outgoing(k,w):
    end=max(25.,24*w)
    ur=np.exp(1j*k*end)
    pr=1j*k*K(end,w)*ur
    def rhs(x,y):
        u,p=y
        kx=K(x,w)
        return [p/kx,-k*k*kx*u]
    s=solve_ivp(rhs,(end,-end),[ur,pr],rtol=1e-11,atol=1e-12,max_step=min(.024,w/10))
    if not s.success: raise RuntimeError(s.message)
    u,p=s.y[:,-1]
    KL,KR=K(-end,w),K(end,w)
    A=(u+p/(1j*k*KL))/(2*np.exp(-1j*k*end))
    B=(u-p/(1j*k*KL))/(2*np.exp(1j*k*end))
    r=B/A
    t=1/A
    R=float(abs(r)**2)
    T=float((KR/KL)*abs(t)**2)
    return {'k':float(k),'width':float(w),'R':R,'T':T,'unitarity_error':abs(R+T-1)}

def main():
    scans=[scatter_outgoing(k,w) for w in (.08,.5,math.sqrt(2),3.) for k in (.3,1.,3.)]
    max_err=max(s['unitarity_error'] for s in scans)
    sharp_R=((1.-4.)/(1.+4.))**2
    exact={s['k']:s for s in scans if s['width']==math.sqrt(2)}
    Q=exact[.3]['T']/exact[1.]['T']
    assert abs(sharp_R-.36)<1e-14
    assert abs(exact[1.]['R']-.0063540008924)<1e-7
    assert abs(exact[.3]['R']-.243724)<1e-5
    assert max_err<1e-7
    # Absolute cosmological redshift cancels in double-line centroid ratio.
    zgeom=14.18
    si,sj=.95,.93
    zi=(1+zgeom)/si-1
    zj=(1+zgeom)/sj-1
    D=(1+zi)/(1+zj)-1
    assert abs(D-(sj/si-1))<1e-14
    out={'status':'REP DER DEM, not a telescope measurement or ontology proof',
         'method':'backward outgoing Jost wave integration',
         'sharp_interface_R':sharp_R,'sharp_interface_T':1-sharp_R,
         'exact_kink_R_k03':exact[.3]['R'],'exact_kink_R_k1':exact[1.]['R'],
         'exact_kink_R_k3':exact[3.]['R'],
         'illustrative_double_flux_ratio_Q_k03_k1':Q,
         'illustrative_double_redshift_ratio_D':D,
         'max_unitarity_error':max_err,'all_12_cases':scans}
    print(json.dumps(out,indent=2))
if __name__=='__main__':main()
