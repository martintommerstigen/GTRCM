"""Leading outgoing third-harmonic response of a bound radial mode.

Perturbative harmonic balance in the assumed Einstein-scalar model.
Static and fundamental third-order corrections are not needed for the
third-harmonic source; an outgoing exterior DtN condition is used.
"""
import json
from pathlib import Path
import numpy as np
from scipy.linalg import eig, solve as dense_solve
from scipy.integrate import solve_ivp
from scipy.sparse import bmat, diags, eye
from einstein_qball import solve
from coupled_radial_modes import Model


def matrices(model,z):
    n=model.n;f=z[:n];pi=z[n:2*n];w=z[-1]
    g=model.geometry(f,pi);lap=model.lap_matrix(g['B']);V=1-4*f*f+3*f**4;Vyy=-4+6*f*f
    C=bmat([[w*eye(n),diags(g['B'])],[lap-diags(g['sigma']*V),-w*eye(n)]],format='csr')
    D=np.empty((2*n,2*n))
    for j in range(2*n):
        a=np.zeros(n);d=np.zeros(n)
        if j<n:a[j]=1
        else:d[j-n]=1
        dB,ds=model.tangent_geometry(f,pi,g,a,d)
        D[:n,j]=g['B']*d+pi*dB-w*a
        D[n:,j]=lap@a+model.lap_matrix(dB)@f-g['sigma']*(V+2*f*f*Vyy)*a-ds*V*f+w*d
    J=np.block([[np.zeros((2*n,2*n)),C.toarray()],[D,np.zeros((2*n,2*n))]])
    return C,D,J,g


def dtn(freq,mass,L,R):
    # psi proportional to exp(+i freq t); outgoing spatial phase exp(-i k r).
    if abs(freq)>1:k=np.sign(freq)*np.sqrt(freq*freq-1)+0j
    else:k=-1j*np.sqrt(1-freq*freq)
    start=-1j*k+(-1-1j*mass*(2*freq*freq-1)/k)/R
    def rhs(r,y):
        F=1-2*mass/r;Fp=2*mass/r**2
        return -y*y-(2/r+Fp/F)*y-(freq*freq/F**2-1/F)
    ans=solve_ivp(rhs,(R,L),[start],rtol=2e-10,atol=2e-11,max_step=2.)
    if not ans.success:raise RuntimeError(ans.message)
    return complex(ans.y[0,-1])


