"""Nodeless phase-sector identity and homogeneous-approximation audit.

Geometry is held fixed for the perturbation operator in this round. This is
not the complete Einstein-scalar perturbation spectrum.
"""
import json
from pathlib import Path
import numpy as np
from scipy.integrate import simpson
from scipy.linalg import eigh_tridiagonal
from scipy.sparse import diags
from scipy.sparse.linalg import LinearOperator, eigsh
from einstein_qball import solve


def spectrum(sol,omega,dr,L=25.):
    r=(np.arange(round(L/dr))+.5)*dr
    f,fp,m,sigma,z=sol.sol(r)
    F=1-2*m/r;N2=sigma*sigma*F
    w=sigma*r*r
    M=w/N2*dr
    faces=np.arange(len(r)+1)*dr
    ff,fpface,mface,sface,zface=sol.sol(faces)
    Fface=np.ones_like(faces);Fface[1:]-=2*mface[1:]/faces[1:]
    c=sface*faces**2*Fface/dr
    # Origin has zero flux, outer face Dirichlet at a half-cell distance.
    diag=c[:-1]+c[1:];diag[-1]+=c[-1]
    off=-c[1:-1]
    delta=1-4*f*f+3*f**4-omega**2/N2
    mu2=4*f*f*(-2+3*f*f)
    def eigen(V):
        dd=(diag+w*V*dr)/M
        oo=off/np.sqrt(M[:-1]*M[1:])
        return eigh_tridiagonal(dd,oo,select='i',select_range=(0,3))[0].tolist()
    dd=(diag+w*(delta+mu2)*dr)/M
    oo=off/np.sqrt(M[:-1]*M[1:])
    amplitude_matrix=diags([oo,dd,oo],[-1,0,1],format='csr')
    v=np.sqrt(M)*f
    v/=np.linalg.norm(v)
    def fixed_charge_action(x):
        return amplitude_matrix@x+4*omega*omega*v*np.dot(v,x)
    rank_one=LinearOperator((len(r),len(r)),matvec=fixed_charge_action,dtype=float)
    constrained=eigsh(rank_one,k=4,which='SA',tol=1e-9,maxiter=20000,
                      return_eigenvectors=False)
    return dict(dr=dr,L=L,phase_spatial_eigenvalues=eigen(delta),
                amplitude_spatial_eigenvalues=eigen(delta+mu2),
                fixed_charge_amplitude_curvatures=sorted(constrained.tolist()))


def analyse(sol,row):
    r=np.linspace(0,40,20001);f,fp,m,sigma,z=sol.sol(r);omega=sol.p[0]
    F=np.ones_like(r);F[1:]-=2*m[1:]/r[1:]
    N2=sigma*sigma*F;y=f*f
    delta=1-4*y+3*y*y-omega*omega/N2
    mu2=4*y*(-2+3*y);H=mu2+4*omega*omega/N2
    qweight=8*np.pi*omega*r*r*y/(sigma*F)
    lowmask=(mu2<0)&(H>0)
    frac=simpson(qweight*lowmask,x=r)/simpson(qweight,x=r)
    W=4*np.pi*sigma*r*r;P=W*F
    gradient=simpson(P*fp*fp,x=r)
    potential=simpson(W*delta*y,x=r)
    checks=[];R=row['r99']
    for k in [0,1,2,3]:
        if k==0:
            h=np.ones_like(r);hp=np.zeros_like(r)
        else:
            h=np.exp(-r*r/(2*R*R))*np.cos(k*np.pi*r/R)
            hp=np.exp(-r*r/(2*R*R))*(-r/R**2*np.cos(k*np.pi*r/R)
               -k*np.pi/R*np.sin(k*np.pi*r/R))
        eta=f*h;etap=fp*h+f*hp
        direct=simpson(P*etap*etap+W*delta*eta*eta,x=r)
        factor=simpson(P*y*hp*hp,x=r)
        checks.append(dict(k=k,direct=float(direct),factorized=float(factor),
                           difference=float(direct-factor)))
    result=dict(Q=row['Q'],kappa=row['kappa'],omega=float(omega),
      charge_fraction_in_naively_unstable_bulk_band=float(frac),
      phase_zero_gradient_contribution=float(gradient),
      phase_zero_potential_contribution=float(potential),
      zero_mode_cancellation=float(gradient+potential),factorization_checks=checks,
      spectra=[spectrum(sol,omega,dr) for dr in [.1,.05,.025]])
    return result


def main():
    rows=[]
    for Q in [100,500]:
        previous=None
        for kappa in [1e-6,.001,.01,.03,.1]:
            sol,row=solve(Q,kappa,previous,L=60,tol=2e-8)
            if not sol.success:raise RuntimeError(row)
            previous=sol
            if kappa in [.03,.1]:
                result=analyse(sol,row);rows.append(result);print(json.dumps(result),flush=True)
    Path(__file__).with_name('inhomogeneous_phase_results.json').write_text(json.dumps(rows,indent=2)+'\n')


if __name__=='__main__':main()
