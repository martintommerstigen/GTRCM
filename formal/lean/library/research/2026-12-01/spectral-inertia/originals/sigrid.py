"""Exact rotating internal cycle supports a stationary dipole in a closed REP.
All couplings and graph are assumed. NumPy/SciPy. No gravity derivation.
"""
import json
import numpy as np
from scipy.integrate import solve_ivp

N=32
kappa=K=m=omega0=lam=1.
g,h=.6,.2
B=np.eye(N)-np.roll(np.eye(N),1,axis=0)
L=B@B.T
e=np.eye(N)[0]
Lplus=np.linalg.pinv(L)
Pcut=B.T@Lplus@B
S=K*np.eye(N)-(g*g/kappa)*Pcut
Sinv=np.linalg.inv(S)
chi=float(Sinv[0,0])
lambda_eff=lam-2*h*h*chi
R=1.
Omega=np.sqrt(omega0**2+lambda_eff*R*R)
J0=R*R*Omega
zstar=h*R*R*Sinv@e
phistar=(g/kappa)*Lplus@B@zstar

def rhs(t,y):
    phi,p,z,pi=y[:4*N].reshape(4,N)
    x,yc,px,py=y[4*N:]
    r2=x*x+yc*yc
    stiffness=omega0**2+lam*r2-2*h*z[0]
    return np.r_[p,-kappa*L@phi+g*B@z,pi/m,
                 -K*z+g*B.T@phi+h*r2*e,
                 px,py,-stiffness*x,-stiffness*yc]

def integrate(perturb=0.):
    # Keep exactly the same angular momentum during radial perturbation.
    y0=np.r_[phistar,np.zeros(N),zstar,np.zeros(N),R*(1+perturb),0,0,J0/(R*(1+perturb))]
    ts=np.linspace(0,50,2001)
    sol=solve_ivp(rhs,(0,50),y0,method='DOP853',rtol=3e-11,atol=3e-13,t_eval=ts,max_step=.05)
    assert sol.success
    phi,p,z,pi=sol.y[:4*N].reshape(4,N,-1)
    x,yc,px,py=sol.y[4*N:]
    r2=x*x+yc*yc
    energy=.5*np.sum(p*p,axis=0)+.5*kappa*np.sum(phi*(L@phi),axis=0)
    energy+=.5*np.sum(pi*pi,axis=0)/m+.5*K*np.sum(z*z,axis=0)-g*np.sum(phi*(B@z),axis=0)
    energy+=.5*(px*px+py*py)+.5*omega0**2*r2+.25*lam*r2*r2-h*z[0]*r2
    J=x*py-yc*px
    source=g*B@z
    result={'radial_perturbation':perturb,
      'energy_max_absolute_error':float(max(abs(energy-energy[0]))),
      'angular_momentum_max_error':float(max(abs(J-J0))),
      'radius_range':[float(min(np.sqrt(r2))),float(max(np.sqrt(r2)))],
      'net_source_max_error':float(max(abs(source.sum(axis=0)))),
      'positive_source_node_range':[float(min(source[0])),float(max(source[0]))],
      'phi_max_deviation_from_stationary':float(np.max(abs(phi-phistar[:,None])))}
    assert result['energy_max_absolute_error']<1e-7
    assert result['angular_momentum_max_error']<1e-7
    if perturb==0:
        exact=np.vstack([np.cos(Omega*ts),np.sin(Omega*ts),-Omega*np.sin(Omega*ts),Omega*np.cos(Omega*ts)])
        result['exact_cycle_max_error']=float(np.max(abs(sol.y[4*N:]-exact)))
        assert result['exact_cycle_max_error']<1e-6
        assert result['phi_max_deviation_from_stationary']<1e-7
    return result

if __name__=='__main__':
    assert lambda_eff>0
    source=g*B@zstar
    expected=g*h*R*R/(K-g*g/kappa)*(B@e)
    assert max(abs(source-expected))<1e-12
    result={'N':N,'chi':chi,'lambda_eff':lambda_eff,'Omega':float(Omega),
      'angular_momentum':float(J0),'z0':float(zstar[0]),
      'nonzero_source':[(int(i),float(v)) for i,v in enumerate(source) if abs(v)>1e-10],
      'fixed_J_effective_radial_curvature':float(4*omega0**2+6*lambda_eff*R*R),
      'runs':[integrate(),integrate(.01)],
      'critical_h_for_positive_quartic':float(np.sqrt(lam/(2*chi))),
      'status':'exact initialized rotating solution and finite-time perturbation; local stationary dipole, not monopole or generated physical mass'}
    # Independent static interaction test: two x-oriented cycle-bearing edges,
    # frozen unit amplitudes, after exact minimization of the linear fields.
    size=64
    l=2-2*np.cos(2*np.pi*np.fft.fftfreq(size))
    spectrum=l[:,None,None]+l[None,:,None]+l[None,None,:]
    inverse=np.zeros_like(spectrum)
    np.divide(1,spectrum,out=inverse,where=spectrum>1e-12)
    green=np.fft.ifftn(inverse).real
    coefficient=h*h*g*g/(kappa*K*(K-g*g/kappa))
    interactions=[]
    for r in (2,4,8):
        axial=2*green[r,0,0]-green[r+1,0,0]-green[r-1,0,0]
        transverse=2*green[0,r,0]-green[1,r,0]-green[-1,r,0]
        assert axial<0<transverse
        interactions.append({'separation':r,'Pcut_axial':float(axial),
          'Pcut_transverse':float(transverse),
          'cross_energy_axial':float(-coefficient*axial),
          'cross_energy_transverse':float(-coefficient*transverse)})
    result['fixed_amplitude_two_edge_interactions_3D']=interactions
    print(json.dumps(result,indent=2))
