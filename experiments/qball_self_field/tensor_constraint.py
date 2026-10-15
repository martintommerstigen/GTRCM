"""Audit the full static vacuum constraint for an isotropic metric family.

The Einstein equations are an explicit comparison assumption, not GTRCM-GEN.
All radii are dimensionless; the weak clock potential is normalised to A=1.
"""
import json
from pathlib import Path
import numpy as np
from scipy.optimize import brentq


def fields(r,a,b):
    psi=1+a/r
    lapse=(1+b/r)/psi
    return lapse,2*np.log(psi)


def derivatives(fun,r,step):
    fm2,fm1,f0,fp1,fp2=[fun(r+j*step) for j in [-2,-1,0,1,2]]
    d1=(fm2-8*fm1+8*fp1-fp2)/(12*step)
    d2=(-fp2+16*fp1-30*f0+16*fm1-fm2)/(12*step*step)
    return f0,d1,d2


def residual(r,a,b,step):
    N,N1,N2=derivatives(lambda x:fields(x,a,b)[0],r,step)
    p,p1,p2=derivatives(lambda x:fields(x,a,b)[1],r,step)
    ric_rr=-2*p2-2*p1/r
    ric_t=-p2-3*p1/r-p1*p1
    hess_rr=N2-p1*N1
    hess_t=N1/r+p1*N1
    R3=np.exp(-2*p)*(-4*(p2+2*p1/r)-2*p1*p1)
    lapN=np.exp(-2*p)*(N2+(2/r+p1)*N1)
    return dict(R3=float(R3),lapN=float(lapN),
                Hrr=float(hess_rr-N*ric_rr),
                Ht=float(hess_t-N*ric_t))


def main():
    rows=[]
    for a in [-.5,0.,.25,.5,1.]:
        b=a-1 # A=a-b=1: same weak-field clock and slow-fall scale.
        r=5.
        res=residual(r,a,b,.003)
        res.update(a=a,b=b,gamma=2*a,radius=r,
            Hrr_exact=2*(a+b)/(r*(r+a)**2),
            Ht_exact=-(a+b)/(r*(r+a)**2))
        rows.append(res)
    # Use numerically differentiated tensor equation to select the free a.
    roots=[]
    for r in [3.,5.,10.]:
        for step in [.02,.01,.005]:
            a=brentq(lambda a:residual(r,a,a-1,step)['Hrr'],.25,.75,xtol=1e-10)
            roots.append(dict(radius=r,step=step,a=a,b=a-1,gamma=2*a))
    # Check the last turn's nonlinear q equation independently of finite-difference Ricci.
    clock=[]
    for r in [2.,3.,5.,10.]:
        u=1/r
        q=2*np.arctanh(u/2)
        q1=-1/(r*r*(1-u*u/4))
        lapq=(u/2)/(1-u*u/4)**2/r**4
        clock.append(dict(radius=r,q=float(q),lapq=float(lapq),
            nonlinear_rhs=float(np.tanh(q/2)*q1*q1)))
    result=dict(scalar_family=rows,numerical_tensor_roots=roots,clock_vacuum=clock)
    print(json.dumps(result,indent=2))
    Path(__file__).with_name('tensor_constraint_results.json').write_text(json.dumps(result,indent=2)+'\n')


if __name__=='__main__':
    main()
