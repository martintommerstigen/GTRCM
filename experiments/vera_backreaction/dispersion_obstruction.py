"""Conditional single-scalar locality/conservation/response audit. NumPy."""
import json
import numpy as np

def main():
    rows=[]
    for n in (32,64,128,256,512):
        k=2*np.pi/n
        lam=4*np.sin(k/2)**2
        rows.append(dict(N=n,k=k,lambda_1=lam,
            conserved_unscreened_speed=lam/k,
            conserved_screened_speed=np.sqrt(lam*(1+lam))/k,
            projected_unscreened_speed=np.sqrt(lam)/k,
            crossover_speed=lam/np.sqrt(.01+lam)/k))
    n=32
    L=2*np.eye(n)-np.roll(np.eye(n),1,axis=0)-np.roll(np.eye(n),-1,axis=0)
    Pi=np.eye(n)-np.ones((n,n))/n
    assert np.max(abs(Pi@L-L))<1e-13
    assert np.max(abs(Pi@np.ones(n)))<1e-13
    # Exact wave dynamics with projected kinetic term, but all-to-all coupling.
    assert abs(Pi[0,n//2]+1/n)<1e-15
    # Screening length for (I+L)^-1 on infinite chain.
    ell=1/np.arccosh(1.5)
    # A finite-range polynomial f(L) with f(0)=0 retains quadratic-or-slower dispersion.
    polynomials=[]
    for power in (1,2,3):
        ns=np.array([512.,1024.])
        ks=2*np.pi/ns
        ls=4*np.sin(ks/2)**2
        omega=ls**((power+1)/2)
        z=np.log(omega[0]/omega[1])/np.log(ks[0]/ks[1])
        assert abs(z-(power+1))<1e-4
        polynomials.append(dict(kinetic_power=power,measured_exponent=float(z),expected=power+1))
    print(json.dumps(dict(rows=rows,screening_length=ell,
        projector_remote_entry=float(Pi[0,n//2]),polynomial_checks=polynomials,
        assumptions='homogeneous fixed graph, canonical one-scalar quadratic H, kinetic f(L), finite-degree size-independent polynomial, conserved q sum, static Hessian kappa L'),indent=2))

if __name__=='__main__': main()
