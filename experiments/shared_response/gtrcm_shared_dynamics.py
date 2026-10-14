"""One-field audit: inertia, internal oscillation and transmission shift.
REP/DER/DEM, not generated gravity. Python, NumPy, SciPy.
Field equation: phi_tt=phi_xx-lam*phi*(phi**2-v**2).
Units, canonical kinetic term and 1D geometry are assumed.
"""
import json
import numpy as np
from scipy.integrate import quad, solve_ivp
from scipy.linalg import eigh_tridiagonal

def mass_from_boost(a,v,speed):
    lam=2*a*a/(v*v)
    lorentz=1/np.sqrt(1-speed*speed)
    def density(x):
        phi=v*np.tanh(a*lorentz*x)
        dx=v*a*lorentz/np.cosh(a*lorentz*x)**2
        dt=-speed*dx
        return .5*(dt*dt+dx*dx)+lam/4*(phi*phi-v*v)**2
    return quad(density,-20/a,20/a,epsabs=1e-11,epsrel=1e-11)[0]

def modes(a,n,beta=0.):
    x=np.linspace(-15/a,15/a,n+2)[1:-1]
    dx=30/a/(n+1)
    potential=4*a*a-6*a*a/np.cosh(a*x)**2
    kinetic=1+beta/np.cosh(a*x)**4
    eig=eigh_tridiagonal((2/dx**2+potential)/kinetic,
                        -np.ones(n-1)/dx**2/np.sqrt(kinetic[:-1]*kinetic[1:]),
                        select='i',select_range=(0,2))[0]
    return eig

def transmission(a,k,tol=2e-10,beta=0.):
    extent=18/a
    def rhs(x,y):
        return [y[1],-(k*k+6*a*a/np.cosh(a*x)**2
                       +(k*k+4*a*a)*beta/np.cosh(a*x)**4)*y[0]]
    out=np.exp(1j*k*extent)
    sol=solve_ivp(rhs,(extent,-extent),[out,1j*k*out],
                  method='DOP853',rtol=tol,atol=tol/100)
    assert sol.success
    psi,derivative=sol.y[:,-1]
    incoming=(psi+derivative/(1j*k))/(2*np.exp(-1j*k*extent))
    reflected=(psi-derivative/(1j*k))/(2*np.exp(1j*k*extent))
    return 1/incoming,reflected/incoming

def scattering(a,k):
    t,r=transmission(a,k)
    dk=1e-4*a
    tp,_=transmission(a,k+dk); tm,_=transmission(a,k-dk)
    phase_derivative=np.angle(tp/tm)/(2*dk)
    omega=np.sqrt(k*k+4*a*a)
    delay=phase_derivative*omega/k
    exact=(-2*a/(k*k+a*a)-4*a/(k*k+4*a*a))*omega/k
    return {'k_over_a':k/a,'transmission_probability':float(abs(t)**2),
            'reflection_probability':float(abs(r)**2),
            'shift_in_vacuum_reference_cycles':float(delay*2*a/(2*np.pi)),
            'shift_exact_reference_cycles':float(exact*2*a/(2*np.pi)),
            'shift_error_parameter_units':float(abs(delay-exact))}

def weighted_case(beta,n=1600,dk=1e-4,tol=2e-10,k=1.):
    a=v=1.
    integrand=lambda x:(1+beta/np.cosh(x)**4)/np.cosh(x)**4
    inertia=quad(integrand,-20,20,epsabs=1e-11,epsrel=1e-11)[0]
    eig=modes(a,n,beta)
    t,r=transmission(a,k,tol,beta)
    tp,_=transmission(a,k+dk,tol,beta); tm,_=transmission(a,k-dk,tol,beta)
    shift=np.angle(tp/tm)/(2*dk)*np.sqrt(k*k+4)/k
    assert abs(inertia-(4/3+32*beta/35))<1e-10
    assert abs(abs(t)**2+abs(r)**2-1)<1e-7
    return {'beta':beta,'k':k,'grid':n,'dk':dk,'inertia':inertia,
            'internal_frequency_ratio':float(np.sqrt(eig[1])/2),
            'T':float(abs(t)**2),'R':float(abs(r)**2),
            'transmission_shift_reference_cycles':float(shift/np.pi)}

def main():
    rows=[]
    for a,v in [(1.,.5),(1.,1.),(1.,2.),(.5,1.),(2.,1.)]:
        e0=mass_from_boost(a,v,0.)
        speed=.001
        fitted=2*(mass_from_boost(a,v,speed)-e0)/speed**2
        eig=modes(a,1600)
        rows.append({'a':a,'v':v,'lambda':2*a*a/(v*v),
                     'mass_from_energy_response':fitted,
                     'mass_exact':4*v*v*a/3,
                     'internal_to_vacuum_frequency_ratio':float(np.sqrt(eig[1])/(2*a))})
    convergence=[{'grid_points':n,'eigenvalues':modes(1.,n).tolist()} for n in [400,800,1600,3200]]
    scatter=[scattering(1.,k) for k in [.5,1.,2.,4.]]
    assert max(r['shift_error_parameter_units'] for r in scatter)<1e-5
    weighted=[weighted_case(b) for b in [0,.5,1,2,4]]
    checks=[weighted_case(2,n,dk,2e-11) for n,dk in [(800,2e-4),(1600,1e-4),(3200,5e-5)]]
    frequency_sweep=[weighted_case(2,k=k) for k in [.5,1,2,4,8,16]]
    geometric_delay=quad(lambda x:np.sqrt(1+2/np.cosh(x)**4)-1,-20,20,
                         epsabs=1e-11)[0]/np.pi
    print(json.dumps({'family':rows,'mode_convergence':convergence,'scattering':scatter,
            'weighted_kinetic_model':weighted,'weighted_convergence':checks,
            'frequency_sweep_beta2':frequency_sweep,
            'high_frequency_delay_limit_reference_cycles':geometric_delay,
            'assumptions':'Stationary kink sector; weak-probe linearization; common normalized k/a for comparisons. Family changes lambda or v, not fixed-law nonuniversality.'},indent=2))

if __name__=='__main__': main()
