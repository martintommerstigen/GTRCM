"""Exact local homogeneous-mode audit of the same sextic scalar action.

Flat local model, no self-gravity and no identification with the inhomogeneous
star interior. Uniform rotating states are tested in a periodic 1D cell.
"""
import json
from pathlib import Path
import numpy as np


def background(w,branch):
    y=(2+branch*np.sqrt(1+3*w*w))/3
    mu2=4*y*(-2+3*y)
    H=mu2+4*w*w
    return y,mu2,H


def modes(w,mu2,k):
    H=mu2+4*w*w
    disc=np.sqrt(H*H+16*w*w*k*k)
    return k*k+H/2-disc/2,k*k+H/2+disc/2


def evolve(w,branch,k,points,dt,T=12.,epsilon=1e-5):
    y,mu2,H=background(w,branch); f=np.sqrt(y)
    L=2*np.pi/k; x=np.arange(points)*L/points
    kk=2*np.pi*np.fft.fftfreq(points,d=L/points)
    wave=np.cos(k*x)
    low,high=modes(w,mu2,k)
    if low<0:
        rate=np.sqrt(-low)
        B=-2*w*rate/(rate*rate+k*k)
        perturb=epsilon*(1+1j*B)*wave
        psi=f+perturb
        momentum=1j*w*psi+rate*perturb
    else:
        rate=np.sqrt(low)
        B=2*w*rate/(k*k-low)
        psi=(f+epsilon*wave).astype(complex)
        momentum=1j*w*psi+1j*B*rate*epsilon*wave
    def rhs(a,b):
        mod=np.abs(a)**2
        lap=np.fft.ifft(-kk*kk*np.fft.fft(a))
        return b,lap-(1-4*mod+3*mod**2)*a
    def diagnostics(a,b):
        grad=np.fft.ifft(1j*kk*np.fft.fft(a))
        mod=np.abs(a)**2
        energy=float(np.mean(np.abs(b)**2+np.abs(grad)**2+mod-2*mod**2+mod**3))
        charge=float(np.mean(2*np.imag(a.conj()*b)))
        return energy,charge
    E0,Q0=diagnostics(psi,momentum)
    steps=round(T/dt);dt=T/steps;stride=max(1,round(.02/dt))
    samples=[]
    for n in range(steps+1):
        if n%stride==0:
            t=n*dt
            rot=psi*np.exp(-1j*w*t)
            acoef=float(2*np.mean((rot.real-f)*wave))
            bcoef=float(2*np.mean(rot.imag*wave))
            E,Q=diagnostics(psi,momentum)
            samples.append([t,acoef,bcoef,E,Q])
        if n==steps:break
        a,b=rhs(psi,momentum)
        c,d=rhs(psi+dt*a/2,momentum+dt*b/2)
        e,g=rhs(psi+dt*c/2,momentum+dt*d/2)
        h,j=rhs(psi+dt*e,momentum+dt*g)
        psi+=dt*(a+2*c+2*e+h)/6
        momentum+=dt*(b+2*d+2*g+j)/6
    samples=np.array(samples)
    result=dict(branch=branch,omega=w,f=f,mu2=mu2,H=H,k=k,points=points,dt=dt,T=T,
       analytic_mode_rate=float(rate),low_omega_squared=float(low),
       max_relative_energy_drift=float(max(abs(samples[:,3]/E0-1))),
       max_relative_charge_drift=float(max(abs(samples[:,4]/Q0-1))),
       initial_amplitude=float(samples[0,1]),final_amplitude=float(samples[-1,1]))
    if low<0:
        mask=(samples[:,0]>=2)&(samples[:,0]<=10)
        fit=np.polyfit(samples[mask,0],np.log(abs(samples[mask,1])),1)
        result['fitted_growth_rate']=float(fit[0])
        result['analytic_amplification']=float(np.exp(rate*T))
        result['measured_amplification']=float(samples[-1,1]/epsilon)
    else:
        analytic=epsilon*np.cos(rate*samples[:,0])
        result['max_amplitude_error_over_initial']=float(max(abs(samples[:,1]-analytic))/epsilon)
    result['snapshots']=[dict(t=float(s[0]),amplitude=float(s[1]),phase_component=float(s[2]))
                         for s in samples[::100]]
    return result


def main():
    w=.7
    y,mu2,H=background(w,-1)
    k2=-mu2/2-mu2*mu2/(16*w*w)
    k=np.sqrt(k2)
    rows=[]
    for branch in [-1,1]:
        y,mu2,H=background(w,branch)
        rows.append(dict(check='background',branch=branch,omega=w,y=y,f=float(np.sqrt(y)),
           mu2=mu2,gap_squared=H,sound_speed_squared=mu2/H,
           density=w*w*y+y*(1-y)**2,pressure=w*w*y-y*(1-y)**2,
           charge_density=2*w*y))
        for points,dt in [(64,.002),(128,.001)]:
            row=evolve(w,branch,k,points,dt)
            print(json.dumps(row),flush=True);rows.append(row)
    Path(__file__).with_name('bulk_dispersion_results.json').write_text(json.dumps(rows,indent=2)+'\n')


if __name__=='__main__':main()
