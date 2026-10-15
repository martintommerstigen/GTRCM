"""Finite-dimensional fixed-charge ADM-energy variation on constraint data.

Not a complete linear-mode spectrum or a time-domain stability proof.
Uses Einstein_qball.py conventions. K_ij=0; real field, imaginary momentum.
"""
import json
from pathlib import Path
import numpy as np
from scipy.integrate import simpson, cumulative_simpson
from einstein_qball import solve


def gram_basis(r,weight,R,n,charge=False):
    # A smooth radial basis, including a broad compression direction.
    x=r/R
    env=np.exp(-x*x/2)
    raw=np.array([env*np.cos(k*np.pi*x) for k in range(n)])
    deriv=np.array([env*(-r/R**2*np.cos(k*np.pi*x)
                    -k*np.pi/R*np.sin(k*np.pi*x)) for k in range(n)])
    if charge:
        raw-=np.array([simpson(weight*b,x=r) for b in raw])[:,None]
    G=np.array([[simpson(weight*a*b,x=r) for b in raw] for a in raw])
    eig,vec=np.linalg.eigh(G)
    if min(eig)<1e-10: raise ValueError('ill-conditioned basis')
    transform=(vec/np.sqrt(eig)).T
    return transform@raw,transform@deriv


def energy_setup(sol,Q,kappa,r,R,n):
    f,fp,m,sigma,z=sol.sol(r); w=sol.p[0]
    F=np.ones_like(r); F[1:]-=2*m[1:]/r[1:]
    j=w*f*f/(sigma*F)
    charge_density=8*np.pi*r*r*j
    charge_num=simpson(charge_density,x=r)
    weight=charge_density/charge_num
    b,db=gram_basis(r,weight,R,n)
    c,dc=gram_basis(r,weight,R,n,charge=True)
    # Keep j normalised exactly even at the numerically reconstructed baseline.
    jf=w*f/(sigma*F)*(Q/charge_num)
    def energy(coeff,detail=False):
        u=coeff[:n]@b; up=coeff[:n]@db; v=coeff[n:]@c
        norm=simpson(weight*np.exp(v),x=r)
        fu=f*np.exp(u)
        A=np.exp(2*u)*(fp+f*up)**2+jf*jf*np.exp(2*v-2*u)/(norm*norm)
        U=fu*fu-2*fu**4+fu**6
        integrator=cumulative_simpson(kappa*r*A,x=r,initial=0)
        if max(integrator)>500:raise ValueError('integrating factor too large')
        src=.5*kappa*r*r*(A+U)
        mass=np.exp(-integrator)*cumulative_simpson(np.exp(integrator)*src,x=r,initial=0)
        E=8*np.pi*mass[-1]/kappa
        if detail:
            FF=np.ones_like(r); FF[1:]-=2*mass[1:]/r[1:]
            return float(E),float(min(FF)),float(Q)
        return float(E)
    return energy


def hessian(fun,n,step):
    size=2*n; zero=np.zeros(size); E=fun(zero)
    H=np.empty((size,size));grad=np.empty(size)
    unit=np.eye(size)*step
    plus=[];minus=[]
    for i in range(size):
        plus.append(fun(unit[i]));minus.append(fun(-unit[i]))
        grad[i]=(plus[-1]-minus[-1])/(2*step)
        H[i,i]=(plus[-1]-2*E+minus[-1])/step**2
    for i in range(size):
      for j in range(i):
        H[i,j]=H[j,i]=(fun(unit[i]+unit[j])-fun(unit[i]-unit[j])
                       -fun(-unit[i]+unit[j])+fun(-unit[i]-unit[j]))/(4*step**2)
    vals,vecs=np.linalg.eigh(H)
    return E,grad,vals,vecs


def main():
    records=[]
    for Q in [100,500]:
      prev=None
      for kappa in [1e-6,.001,.01,.03,.1]:
        sol,row=solve(Q,kappa,prev,L=40,tol=2e-8)
        if not sol.success:raise RuntimeError(row)
        prev=sol
        if kappa not in [.03,.1]:continue
        for n in [3,5,7]:
          r=np.linspace(0,40,12001)
          fun=energy_setup(sol,Q,kappa,r,row['r99']/1.8,n)
          step=0.0005
          E,g,vals,vecs=hessian(fun,n,step)
          record=dict(Q=Q,kappa=kappa,basis_per_variable=n,grid_points=len(r),
            step=step,E_constraint=E,E_BVP=row['ADM'],energy_discrepancy=E-row['ADM'],
            gradient_max=float(max(abs(g))),eigenvalues=vals.tolist(),
            smallest_eigenvalue=float(vals[0]),largest_eigenvalue=float(vals[-1]))
          if n==7:
            direction=vecs[:,0]
            record['weakest_direction_energy_changes']=[dict(amplitude=a,
                delta_E=fun(a*direction)-E) for a in [-.02,-.01,.01,.02]]
            for h in [.001,.00025]:
              _,gg,vv,_=hessian(fun,n,h)
              record.setdefault('step_checks',[]).append(dict(step=h,
                  smallest_eigenvalue=float(vv[0]),gradient_max=float(max(abs(gg)))))
              if h==.00025:
                record['richardson_gradient_max']=float(max(abs((4*gg-g)/3)))
                record['richardson_smallest_eigenvalue']=(4*float(vv[0])-float(vals[0]))/3
            record['weakest_direction_constraint_checks']=[dict(amplitude=a,
                energy=fun(a*direction,detail=True)[0],
                minimum_F=fun(a*direction,detail=True)[1]) for a in [-.02,.02]]
            r2=np.linspace(0,40,24001)
            fun2=energy_setup(sol,Q,kappa,r2,row['r99']/1.8,n)
            E2,g2,v2,_=hessian(fun2,n,step)
            record['grid_check']=dict(grid_points=len(r2),E=E2,
                smallest_eigenvalue=float(v2[0]),gradient_max=float(max(abs(g2))))
          records.append(record);print(json.dumps(record),flush=True)
    Path(__file__).with_name('constrained_energy_results.json').write_text(json.dumps(records,indent=2)+'\n')


if __name__=='__main__':main()
