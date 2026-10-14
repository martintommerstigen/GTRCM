#!/usr/bin/env python3
"""Teresa, 2026-10-14: four count operations, history and probe backreaction.
REP/DER/DEM/NEG, not GEN. Python 3 with numpy+scipy.
n is a CHOSEN effective count of internal stages, NOT fundamental quantization.
"""
import math
import numpy as np
from scipy.linalg import solve

def mean_clock(n, nu, gamma=0):
    """Time to n sequential rate-nu steps; rate-gamma invasive reset to stage 0."""
    if gamma == 0: return n / nu
    return math.expm1(n * math.log1p(gamma/nu)) / gamma

def generator(n, nu, p, gamma=0):
    Q = np.zeros((n,n))
    for i in range(n):
        Q[i,i] -= nu+gamma
        if i == n-1:
            Q[i,0] += nu*(1-p)
        else:
            Q[i,i+1] += nu
        Q[i,0] += gamma
    assert np.allclose(Q.sum(axis=1)[:-1],0,atol=1e-12)
    assert np.isclose(Q.sum(axis=1)[-1],-nu*p,atol=1e-12)
    return Q

def case(name,n,nu,p,gamma=0,r=1):
    tc=mean_clock(n,nu,gamma)
    te=tc/p
    Q=generator(n,nu,p,gamma)
    ones=np.ones(n)
    m=solve(-Q,ones)
    m2=solve(-Q,2*m)
    cv2=(m2[0]-m[0]**2)/m[0]**2
    assert math.isclose(m[0],te,rel_tol=5e-11)
    if gamma==0:
        assert math.isclose(cv2,1-p+p/n,rel_tol=5e-10)
        assert math.isclose(m[0]-m[-1],(n-1)/nu,rel_tol=5e-10)
    return dict(name=name,n=n,nu=nu,p=p,gamma=gamma,
                I_R=nu/r,C_R=1/(r*tc),E_R=p/(r*tc),
                I_E=nu*tc/p,t_clock=tc,t_escape=te,
                CV2_escape=cv2,
                residual_clock_phase0=float(m[0]),
                residual_clock_last_phase=float(m[-1]))

def main():
    specs=[
      ('loose',1,1.,1.),
      ('dense_A',20,5.,.2),
      ('dense_B',4,1.,.2),
      ('dense_C',20,1.,1.),
      ('dense_D',20,5.,1.)]
    print('name    gamma    I/R    C/R    E/R    I/E   dwell    CV2')
    cases=[]
    for name,n,nu,p in specs:
        for gamma in (0,.1,.5):
            c=case(name,n,nu,p,gamma)
            cases.append(c)
            print(f"{name:8s}{gamma:4.1f}{c['I_R']:8.2f}{c['C_R']:8.4f}"
                  f"{c['E_R']:8.4f}{c['I_E']:9.2f}"
                  f"{c['t_escape']:9.4f}{c['CV2_escape']:9.5f}")
    a,b,c,d=[next(x for x in cases if x['name']==z and x['gamma']==0)
               for z in ('dense_A','dense_B','dense_C','dense_D')]
    assert a['C_R']==b['C_R']==d['C_R']
    assert a['E_R']==b['E_R']==c['E_R']
    assert a['I_R']==d['I_R'] != b['I_R']==c['I_R']
    assert a['CV2_escape'] != b['CV2_escape']
    print('A and B equal mean clocks and exits, but micro rates:',a['I_R'],b['I_R'])
    print('A and B exit-time CV²:',a['CV2_escape'],b['CV2_escape'])
    print('A phases 0 vs n-1 mean escape:',a['residual_clock_phase0'],a['residual_clock_last_phase'])
    print('unbiased two-site occupancy with dwell 20 vs 1:',20/21)
    print('No drift or acceleration follows from unbiased +/- exit directions.')
    return cases

if __name__=='__main__':
    main()
