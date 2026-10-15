"""Conditional 3D Q-ball + scalar-backreaction audit; c*=1.
K is a chosen field stiffness, not a measured gravitational constant.
Flat completion: Lq=K/2 (dq)^2.
Scale completion: Lq=K/2 exp(-2q)(dq)^2, canonical h=exp(-q).
No time-evolution stability claim is made by this boundary-value solver.
"""
import json
import numpy as np
from scipy.integrate import solve_bvp, simpson, cumulative_trapezoid
from pathlib import Path


def solve(Q,K,kind='flat',qinf=0.,radius=40.,tol=1e-7,previous=None):
    r=np.linspace(0,radius,1400)
    if previous is None:
        a,R,w=(1.188,2.079,.708) if Q==100 else (1.308,3.469,.629)
        f=a*np.exp(-r*r/(2*R*R)); fp=-r/R**2*f
        q=qinf+Q/(4*np.pi*K*np.sqrt(r*r+R*R))
        qp=-Q*r/(4*np.pi*K*(r*r+R*R)**1.5)
        if K>1e10: q[:]=qinf; qp[:]=0
        h, hp=(q,qp) if kind=='flat' else (np.exp(-q),-np.exp(-q)*qp)
        z=cumulative_trapezoid(8*np.pi*w*np.exp(-2*q)*r*r*f*f,r,initial=0)
        z*=Q/z[-1]
        y=np.array([f,fp,h,hp,z]); p=[w]
    else:
        y=previous.sol(r); p=previous.p
    def fun(r,y,p):
        f,fp,h,hp,z=y; w=p[0]
        if kind=='flat':
            aa=np.exp(-2*h); bb=aa*aa
            fpp=2*hp*fp+aa*(f-4*f**3+3*f**5)-w*w*f
            hpp=(2*aa*(w*w*f*f-fp*fp)-4*bb*(f*f-2*f**4+f**6))/K
        else:
            aa=h*h; bb=aa*aa
            fpp=-2*hp/h*fp+aa*(f-4*f**3+3*f**5)-w*w*f
            hpp=(-2*h*(w*w*f*f-fp*fp)+4*h**3*(f*f-2*f**4+f**6))/K
        return np.array([fp,fpp,hp,hpp,8*np.pi*w*aa*r*r*f*f])
    hinf=qinf if kind=='flat' else np.exp(-qinf)
    def bc(ya,yb,p):
        return np.array([ya[1],ya[3],ya[4],yb[0],yb[3]+(yb[2]-hinf)/radius,yb[4]-Q])
    sol=solve_bvp(fun,bc,r,y,p=p,S=np.diag([0.,-2.,0.,-2.,0.]),tol=tol,max_nodes=25000)
    rr=np.linspace(0,radius,16001); f,fp,h,hp,z=sol.sol(rr); w=sol.p[0]
    aa=np.exp(-2*h) if kind=='flat' else h*h
    integ=lambda v:float(simpson(4*np.pi*rr*rr*v,x=rr))
    T=integ(aa*w*w*f*f); D=integ(aa*fp*fp)
    V=integ(aa*aa*(f*f-2*f**4+f**6))
    Finner=integ(.5*K*hp*hp)
    Ftail=2*np.pi*K*radius*(h[-1]-hinf)**2
    F=Finner+Ftail; E=T+D+V+F
    # For flat q: sigma integrated is S. For canonical h, asymptotic q response is h_inf times canonical flux.
    Svolume=-2*T+2*D+4*V
    Sflux=(1 if kind=='flat' else hinf)*4*np.pi*K*radius*(hinf-h[-1])
    if kind=='flat': Sflux=-Sflux
    Sout=E-2*F if kind=='flat' else E
    qcenter=float(h[0]) if kind=='flat' else float(-np.log(h[0]))
    out=dict(Q=Q,K=K,kind=kind,qinf=qinf,radius=radius,tol=tol,
      success=bool(sol.success),message=sol.message,nodes=len(sol.x),max_residual=float(max(sol.rms_residuals)),
      omega=float(w),qcenter=qcenter,amplitude=float(f[0]),T=T,D=D,V=V,F=F,Ftail=Ftail,E=E,
      charge=integ(2*w*aa*f*f),S_matter=Svolume,S_flux=float(Sflux),S_identity=Sout,
      response_ratio=float(Sflux/E),virial=-3*T+D+3*V+F,
      tail_f=float(f[-1]),min_canonical_h=float(min(h)) if kind=='scale' else None)
    return sol,out

def main():
    rows=[]; solutions={}
    for kind in ['flat','scale']:
      for Q in [100,500]:
        prev=None
        for K in [1e12,1000,300,100,30]:
          sol,row=solve(Q,K,kind,previous=prev)
          print(json.dumps(row),flush=True); rows.append(row)
          if not sol.success: break
          prev=sol; solutions[(kind,Q,K)]=sol
    # Independent far-boundary/refinement and finite difference tests at Q=100,K=100.
    for kind in ['flat','scale']:
      seed=solutions[(kind,100,100)]
      for radius,tol in [(60.,2e-8)]:
        sol,row=solve(100,100,kind,radius=radius,tol=tol,previous=seed)
        row['check']='larger_domain'; rows.append(row); print(json.dumps(row),flush=True)
      vals=[]
      for qi in [-.001,.001]:
        sol,row=solve(100,100,kind,qinf=qi,radius=60.,tol=2e-8,previous=seed)
        row['check']='qinf_derivative'; rows.append(row); vals.append(row)
      derivative=-(vals[1]['E']-vals[0]['E'])/.002
      print(json.dumps(dict(check='finite_difference',kind=kind,minus_dE_dqinf=derivative)),flush=True)
      rows.append(dict(check='finite_difference',kind=kind,minus_dE_dqinf=derivative))
    Path(__file__).with_name('results.json').write_text(json.dumps(rows,indent=2)+'\n')
if __name__=='__main__':main()
