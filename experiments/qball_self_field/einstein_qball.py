"""Conditional Einstein-complex-scalar boundary-value calculation, c=1.

Action: R/(2*kappa) - g^{ab} d_a psi* d_b psi - U, signature -+++.
U=f²-2f⁴+f⁶. The Einstein action is an assumed effective model.
"""
import json
from pathlib import Path
import numpy as np
from scipy.integrate import solve_bvp, simpson, cumulative_trapezoid


def quantities(r,y,w,kappa):
    f,fp,m,sigma,z=y
    mr=np.divide(m,r,out=np.zeros_like(r),where=r>0)
    F=1-2*mr
    U=f*f-2*f**4+f**6
    T=w*w*f*f/(sigma*sigma*F)
    D=F*fp*fp
    rho=T+D+U; pr=T+D-U; pt=T-D-U
    mp=.5*kappa*r*r*rho
    Fp=-2*np.divide(mp,r,out=np.zeros_like(r),where=r>0) \
       +2*np.divide(m,r*r,out=np.zeros_like(r),where=r>0)
    logsigmap=kappa*r*(fp*fp+w*w*f*f/(sigma*sigma*F*F))
    return F,U,T,D,rho,pr,pt,mp,Fp,logsigmap


def solve(Q,kappa,previous=None,L=40,tol=1e-7):
    r=np.linspace(0,L,1400)
    if previous is None:
        amp,R,w=(1.188,2.079,.708) if Q==100 else (1.308,3.469,.629)
        f=amp*np.exp(-r*r/(2*R*R)); fp=-r/R**2*f
        rho=w*w*f*f+fp*fp+f*f-2*f**4+f**6
        m=cumulative_trapezoid(.5*kappa*r*r*rho,r,initial=0)
        sigma=np.ones_like(r)
        z=cumulative_trapezoid(8*np.pi*w*r*r*f*f,r,initial=0); z*=Q/z[-1]
        guess=np.array([f,fp,m,sigma,z]); par=[w]
    else:
        guess=previous.sol(r); par=previous.p
    def fun(r,y,p):
        f,fp,m,sigma,z=y; w=p[0]
        F,U,T,D,rho,pr,pt,mp,Fp,sp=quantities(r,y,w,kappa)
        fpp=-(sp+Fp/F)*fp+(f-4*f**3+3*f**5)/F-w*w*f/(sigma*sigma*F*F)
        return np.array([fp,fpp,mp,sigma*sp,8*np.pi*w*r*r*f*f/(sigma*F)])
    def bc(ya,yb,p):
        return np.array([ya[1],ya[2],ya[4],yb[0],yb[3]-1,yb[4]-Q])
    sol=solve_bvp(fun,bc,r,guess,p=par,S=np.diag([0.,-2.,0.,0.,0.]),
                  tol=tol,max_nodes=30000)
    rr=np.linspace(0,L,20001); yy=sol.sol(rr); f,fp,m,sigma,z=yy; w=sol.p[0]
    F,U,T,D,rho,pr,pt,mp,Fp,sp=quantities(rr,yy,w,kappa)
    G=kappa/(8*np.pi)
    ADM=m[-1]/G
    komar=simpson(4*np.pi*rr*rr*sigma*(rho+pr+2*pt),x=rr)
    proper=simpson(4*np.pi*rr*rr*rho/np.sqrt(F),x=rr)
    charge=simpson(8*np.pi*w*rr*rr*f*f/(sigma*F),x=rr)
    N=sigma*np.sqrt(F)
    exterior_index=np.searchsorted(rr,20.)
    rtest=rr[exterior_index]
    clock_mass=(1-N[exterior_index]**2)*rtest/(2*G)
    qdens=8*np.pi*w*rr*rr*f*f/(sigma*F)
    qcum=cumulative_trapezoid(qdens,rr,initial=0)
    r99=np.interp(.99*Q,qcum,rr)
    # Hydrostatic conservation is a check on the same matter solution.
    # Differentiate pr from spline variables analytically, not via the field equation for fp'.
    yprime=sol.sol(rr,1); fpp=yprime[1]
    Tp=T*(-2*sp-Fp/F)+2*w*w*f*fp/(sigma*sigma*F)
    Dp=Fp*fp*fp+2*F*fp*fpp
    Up=(2*f-8*f**3+6*f**5)*fp
    prp=Tp+Dp-Up
    rhs=-(rho+pr)*(sp+Fp/(2*F))+2*np.divide(pt-pr,rr,out=np.zeros_like(rr),where=rr>0)
    hydro=float(np.max(np.abs(prp[1:]-rhs[1:])))
    result=dict(Q=Q,kappa=kappa,G=G,L=L,tol=tol,success=bool(sol.success),
       message=sol.message,nodes=len(sol.x),max_residual=float(max(sol.rms_residuals)),
       omega=float(w),amplitude=float(f[0]),ADM=float(ADM),Komar=float(komar),
       proper_matter_energy=float(proper),charge=float(charge),r99=float(r99),
       compactness_2GM_r99=float(2*m[-1]/r99),N_center=float(N[0]),min_F=float(min(F)),
       central_local_frequency=float(w/N[0]),clock_mass_r20=float(clock_mass),
       anisotropy_max=float(np.max(pr-pt)),hydro_residual_max=hydro,
       mass_komar_relative_difference=float((komar-ADM)/ADM),
       f_at_r20=float(f[exterior_index]))
    return sol,result


def main():
    rows=[]; seeds={}
    for Q in [100,500]:
        prev=None
        for kappa in [1e-6,.001,.01,.03,.1]:
            sol,row=solve(Q,kappa,prev)
            rows.append(row); print(json.dumps(row),flush=True)
            if not sol.success:break
            prev=sol; seeds[(Q,kappa)]=sol
    for Q in [100,500]:
        sol,row=solve(Q,.03,seeds[(Q,.03)],L=60,tol=2e-8)
        row['check']='larger_domain'; rows.append(row); print(json.dumps(row),flush=True)
    # Fixed-theory first-law check on neighbouring charges, dM/dQ=omega.
    nearby=[]
    for Q in [99.9,100.1]:
        sol,row=solve(Q,.03,seeds[(100,.03)],L=60,tol=2e-8)
        row['check']='charge_derivative';rows.append(row);nearby.append(row)
    firstlaw=(nearby[1]['ADM']-nearby[0]['ADM'])/.2
    check=dict(check='first_law',dM_dQ=firstlaw,
               omega_reference=next(x['omega'] for x in rows if x['Q']==100 and x.get('check')=='larger_domain'))
    rows.append(check);print(json.dumps(check),flush=True)
    Path(__file__).with_name('einstein_qball_results.json').write_text(json.dumps(rows,indent=2)+'\n')


if __name__=='__main__':main()