def calculation(sol,Q,kappa,dr,L,Rout=2000,return_state=False):
    model=Model(kappa,dr,L);ans,fun=model.stationary(sol,Q)
    if max(abs(fun(ans.x)))>2e-8:raise RuntimeError(ans.message)
    z=ans.x;n=model.n;f=z[:n];pi=z[n:2*n];w=z[-1]
    C,D,J,g=matrices(model,z)
    vals,lefts,vecs=eig(C@D,left=True,right=True)
    eligible=np.where((vals.real< -1e-6)&(abs(vals.imag)<1e-7))[0]
    chosen=eligible[np.argmax(vals.real[eligible])]
    Omega=np.sqrt(-vals[chosen].real)
    X=vecs[:,chosen].real
    X/=max(abs(X[:n]))
    if X[0]<0:X=-X
    Y=D@X/Omega
    v1=np.r_[X,-1j*Y]
    mass=np.exp(-g['I'][-1])*g['acc'][-1]
    Fboundary=1-2*mass/L
    base=np.r_[np.zeros(4*n)]
    def rhs(state):
        a=state[:n];d=state[n:2*n];b=state[2*n:3*n];c=state[3*n:]
        u=f+a+1j*b;v=c+1j*(pi+d)
        gg=model.geometry(u,v);mod=abs(u)**2
        udot=gg['B']*v-1j*w*u
        vdot=model.lap_matrix(gg['B'])@u-gg['sigma']*(1-4*mod+3*mod**2)*u-1j*w*v
        return np.r_[udot.real,vdot.imag,udot.imag,vdot.real]
    F0=rhs(base)
    response_residuals=[]
    angles=np.arange(32)*2*np.pi/32
    orbit1=np.real(np.exp(1j*angles[:,None])*v1[None,:])
    def source(alpha,harmonic,v2=None):
        states=alpha*orbit1
        if v2 is not None:states=states+alpha**2*np.real(np.exp(2j*angles[:,None])*v2[None,:])
        residual=np.array([rhs(s)-F0-J@s for s in states])
        return 2*np.mean(residual*np.exp(-1j*harmonic*angles[:,None]),axis=0)/alpha**harmonic
    def response(nu,forcing,R=Rout):
        yp=dtn(w+nu,mass,L,R)
        ym=dtn(nu-w,mass,L,200.)
        gp=(1+yp*dr/2)/(1-yp*dr/2)
        gm=(1+ym*dr/2)/(1-ym*dr/2)
        aa=(gp+gm)/2;ab=1j*(gp-gm)/2
        ba=-ab;bb=aa
        A=1j*nu*np.eye(4*n)-J
        coefficient=L*L*g['B'][-1]/(dr*model.weights[-1])
        # Replace the Dirichlet ghost in the two field-Laplacian rows.
        A[4*n-1,n-1]-=coefficient*(aa+1)
        A[4*n-1,3*n-1]-=coefficient*ab
        A[2*n-1,n-1]-=coefficient*ba
        A[2*n-1,3*n-1]-=coefficient*(bb+1)
        out=dense_solve(A,forcing,assume_a='gen')
        response_residuals.append(float(np.linalg.norm(A@out-forcing)/np.linalg.norm(forcing)))
        return out,yp
    s2a=source(.004,2);s2b=source(.002,2)
    s2=(4*s2b-s2a)/3
    v2,_=response(2*Omega,s2)
    third=[]
    for alpha in [.004,.002,.001]:
        s3=source(alpha,3,v2)
        v3,yp=response(3*Omega,s3)
        # Re-convention: physical upper-sideband amplitude is (a+i b)/2.
        upper=(v3[n-1]+1j*v3[3*n-1])/2/(1-yp*dr/2)
        Qcoef=-8*np.pi*L*L*Fboundary*yp.imag*abs(upper)**2
        third.append(dict(source_step=alpha,source_norm=float(np.linalg.norm(s3)),
            upper_amplitude_real=float(upper.real),upper_amplitude_imag=float(upper.imag),
            outgoing_charge_coefficient=float(Qcoef),outgoing_energy_coefficient=float((w+3*Omega)*Qcoef)))
    s3a=source(.004,3,v2);s3b=source(.002,3,v2)
    s3=(4*s3b-s3a)/3
    v3,yp=response(3*Omega,s3)
    v3_far,yp_far=response(3*Omega,s3,2*Rout)
    def flux(vv,yy):
        uu=(vv[n-1]+1j*vv[3*n-1])/2/(1-yy*dr/2)
        return float(-8*np.pi*L*L*Fboundary*yy.imag*abs(uu)**2)
    qflux=flux(v3,yp);qflux_far=flux(v3_far,yp_far)
    direct_a=source(.004,3)
    direct_b=source(.002,3)
    direct_source=(4*direct_b-direct_a)/3
    direct_response,direct_yp=response(3*Omega,direct_source)
    direct_flux=flux(direct_response,direct_yp)
    surface_upper=(v3[n-1]+1j*v3[3*n-1])/2/(1-yp*dr/2)
    freq3=w+3*Omega
    def outer_wave(r,y):
        F=1-2*mass/r;Fp=2*mass/r**2
        return np.array([y[1],-(2/r+Fp/F)*y[1]-(freq3*freq3/F**2-1/F)*y[0]])
    exterior=solve_ivp(outer_wave,(L,100),[surface_upper,yp*surface_upper],
                       rtol=2e-10,atol=2e-12,t_eval=np.linspace(L,100,100))
    outward=-8*np.pi*exterior.t**2*(1-2*mass/exterior.t)*np.imag(exterior.y[0].conj()*exterior.y[1])
    flux_error=float(max(abs(outward/qflux-1)))
    def energy(alpha):
        ff=f+alpha*X[:n];pp=pi+alpha*X[n:]
        pp*=Q/(8*np.pi*np.dot(model.weights,ff*pp))
        gg=model.geometry(ff,pp)
        return 8*np.pi/kappa*np.exp(-gg['I'][-1])*gg['acc'][-1]
    E0=energy(0);curv=[]
    for h in [.002,.001,.0005]:
        coeff=(energy(h)+energy(-h)-2*E0)/(2*h*h)
        curv.append(dict(step=h,energy_coefficient=float(coeff)))
    energycoef=(4*curv[-1]['energy_coefficient']-curv[-2]['energy_coefficient'])/3
    damping=3*Omega*qflux/(2*energycoef)
    result=dict(Q=Q,kappa=kappa,dr=dr,L=L,omega=float(w),Omega=float(Omega),
        mode_normalization='max absolute real amplitude displacement = alpha',
        central_mode_amplitude=float(X[0]),second_source_step_difference=float(np.linalg.norm(s2a-s2b)/np.linalg.norm(s2)),
        source_step_checks=third,charge_flux_coefficient=qflux,energy_flux_coefficient=float((w+3*Omega)*qflux),
        farther_exterior_charge_coefficient=qflux_far,exterior_relative_change=qflux_far/qflux-1,
        direct_cubic_only_charge_coefficient=direct_flux,
        full_to_direct_cubic_flux_ratio=qflux/direct_flux,
        exterior_flux_max_relative_drift=flux_error,
        largest_response_relative_residual=max(response_residuals),
        energy_curvature_checks=curv,excitation_energy_coefficient=float(energycoef),
        amplitude_equation_coefficient=float(damping),
        half_amplitude_time_at_alpha_001=float(15/(4*damping*.01**4)))
    if return_state:
        def zero_source(alpha):
            states=alpha*orbit1
            residual=np.array([rhs(s)-F0-J@s for s in states])
            return np.mean(residual,axis=0)/alpha**2
        zero=(4*zero_source(.002)-zero_source(.004))/3
        mean_q2=4*np.pi*np.dot(model.weights,X[:n]*X[n:]-Y[:n]*Y[n:])
        ell=8*np.pi*np.r_[model.weights*pi,model.weights*f]
        carrier_direction=np.r_[-f,pi]
        aug=np.block([[D,carrier_direction[:,None]],[ell[None,:],np.zeros((1,1))]])
        static=dense_solve(aug,np.r_[-zero[2*n:],-mean_q2])
        x0=static[:-1];w2=static[-1]
        z0=np.r_[x0,np.zeros(2*n)]
        def fundamental_source(alpha):
            states=alpha*orbit1+alpha**2*(z0+np.real(np.exp(2j*angles[:,None])*v2[None,:]))
            residual=np.array([rhs(s)-F0-J@s for s in states])
            return 2*np.mean(residual*np.exp(-1j*angles[:,None]),axis=0)/alpha**3
        one=(4*fundamental_source(.002)-fundamental_source(.004))/3
        lx=lefts[:,chosen].conj()
        ly=(lx@C)/(1j*Omega)
        left=np.r_[lx,ly]
        Lwv=np.r_[v1[2*n:3*n],-v1[3*n:],-v1[:n],v1[n:2*n]]
        Omega2=(left@(one+w2*Lwv))/(1j*(left@v1))
        result['carrier_shift_coefficient']=float(w2)
        result['mode_shift_coefficient_real']=float(Omega2.real)
        result['mode_shift_coefficient_imag']=float(Omega2.imag)
        result['static_equation_residual']=float(np.linalg.norm(aug@static-np.r_[-zero[2*n:],-mean_q2]))
        return result,dict(model=model,f=f,pi=pi,omega=w,Omega=Omega,
              v1=v1,v2=v2,v3=v3,z0=z0,omega2=w2,Omega2=Omega2.real)
    return result


def main():
    previous=None
    for kappa in [1e-6,.001,.01,.03,.1]:
        sol,row=solve(500,kappa,previous,L=60,tol=2e-8);previous=sol
        if not sol.success:raise RuntimeError(row)
    rows=[]
    for dr,L in [(.15,30.),(.1,30.),(.075,30.),(.1,40.)]:
        row=calculation(sol,500,.1,dr,L)
        rows.append(row);print(json.dumps(row),flush=True)
    Path(__file__).with_name('third_harmonic_results.json').write_text(json.dumps(rows,indent=2)+'\n')


if __name__=='__main__':main()
