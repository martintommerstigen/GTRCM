"""Full linearisation of the previously used constrained radial evolution.

Finite reflecting domain; discrete normal modes are not outgoing resonances.
The discrete stationary state is solved anew before differentiating it.
"""
import json
from pathlib import Path
import numpy as np
from scipy.optimize import root
from scipy.linalg import eigvals
from scipy.sparse import diags, bmat, eye
from einstein_qball import solve


class Model:
    def __init__(self,kappa,dr,L):
        self.kappa=kappa;self.dr=dr;self.L=L
        self.n=round(L/dr);self.r=(np.arange(self.n)+.5)*dr
        self.faces=np.arange(self.n+1)*dr
        self.weights=np.diff(self.faces**3)/3

    def grad(self,f):
        ghost=np.concatenate(([f[0]],f,[-f[-1]]))
        return (ghost[2:]-ghost[:-2])/(2*self.dr)

    def geometry(self,f,pi):
        r=self.r;dr=self.dr;k=self.kappa
        fp=self.grad(f);y=np.abs(f)**2;A=np.abs(pi)**2+np.abs(fp)**2;U=y-2*y*y+y**3
        I=np.r_[0.,np.cumsum(k*r*A*dr)]
        Imid=(I[:-1]+I[1:])/2;half=k*r*A*dr/2
        correction=np.ones(self.n);mask=abs(half)>1e-8
        correction[mask]=np.sinh(half[mask])/half[mask]
        source=.5*k*r*r*(A+U)
        inc=np.exp(Imid)*source*dr*correction
        acc=np.r_[0.,np.cumsum(inc)]
        mass=np.exp(-Imid)*(acc[:-1]+inc/2)
        F=1-2*mass/r;sigma=np.exp(Imid-I[-1]);B=sigma*F
        return dict(fp=fp,A=A,U=U,I=I,Imid=Imid,half=half,corr=correction,
           source=source,inc=inc,acc=acc,mass=mass,F=F,sigma=sigma,B=B)

    def lap_matrix(self,B):
        n=self.n;dr=self.dr
        bf=np.r_[B[0],(B[:-1]+B[1:])/2,B[-1]]
        c=self.faces**2*bf/dr
        diag=-(c[:-1]+c[1:]);diag[-1]-=c[-1]
        return diags([c[1:-1]/self.weights[1:],diag/self.weights,
                      c[1:-1]/self.weights[:-1]],[-1,0,1],shape=(n,n),format='csr')

    def tangent_geometry(self,f,pi,g,a,d):
        r=self.r;dr=self.dr;k=self.kappa
        dA=2*pi*d+2*g['fp']*self.grad(a)
        dU=2*f*(1-4*f*f+3*f**4)*a
        dI=np.r_[0.,np.cumsum(k*r*dA*dr)]
        dm=(dI[:-1]+dI[1:])/2
        h=g['half'];factor=np.empty(self.n);small=abs(h)<1e-4
        factor[small]=h[small]/3-h[small]**3/45+2*h[small]**5/945
        factor[~small]=1/np.tanh(h[~small])-1/h[~small]
        dlogcorr=factor*k*r*dA*dr/2
        dsource=.5*k*r*r*(dA+dU)
        dinc=np.exp(g['Imid'])*dr*g['corr']*(dsource+g['source']*(dm+dlogcorr))
        dacc=np.r_[0.,np.cumsum(dinc)]
        dmass=np.exp(-g['Imid'])*(dacc[:-1]+dinc/2)-g['mass']*dm
        dF=-2*dmass/r;dlogsig=dm-dI[-1]
        dsigma=g['sigma']*dlogsig
        dB=g['B']*dlogsig+g['sigma']*dF
        return dB,dsigma

    def stationary(self,sol,Q):
        f,fp,m,sigma,z=sol.sol(self.r)
        F=1-2*m/self.r;pi=sol.p[0]*f/(sigma*F)
        guess=np.r_[f,pi,sol.p[0]]
        def fun(z):
            f=z[:self.n];pi=z[self.n:2*self.n];w=z[-1]
            g=self.geometry(f,pi);V=1-4*f*f+3*f**4
            return np.r_[g['B']*pi-w*f,
                self.lap_matrix(g['B'])@f-g['sigma']*V*f+w*pi,
                (8*np.pi*np.dot(self.weights,f*pi)-Q)/Q]
        ans=root(fun,guess,method='hybr',options={'xtol':1e-10,'maxfev':20000})
        return ans,fun

    def linearise(self,z,Q):
        n=self.n;f=z[:n];pi=z[n:2*n];w=z[-1]
        g=self.geometry(f,pi);lap=self.lap_matrix(g['B']);V=1-4*f*f+3*f**4
        Vyy=-4+6*f*f
        # x=(real delta psi, imaginary delta Pi), y=(imag delta psi, real delta Pi).
        # x_t=C y, y_t=D x, so x_tt=C D x.
        C=bmat([[w*eye(n),diags(g['B'])],[lap-diags(g['sigma']*V),-w*eye(n)]],format='csr')
        D=np.empty((2*n,2*n))
        for j in range(2*n):
            a=np.zeros(n);d=np.zeros(n)
            if j<n:a[j]=1
            else:d[j-n]=1
            dB,dsigma=self.tangent_geometry(f,pi,g,a,d)
            D[:n,j]=g['B']*d+pi*dB-w*a
            D[n:,j]=lap@a+self.lap_matrix(dB)@f \
                -g['sigma']*(V+2*f*f*Vyy)*a-dsigma*V*f+w*d
        CD=C@D
        eigen=eigvals(CD)
        # Exact discrete charge conservation implies l^T C=0 at a stationary state.
        charge_left=np.r_[self.weights*pi,self.weights*f]
        charge_res=np.max(abs(charge_left@C))/np.linalg.norm(charge_left)
        nearzero=sorted(eigen,key=abs)[:3]
        negative=np.sort(np.sqrt(-eigen.real[(eigen.real< -1e-7)&(abs(eigen.imag)<1e-7)]))
        positive=eigen[(eigen.real>1e-7)&(abs(eigen.imag)<1e-7)]
        frozen_comparison=None
        if self.L==60:
            Dfixed=bmat([[-w*eye(n),diags(g['B'])],
                  [lap-diags(g['sigma']*(V+2*f*f*Vyy)),w*eye(n)]],format='csr')
            fixed_eigen=eigvals((C@Dfixed).toarray())
            fixed_modes=np.sort(np.sqrt(-fixed_eigen.real[(fixed_eigen.real< -1e-7)&(abs(fixed_eigen.imag)<1e-7)]))
            frozen_comparison=dict(lowest_angular_frequencies=fixed_modes[:8].tolist(),
                largest_real_part_lambda_squared=float(max(fixed_eigen.real)),
                max_absolute_imaginary_part_lambda_squared=float(max(abs(fixed_eigen.imag))))
        # Independently verify the analytic tangent against the nonlinear RHS.
        x=self.r
        a=f*np.exp(-x*x/50)*np.cos(.3*x)
        b=f*np.exp(-x*x/50)*np.sin(.4*x)
        c=pi*np.exp(-x*x/50)*np.cos(.5*x)
        d=pi*np.exp(-x*x/50)*np.sin(.2*x)
        alpha=np.dot(self.weights,pi*a+f*d)/np.dot(self.weights,f*pi)
        d-=alpha*pi
        tangent_x=C@np.r_[b,c];tangent_y=D@np.r_[a,d]
        target=np.r_[tangent_x,tangent_y]
        def rhs_complex(u,v):
            gg=self.geometry(u,v);mod=np.abs(u)**2
            return gg['B']*v-1j*w*u,self.lap_matrix(gg['B'])@u \
                -gg['sigma']*(1-4*mod+3*mod**2)*u-1j*w*v
        checks=[]
        for h in [1e-4,5e-5,1e-5]:
            up,vp=rhs_complex(f+h*(a+1j*b),1j*pi+h*(c+1j*d))
            um,vm=rhs_complex(f-h*(a+1j*b),1j*pi-h*(c+1j*d))
            du=(up-um)/(2*h);dv=(vp-vm)/(2*h)
            observed=np.r_[du.real,dv.imag,du.imag,dv.real]
            checks.append(dict(step=h,relative_tangent_error=float(np.linalg.norm(observed-target)/np.linalg.norm(target))))
        return dict(Q=Q,kappa=self.kappa,dr=self.dr,L=self.L,n=n,omega=float(w),
           charge_left_null_residual=float(charge_res),
           largest_real_part_lambda_squared=float(max(eigen.real)),
           max_absolute_imaginary_part_lambda_squared=float(max(abs(eigen.imag))),
           positive_lambda_squared=positive.real.tolist(),
           near_zero_lambda_squared=[[float(e.real),float(e.imag)] for e in nearzero],
           lowest_angular_frequencies=negative[:8].tolist(),
           frequencies_near_measured_band=negative[(negative>1.3)&(negative<1.6)].tolist(),
           continuum_threshold=1-float(w),tangent_checks=checks,
           fixed_geometry_comparison=frozen_comparison)


def main():
    rows=[]
    for Q,kfinal in [(100,.03),(500,.1)]:
        prev=None
        for kappa in [1e-6,.001,.01,.03,.1]:
            if kappa>kfinal:break
            sol,row=solve(Q,kappa,prev,L=60,tol=2e-8);prev=sol
            if not sol.success:raise RuntimeError(row)
        for dr,L in [(.15,30.),(.1,30.),(.075,30.),(.1,40.),(.1,60.)]:
            model=Model(kfinal,dr,L);ans,fun=model.stationary(sol,Q)
            if max(abs(fun(ans.x)))>2e-8:raise RuntimeError((ans.message,max(abs(fun(ans.x)))))
            out=model.linearise(ans.x,Q)
            out['stationary_residual']=float(max(abs(fun(ans.x))))
            rows.append(out);print(json.dumps(out),flush=True)
    Path(__file__).with_name('coupled_radial_modes_results.json').write_text(json.dumps(rows,indent=2)+'\n')


if __name__=='__main__':main()
