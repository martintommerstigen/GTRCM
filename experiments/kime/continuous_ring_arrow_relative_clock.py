#!/usr/bin/env python3
"""Kime R42: continuous-path diffusion with uniform stationary distribution
yet directed irreversibility, and clock-invariant winding bias.

On a circle of circumference C, import the Itô SDE
dtheta = v dt + sqrt(2D) dW (mod C).
Stationary density p*=1/C (exact), stationary probability current J=v/C.
Under an assumed thermodynamic diffusive interpretation,
sigma = integral J²/(D p*) dtheta = v²/D.
Cycle-affinity A=v*C/D is dimensionless and invariant under
(v,D)->(c*v,c*D), c>0 (full clock-rate rescaling).
For lifted theta on [-C,C], first exit right before left from 0 solves
D p''+v p'=0 and p_right=1/(1+exp(-v*C/D)).
Analytic formula independently checked by finite-difference BVP
with Dirichlet conditions via scipy.linalg.solve_banded.
Brownian sample paths are almost surely CONTINUOUS but non-differentiable.
No primitive 'time arrow' derived from P0-P11.
"""
from math import pi, exp,isclose
from scipy.linalg import solve_banded
import numpy as np

def analytical(v,D,C):
    return 1/(1+exp(-v*C/D))

def numeric_fd(v,D,C,N):
    # grid k=-N...N, spacing h=C/N
    h=C/N
    left=D/h**2-v/(2*h)
    right=D/h**2+v/(2*h)
    assert left>0 and right>0
    count=2*N-1
    ab=np.zeros((3,count))
    ab[0,1:]=right
    ab[1,:]=-2*D/h**2
    ab[2,:-1]=left
    rhs=np.zeros(count)
    rhs[-1]=-right  # boundary p(+C)=1
    interior=solve_banded((1,1),ab,rhs)
    return float(interior[N-1])

def main():
    C=2*pi
    D=.6
    v=.15
    target=analytical(v,D,C)
    maxerrors=[]
    for N in (20,40,80,160,320):
        p=numeric_fd(v,D,C,N)
        err=abs(target-p)
        maxerrors.append(err)
        print('mesh half intervals',N,'p_hit+',f'{p:.12f}','analytic',f'{target:.12f}','error',f'{err:.4g}')
    assert all(maxerrors[i+1]<maxerrors[i] for i in range(len(maxerrors)-1))
    assert maxerrors[-1]<2e-6

    for c in (1,2,5):
        V,Diff=c*v,c*D
        bias=V*C/Diff
        p=analytical(V,Diff,C)
        J=V/C
        sigma=V*V/Diff
        assert isclose(bias,v*C/D,rel_tol=1e-13)
        assert isclose(p,target,rel_tol=1e-13)
        print('clock speed c=%g uniform stationary p=1/C; current=%0.12f, '
              'sigma=%0.12f, A=%0.12f, first-exit probability=%0.12f'%(
                  c,J,sigma,bias,p))
    assert isclose(analytical(-v,D,C),1-target,rel_tol=1e-13)
    print('PASS: continuous-path irreversible current without changing uniform density')
    print('PASS: dimensionless cycle-affinity and exit-ratio invariant under common speed rescaling')
    print('NEG: continuity does not require detailed balance, but is not a selection rule for v,D.')
    print('LIMIT: circle geometry, global diffusion coefficient, chosen SDE and comparison port ASSUMED.')
if __name__=='__main__':main()
