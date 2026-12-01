"""Finite-core action-angle cycle coupled to a radial wave field.
Conditional effective Hamiltonian, fixed 3D geometry; no GTRCM GEN.
Open-domain interval approximated before distant Dirichlet-wall reflections.
"""
import json
import numpy as np
from scipy.linalg import solve_banded
from scipy.special import lambertw

def run(dx=.05,J=20.,end=60.,outer=100.):
    n=int(round(outer/dx))-1
    r=dx*np.arange(1,n+1)
    f=np.where(r<1,(1-r*r)**2,0.)
    f/=4*np.pi*dx*np.sum(f*r*r)
    M=4*np.pi*dx
    w=M*f*r
    A=np.zeros((3,n));A[0,1:]=-1/dx**2;A[1]=2/dx**2;A[2,:-1]=-1/dx**2
    unit=solve_banded((1,1),A,f*r)
    C=float(w@unit)
    Cinf=C+1/(4*np.pi*outer) # exact normalized-source Dirichlet correction
    Qeq=float(lambertw(J*Cinf).real)
    seq=J*np.exp(-Qeq)
    Hstatic=seq+.5*seq*seq*Cinf
    u=np.zeros(n);v=np.zeros(n);theta=0.
    dt=.4*dx;steps=int(round(end/dt));dt=end/steps
    def acceleration(u):
        lap=-2*u.copy();lap[1:]+=u[:-1];lap[:-1]+=u[1:]
        return lap/dx**2+J*np.exp(-w@u)*f*r
    def diagnostics(t):
        grad=np.diff(np.r_[0.,u,0.])/dx
        kinetic=.5*M*v*v
        potential=.5*M*grad*grad
        field=float(np.sum(kinetic)+np.sum(potential))
        source=float(J*np.exp(-w@u))
        return {'t':t,'Q':float(w@u),'source_energy':source,
          'field_energy':field,'total_energy':field+source,
          'cycle_turns':theta/(2*np.pi),
          'radial_canonical_energy_outside_r5':float(np.sum(kinetic[r>5])+np.sum(potential[np.arange(n+1)*dx>5])),
          'outgoing_kinetic_peak_radius':(float(r[r>5][np.argmax(kinetic[r>5])]) if np.max(kinetic[r>5])>1e-20 else None),
          'q_at_r2':float(u[int(round(2/dx))-1]/2),
          'q_at_r25':float(u[int(round(25/dx))-1]/25)}
    snapshots=[diagnostics(0.)];max_energy_error=0.
    a=acceleration(u)
    for step in range(1,steps+1):
        oldrate=np.exp(-w@u)
        v+=.5*dt*a
        u+=dt*v
        a=acceleration(u)
        v+=.5*dt*a
        theta+=.5*dt*(oldrate+np.exp(-w@u))
        if step % max(1,int(round(1/dt)))==0:
            row=diagnostics(step*dt)
            max_energy_error=max(max_energy_error,abs(row['total_energy']-J))
        if any(abs(step*dt-t)<dt/4 for t in (10.,20.,40.,60.)):
            snapshots.append(diagnostics(step*dt))
    assert max_energy_error/J<.001
    return {'dx':dx,'dt':dt,'outer_radius':outer,'J':J,
      'infinite_domain_compliance':Cinf,'predicted_local_Q':Qeq,
      'predicted_source_energy':float(seq),
      'predicted_static_energy':float(Hstatic),
      'predicted_radiated_excess_energy':float(J-Hstatic),
      'predicted_q_at_r2':float(seq/(8*np.pi)),
      'sampled_max_relative_energy_error':max_energy_error/J,
      'final_Q_error':float(w@u-Qeq),'snapshots':snapshots}

if __name__=='__main__':
    results=[run(dx) for dx in (.1,.05,.025)]
    print(json.dumps({'runs':results,
      'limitations':'background, coupling and source core assumed; uniform q shift not a symmetry; finite observation before wall return; local relaxation does not mean global static equilibrium'},indent=2))
