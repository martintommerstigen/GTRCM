"""Spherical Einstein-complex-scalar evolution in polar/areal gauge.

Second-order radial discretisation, RK4 time integration. Constraints are
recomputed at each stage. Finite-duration numerical test, not a stability proof.
"""
import json
from pathlib import Path
import time
import numpy as np
from scipy.signal import find_peaks
from einstein_qball import solve


def evolution(sol,Q,kappa,dr,amplitude,T=100.,L=120.,time_step_factor=.2):
    n=round(L/dr);r=(np.arange(n)+.5)*dr;faces=np.arange(n+1)*dr
    weights=(faces[1:]**3-faces[:-1]**3)/3
    scale=1+amplitude
    f,fp,m,sigma,z=sol.sol(r/scale)
    F=1-2*m/(r/scale)
    psi=f.astype(complex)
    momentum=1j*sol.p[0]*f/(sigma*F)/scale**3
    initialQ=8*np.pi*np.sum(weights*np.imag(psi.conj()*momentum))
    momentum*=Q/initialQ

    def geometry(psi,momentum):
        ghost=np.concatenate(([psi[0]],psi,[-psi[-1]]))
        grad=(ghost[2:]-ghost[:-2])/(2*dr)
        mod2=np.abs(psi)**2
        A=np.abs(momentum)**2+np.abs(grad)**2
        U=mod2-2*mod2**2+mod2**3
        p=kappa*r*A; increments=p*dr
        Iface=np.concatenate(([0.],np.cumsum(increments)))
        Imid=(Iface[:-1]+Iface[1:])/2
        # Midpoint source with exact constant-coefficient integrating factor.
        half=increments/2
        correction=np.ones(n)
        mask=np.abs(half)>1e-8
        correction[mask]=np.sinh(half[mask])/half[mask]
        source=.5*kappa*r*r*(A+U)
        intinc=np.exp(Imid)*source*dr*correction
        integral=np.concatenate(([0.],np.cumsum(intinc)))
        mface=np.exp(-Iface)*integral
        mcenter=np.exp(-Imid)*(integral[:-1]+intinc/2)
        F=1-2*mcenter/r
        logsigma=-(Iface[-1]-Imid)
        sigma=np.exp(logsigma)
        return sigma,F,mface,grad

    def rhs(psi,momentum):
        sigma,F,mass,grad=geometry(psi,momentum)
        B=sigma*F
        Bface=np.empty(n+1);Bface[1:-1]=(B[:-1]+B[1:])/2
        Bface[0]=B[0];Bface[-1]=B[-1]
        dface=np.empty(n+1,dtype=complex);dface[0]=0
        dface[1:-1]=np.diff(psi)/dr;dface[-1]=-2*psi[-1]/dr
        flux=faces*faces*Bface*dface
        mod2=np.abs(psi)**2
        return B*momentum,np.diff(flux)/weights-sigma*(1-4*mod2+3*mod2**2)*psi

    dt=time_step_factor*dr;steps=round(T/dt);dt=T/steps
    every=max(1,round(.1/dt));records=[]
    def record(t):
        sigma,F,mass,grad=geometry(psi,momentum)
        surface=round(20/dr)
        cell=surface
        flux=-8*np.pi*r[cell]**2*sigma[cell]*F[cell]**2*np.real(momentum[cell].conj()*grad[cell])
        charge_inside=8*np.pi*np.sum(weights[:surface]*np.imag(psi[:surface].conj()*momentum[:surface]))
        charge_flux=-8*np.pi*r[cell]**2*sigma[cell]*F[cell]*np.imag(psi[cell].conj()*grad[cell])
        records.append([t,float(abs(psi[0])),float(sigma[0]*np.sqrt(F[0])),
            float(8*np.pi*mass[-1]/kappa),
            float(8*np.pi*np.sum(weights*np.imag(psi.conj()*momentum))),float(min(F)),
            float(np.sum(weights*np.abs(psi)**2)),float(abs(psi[-1])),
            float(8*np.pi*mass[surface]/kappa),float(flux),float(charge_inside),float(charge_flux)])
    record(0)
    start=time.monotonic()
    for step in range(steps):
        a,b=rhs(psi,momentum)
        c,d=rhs(psi+dt*a/2,momentum+dt*b/2)
        e,f=rhs(psi+dt*c/2,momentum+dt*d/2)
        g,h=rhs(psi+dt*e,momentum+dt*f)
        psi+=dt*(a+2*c+2*e+g)/6
        momentum+=dt*(b+2*d+2*f+h)/6
        if (step+1)%every==0 or step+1==steps: record((step+1)*dt)
        if not np.isfinite(psi).all():raise RuntimeError('nonfinite evolution')
    arr=np.asarray(records)
    meta=dict(dr=dr,dt=dt,T=T,L=L,amplitude=amplitude,seconds=time.monotonic()-start,
      max_relative_charge_drift=float(max(abs(arr[:,4]/arr[0,4]-1))),
      max_relative_mass_drift=float(max(abs(arr[:,3]/arr[0,3]-1))),
      central_amplitude_min=float(min(arr[:,1])),central_amplitude_max=float(max(arr[:,1])),
      min_F=float(min(arr[:,5])),outer_amplitude_max=float(max(arr[:,7])),
      mass_inside_r20_initial=float(arr[0,8]),mass_inside_r20_final=float(arr[-1,8]),
      integrated_outward_flux_r20=float(np.trapezoid(arr[:,9],arr[:,0])),
      maximum_outward_flux_r20=float(max(arr[:,9])),
      charge_inside_r20_initial=float(arr[0,10]),charge_inside_r20_final=float(arr[-1,10]),
      integrated_outward_charge_flux_r20=float(np.trapezoid(arr[:,11],arr[:,0])))
    return arr,meta


