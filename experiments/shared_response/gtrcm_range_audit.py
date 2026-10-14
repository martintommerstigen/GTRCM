"""Range and effective-geometry audit of the shared-response model.
REP/conditional DER. NumPy/SciPy. No derived gravity or emergent 3D.
"""
import json
import numpy as np
from scipy.linalg import solve_banded

def radial(mu,n=4000,R=40.):
    # In assumed 3D spherical exterior: q=u/r, u''-mu^2*u=0.
    # u(0)=1 is imposed source normalization, not a generated source.
    h=R/n; r=np.arange(1,n)*h
    ab=np.zeros((3,n-1)); ab[0,1:]=-1/h**2
    ab[1]=2/h**2+mu**2; ab[2,:-1]=-1/h**2
    rhs=np.zeros(n-1); rhs[0]=1/h**2
    u=solve_banded((1,1),ab,rhs)
    exact=1-r/R if mu==0 else np.sinh(mu*(R-r))/np.sinh(mu*R)
    samples=[]
    for rr in [2.,4.,8.,16.]:
        idx=int(round(rr/h))-1
        # Infinite-domain normalized r^2*|dq/dr| for comparison.
        force_factor=np.exp(-mu*rr)*(1+mu*rr)
        samples.append({'r':rr,'u_numeric':float(u[idx]),
                        'infinite_domain_force_factor':float(force_factor)})
    return {'mu':mu,'max_u_error':float(np.max(abs(u-exact))),
            'samples':samples}

def main():
    beta=2.
    x=np.array([2.,4.,6.,8.])
    excess=beta/np.cosh(x)**4
    slopes=np.diff(np.log(excess))/np.diff(x)
    k=3.; n=1/np.sqrt(k); dilaton=np.sqrt(k)
    geometry={'original_A':k,'original_B':1.,
              'metric_only_A':1/n,'metric_only_B':n,
              'metric_plus_weight_A':dilaton/n,
              'metric_plus_weight_B':dilaton*n,
              'metric_only_AB':(1/n)*n,
              'original_AB':k}
    assert abs(geometry['metric_plus_weight_A']-k)<1e-12
    assert abs(geometry['metric_plus_weight_B']-1)<1e-12
    # One-dimensional gapless phase sector with variable stiffness.
    # Fixed zero boundary values and no source give exactly zero response.
    npoints=1000; xx=np.linspace(-10,10,npoints+2); dx=xx[1]-xx[0]
    stiffness=1+2*np.exp(-((xx[:-1]+xx[1:])/2)**2)
    phase_ab=np.zeros((3,npoints))
    phase_ab[0,1:]=-stiffness[1:-1]/dx**2
    phase_ab[1]=(stiffness[:-1]+stiffness[1:])/dx**2
    phase_ab[2,:-1]=-stiffness[1:-1]/dx**2
    phase=solve_banded((1,1),phase_ab,np.zeros(npoints))
    print(json.dumps({'source_free_phase_max':float(np.max(abs(phase))),
                     'kinetic_tail':{'x':x.tolist(),'K_minus_1':excess.tolist(),
                        'log_slopes':slopes.tolist(),'asymptotic_slope':-4},
                     'geometry':geometry,'radial_checks':[radial(mu) for mu in [0,.25,1.]],
                     'assumption':'radial check is a separate assumed 3D response operator, not the 1D kink promoted to gravity'},indent=2))

if __name__=='__main__': main()
