"""Direct evolution of second-order prepared bound radial mode.

Tests outgoing third-harmonic amplitude, not its extremely slow damping rate.
Uses the same assumed Einstein-scalar model and radial discretisation as
third_harmonic.py; time integration is independent of harmonic balance.
"""
import json,time
from pathlib import Path
import numpy as np
from scipy.optimize import minimize
from einstein_qball import solve
from coupled_radial_modes import Model
from third_harmonic import calculation


def evolve(state,alpha,T=400,L=240,step_factor=.2,record_flux=False):
    inner=state['model'];dr=inner.dr;model=Model(inner.kappa,dr,L)
    n=model.n;ni=inner.n
    correction=alpha*state['v1'].real+alpha**2*(state['z0']+state['v2'].real)
    psi=np.zeros(n,complex);mom=np.zeros(n,complex)
    psi[:ni]=state['f']+correction[:ni]+1j*correction[2*ni:3*ni]
    mom[:ni]=correction[3*ni:]+1j*(state['pi']+correction[ni:2*ni])
    mom*=500/(8*np.pi*np.dot(model.weights,np.imag(psi.conj()*mom)))
    def rhs(u,v):
        g=model.geometry(u,v);B=g['B']
        bf=np.r_[B[0],(B[:-1]+B[1:])/2,B[-1]]
        df=np.r_[0.,np.diff(u)/dr,-2*u[-1]/dr]
        lap=np.diff(model.faces**2*bf*df)/model.weights
        y=abs(u)**2
        return B*v,lap-g['sigma']*(1-4*y+3*y*y)*u
    dt=step_factor*dr;steps=round(T/dt);dt=T/steps
    every=round(.2/dt);indices=[0]+[round(r/dr-.5) for r in [15,20,25]]
    rows=[];qs=[];ms=[]
    def record(t):
        g=model.geometry(psi,mom)
        q=8*np.pi*np.dot(model.weights,np.imag(psi.conj()*mom))
        mass=8*np.pi/inner.kappa*np.exp(-g['I'][-1])*g['acc'][-1]
        record_row=[t]+[z for j in indices for z in [psi[j].real,psi[j].imag]]
        if record_flux:
            ids=np.array(indices[1:])
            uf=(psi[ids]+psi[ids+1])/2
            du=(psi[ids+1]-psi[ids])/dr
            bf=(g['B'][ids]+g['B'][ids+1])/2
            record_row.extend([x for u in uf for x in [u.real,u.imag]])
            record_row.extend([x for u in du for x in [u.real,u.imag]])
            record_row.extend(bf.tolist())
        rows.append(record_row)
        qs.append(q);ms.append(mass)
    record(0);start=time.monotonic()
    for it in range(steps):
        a,b=rhs(psi,mom);c,d=rhs(psi+dt*a/2,mom+dt*b/2)
        e,f=rhs(psi+dt*c/2,mom+dt*d/2);g,h=rhs(psi+dt*e,mom+dt*f)
        psi+=dt*(a+2*c+2*e+g)/6;mom+=dt*(b+2*d+2*f+h)/6
        if (it+1)%every==0:record((it+1)*dt)
    data=np.array(rows)
    return data,dict(alpha=alpha,dr=dr,dt=dt,T=T,L=L,seconds=time.monotonic()-start,
       probe_radii=model.r[indices].tolist(),max_relative_charge_drift=float(max(abs(np.array(qs)/qs[0]-1))),
       max_relative_mass_drift=float(max(abs(np.array(ms)/ms[0]-1))))


def analyse(data,state,alpha,windows=None):
    t=data[:,0];signals=data[:,1::2]+1j*data[:,2::2]
    harmonics=np.arange(-4,5)
    predicted=np.array([state['omega']+alpha**2*state['omega2'],state['Omega']+alpha**2*state['Omega2']])
    out=[]
    if windows is None:windows=[(100,200),(200,300),(300,400),(200,400)]
    for lo,hi in windows:
        use=(t>=lo)&(t<=hi);tt=t[use];ss=signals[use]
        def fit(freq,signal):
            A=np.exp(1j*tt[:,None]*(freq[0]+freq[1]*harmonics[None,:]))
            coef=np.linalg.lstsq(A,signal,rcond=None)[0]
            return coef,A@coef-signal
        def objective(delta):
            co,res=fit(predicted+delta*1e-4,ss[:,0])
            return np.mean(abs(res)**2)/alpha**2
        opt=minimize(objective,[0,0],method='Nelder-Mead',options={'xatol':1e-7,'fatol':1e-16,'maxiter':300})
        freq=predicted+opt.x*1e-4
        co,res=fit(freq,ss)
        ni=state['model'].n;dr=state['model'].dr
        inds=[round(r/dr-.5) for r in [15,20,25]]
        expected=np.array([(state['v3'][j]+1j*state['v3'][2*ni+j])/2 for j in inds])
        measured=co[7,1:]/alpha**3
        out.append(dict(window=[lo,hi],omega_fit=float(freq[0]),Omega_fit=float(freq[1]),
           omega_predicted=float(predicted[0]),Omega_predicted=float(predicted[1]),
           centre_rms_residual=float(np.sqrt(np.mean(abs(res[:,0])**2))),
           probe_rms_residual=np.sqrt(np.mean(abs(res[:,1:])**2,axis=0)).tolist(),
           upper_third_coefficient=[[z.real,z.imag] for z in measured],
           expected_upper_third_coefficient=[[z.real,z.imag] for z in expected],
           measured_to_expected_magnitude=(abs(measured)/abs(expected)).tolist(),
           measured_to_expected_phase=np.angle(measured/expected).tolist()))
    return out


def main():
    prev=None
    for k in [1e-6,.001,.01,.03,.1]:
        sol,row=solve(500,k,prev,L=60,tol=2e-8);prev=sol
        if not sol.success:raise RuntimeError(row)
    target=Path(__file__).with_name('harmonic_time_results.json')
    records=json.loads(target.read_text()) if target.exists() else []
    cases=[(.1,.02,.2),(.1,.04,.2),(.1,.01,.2),(.075,.02,.2),(.1,.02,.1)]
    cached={}
    for dr,alpha,step_factor in cases:
        if any(abs(z['dr']-dr)<1e-10 and abs(z['alpha']-alpha)<1e-10
               and abs(z['dt']-400/round(400/(dr*step_factor)))<1e-10 for z in records):continue
        if dr not in cached:cached[dr]=calculation(sol,500,.1,dr,30,return_state=True)
        row,state=cached[dr]
        data,meta=evolve(state,alpha,step_factor=step_factor)
        meta['harmonic_fits']=analyse(data,state,alpha)
        meta['perturbative_preparation']=row
        records.append(meta)
        np.savez_compressed(Path(__file__).with_name(f'harmonic_time_series_{dr}_{alpha}_{step_factor}.npz'),data=data)
        target.write_text(json.dumps(records,indent=2)+'\n')
        print(json.dumps(meta),flush=True)


if __name__=='__main__':main()