def main():
    prev=None
    for kappa in [1e-6,.001,.01,.03]:
        sol,row=solve(100,kappa,prev,L=120,tol=2e-8)
        if not sol.success:raise RuntimeError(row)
        prev=sol
    records=[]; series={}
    for dr in [.1,.05,.025]:
        pair=[]
        for amplitude in [0.,.002]:
            arr,meta=evolution(sol,100,.03,dr,amplitude)
            records.append(meta);pair.append(arr)
            series[f'dr_{dr}_amplitude_{amplitude}']=arr.tolist()
            print(json.dumps(meta),flush=True)
        diff=pair[1][:,1]-pair[0][:,1]
        t=pair[0][:,0]
        peaks,_=find_peaks(diff,prominence=.00005,distance=30)
        troughs,_=find_peaks(-diff,prominence=.00005,distance=30)
        frequency=2*np.pi/np.mean(np.diff(t[peaks])) if len(peaks)>1 else None
        signal=diff-np.mean(diff)
        freq=np.fft.rfftfreq(len(t),t[1]-t[0])*2*np.pi
        power=np.abs(np.fft.rfft(signal*np.hanning(len(t))))**2
        inds=np.argsort(power[1:])[-5:][::-1]+1
        summary=dict(dr=dr,check='difference_signal',peak_times=t[peaks].tolist(),
          trough_times=t[troughs].tolist(),peak_values=diff[peaks].tolist(),
          trough_values=diff[troughs].tolist(),angular_frequency_from_peaks=frequency,
          fft_peak_frequencies=freq[inds].tolist(),difference_min=float(min(diff)),
          difference_max=float(max(diff)))
        summary['excess_initial_mass']=float(pair[1][0,3]-pair[0][0,3])
        summary['excess_outer_mass_initial']=float((pair[1][0,3]-pair[1][0,8])-(pair[0][0,3]-pair[0][0,8]))
        summary['excess_outer_mass_final']=float((pair[1][-1,3]-pair[1][-1,8])-(pair[0][-1,3]-pair[0][-1,8]))
        summary['excess_flux_integral']=float(np.trapezoid(pair[1][:,9]-pair[0][:,9],t))
        delta_Qout=float((pair[1][-1,4]-pair[1][-1,10])-(pair[0][-1,4]-pair[0][-1,10]))
        summary['excess_outer_charge_final']=delta_Qout
        summary['excess_charge_flux_integral']=float(np.trapezoid(pair[1][:,11]-pair[0][:,11],t))
        summary['outer_energy_minus_omega_charge']=summary['excess_outer_mass_final']-float(sol.p[0])*delta_Qout
        summary['outer_energy_per_charge']=summary['excess_outer_mass_final']/delta_Qout
        records.append(summary);print(json.dumps(summary),flush=True)
    coarse=np.array(series['dr_0.1_amplitude_0.002'])[:,1]-np.array(series['dr_0.1_amplitude_0.0'])[:,1]
    mid=np.array(series['dr_0.05_amplitude_0.002'])[:,1]-np.array(series['dr_0.05_amplitude_0.0'])[:,1]
    fine=np.array(series['dr_0.025_amplitude_0.002'])[:,1]-np.array(series['dr_0.025_amplitude_0.0'])[:,1]
    records.append(dict(check='signal_convergence',coarse_mid_max=float(max(abs(coarse-mid))),
       mid_fine_max=float(max(abs(mid-fine))),ratio=float(max(abs(coarse-mid))/max(abs(mid-fine)))))
    Path(__file__).with_name('radial_evolution_results.json').write_text(json.dumps(records,indent=2)+'\n')
    Path(__file__).with_name('radial_evolution_series.json').write_text(json.dumps(series)+'\n')


if __name__=='__main__':main()
