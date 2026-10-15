"""Measure third-harmonic charge transport from independent nonlinear evolution.

Uses face fields and gradients, matching the semidiscrete conserved current.
Separates a coherent Fourier channel from other transient components.
"""
import json
from pathlib import Path
import numpy as np
from einstein_qball import solve
from third_harmonic import calculation,dtn
from harmonic_time_check import evolve,analyse


def flux_analysis(data,state,alpha,reference):
    windows=[(200,400),(400,600),(600,800),(400,800)] if data[-1,0]>700 else None
    fits=analyse(data[:,:9],state,alpha,windows=windows)
    t=data[:,0];u=data[:,9:15:2]+1j*data[:,10:15:2]
    du=data[:,15:21:2]+1j*data[:,16:21:2];bf=data[:,21:24]
    model=state['model'];dr=model.dr
    ids=np.array([round(r/dr-.5) for r in [15,20,25]])
    radii=model.faces[ids+1]
    geom=model.geometry(state['f'],state['pi'])
    mass=np.exp(-geom['I'][-1])*geom['acc'][-1]
    n=model.n
    predicted_u=(state['v3'][:n]+1j*state['v3'][2*n:3*n])/2
    predicted_du=(predicted_u[ids+1]-predicted_u[ids])/dr
    predicted_face=(predicted_u[ids+1]+predicted_u[ids])/2
    predicted_B=(geom['B'][ids+1]+geom['B'][ids])/2
    predicted_flux=-8*np.pi*radii**2*predicted_B*np.imag(predicted_face.conj()*predicted_du)
    rows=[]
    for f in fits:
        lo,hi=f['window'];take=(t>=lo)&(t<=hi)
        w=f['omega_fit'];om=f['Omega_fit'];freq=w+3*om
        A=np.exp(1j*t[take,None]*(w+np.arange(-4,5)[None,:]*om))
        uc=np.linalg.lstsq(A,u[take],rcond=None)[0][7]/alpha**3
        duc=np.linalg.lstsq(A,du[take],rcond=None)[0][7]/alpha**3
        Bmean=np.mean(bf[take],axis=0)
        flux=-8*np.pi*radii**2*Bmean*np.imag(uc.conj()*duc)
        yy=np.array([dtn(freq,mass,float(r),2000) for r in radii])
        # Independent exterior diagnostics: incoming and outgoing amplitudes
        # evaluated locally. Small FD and non-monochromatic errors remain.
        out=(duc-yy.conj()*uc)/(yy-yy.conj())
        incoming=(yy*uc-duc)/(yy-yy.conj())
        qout=-8*np.pi*radii**2*Bmean*yy.imag*abs(out)**2
        qin=-8*np.pi*radii**2*Bmean*yy.imag*abs(incoming)**2
        rows.append(dict(window=f['window'],omega_fit=w,Omega_fit=om,
           nu3_fit=float(freq),radii=radii.tolist(),
           charge_flux_coefficient=flux.tolist(),
           perturbative_face_flux_coefficient=predicted_flux.tolist(),
           asymptotic_perturbative_coefficient=reference['charge_flux_coefficient'],
           time_to_perturbative_face_ratio=(flux/predicted_flux).tolist(),
           time_to_asymptotic_ratio=(flux/reference['charge_flux_coefficient']).tolist(),
           outgoing_amplitude_coefficient=[[z.real,z.imag] for z in out],
           incoming_to_outgoing_amplitude_ratio=(abs(incoming)/abs(out)).tolist(),
           outgoing_flux_coefficient=qout.tolist(),incoming_flux_magnitude=qin.tolist(),
           split_current_identity_max_absolute_error=float(max(abs(qout-qin-flux))),
           relative_flux_spread=float(np.ptp(flux)/np.mean(flux))))
    return rows


def current_identity_check():
    """Check sign, normalization and face averaging against the actual RHS."""
    from coupled_radial_modes import Model
    m=Model(.1,.1,30);r=m.r
    u=np.exp(-r*r/50)*np.exp(.17j*r*r)
    p=(.2+.3j)*np.exp(-r*r/60)
    g=m.geometry(u,p);ut=g['B']*p;y=abs(u)**2
    pt=m.lap_matrix(g['B'])@u-g['sigma']*(1-4*y+3*y*y)*u
    errors=[]
    for j in [49,99,199]:
        qdot=8*np.pi*np.dot(m.weights[:j+1],np.imag(
            ut[:j+1].conj()*p[:j+1]+u[:j+1].conj()*pt[:j+1]))
        uf=(u[j]+u[j+1])/2;du=(u[j+1]-u[j])/m.dr
        bf=(g['B'][j]+g['B'][j+1])/2
        flux=-8*np.pi*m.faces[j+1]**2*bf*np.imag(uf.conj()*du)
        errors.append(abs(qdot+flux))
    return float(max(errors))


def main():
    print(json.dumps({'current_identity_max_absolute_residual':current_identity_check()}),flush=True)
    prev=None
    for k in [1e-6,.001,.01,.03,.1]:
        sol,row=solve(500,k,prev,L=60,tol=2e-8);prev=sol
        if not sol.success:raise RuntimeError(row)
    target=Path(__file__).with_name('harmonic_flux_results.json')
    results=json.loads(target.read_text()) if target.exists() else []
    cached={}
    for dr,alpha,T,L in [(.1,.01,400,240),(.1,.02,400,240),(.1,.04,400,240),(.075,.02,400,240),(.1,.02,800,460)]:
        if any(r['dr']==dr and r['alpha']==alpha and r['T']==T for r in results):continue
        if dr not in cached:cached[dr]=calculation(sol,500,.1,dr,30,return_state=True)
        ref,state=cached[dr]
        data,meta=evolve(state,alpha,T=T,L=L,record_flux=True)
        meta['flux_fits']=flux_analysis(data,state,alpha,ref)
        results.append(meta)
        np.savez_compressed(Path(__file__).with_name(f'harmonic_flux_series_{dr}_{alpha}_{T}.npz'),data=data)
        target.write_text(json.dumps(results,indent=2)+'\n')
        print(json.dumps(meta),flush=True)


if __name__=='__main__':main()
