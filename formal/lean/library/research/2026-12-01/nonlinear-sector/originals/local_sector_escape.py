"""Local invariant-sector escape from the prior restricted theorem.
Chosen canonical graph model; no GTRCM GEN or physical gravity claim.
"""
import json
import numpy as np
from scipy.integrate import solve_ivp

def main():
    n=32
    # B maps edge variables to node balances; every column sums to zero.
    B=np.eye(n)-np.roll(np.eye(n),1,axis=0)
    L=B@B.T
    kappa,K,g,m=1.,1.,.6,1.
    effective=kappa-g*g/K
    assert effective>0 and np.max(abs(np.ones(n)@B))==0
    rho=np.zeros(n);rho[0]=1;rho[n//2]=-1
    phi_star=np.linalg.pinv(L)@rho/kappa
    assert max(abs(kappa*L@phi_star-rho))<1e-12
    # No projector in the local equations. Mean p=0 is an invariant initial condition.
    def forced_rhs(t,y):
        phi,p=y.reshape(2,n)
        return np.r_[p,-kappa*L@phi+rho]
    y0=np.r_[np.zeros(n),np.zeros(n)]
    sol=solve_ivp(forced_rhs,(0,30),y0,method='DOP853',rtol=1e-11,atol=1e-13,
                  t_eval=np.linspace(0,30,1001))
    assert sol.success
    ph,p=sol.y[:n],sol.y[n:]
    h=.5*np.sum(p*p,axis=0)+.5*kappa*np.sum(ph*(L@ph),axis=0)-rho@ph
    forced={'mean_phi_error':float(max(abs(ph.mean(axis=0)))),
            'energy_error':float(max(abs(h-h[0]))),
            'static_residual':float(max(abs(kappa*L@phi_star-rho)))}
    # Reciprocal dynamic source z, with rho=g Bz, j=-g pz/m.
    def rhs(t,y):
        phi,p,z,pz=y.reshape(4,n)
        return np.r_[p,-kappa*L@phi+g*B@z,pz/m,-K*z+g*B.T@phi]
    y0=np.zeros(4*n);y0[2*n]=1
    sol=solve_ivp(rhs,(0,100),y0,method='DOP853',rtol=1e-11,atol=1e-13,
                  t_eval=np.linspace(0,100,2001))
    assert sol.success
    ph,p,z,pz=sol.y.reshape(4,n,-1)
    h=.5*np.sum(p*p,axis=0)+.5*kappa*np.sum(ph*(L@ph),axis=0)
    h+=.5*np.sum(pz*pz,axis=0)/m+.5*K*np.sum(z*z,axis=0)-g*np.sum(ph*(B@z),axis=0)
    complete=.5*np.sum(p*p,axis=0)+.5*np.sum(pz*pz,axis=0)/m
    complete+=.5*K*np.sum((z-g/K*B.T@ph)**2,axis=0)+.5*effective*np.sum(ph*(L@ph),axis=0)
    sources=g*B@z
    assert max(abs(h-complete))<1e-12
    assert max(abs(h-h[0]))<1e-8
    dynamic={'energy_error':float(max(abs(h-h[0]))),
             'mean_phi_error':float(max(abs(ph.mean(axis=0)))),
             'net_source_error':float(max(abs(sources.sum(axis=0)))),
             'square_completion_error':float(max(abs(h-complete)))}
    rows=[]
    for N in (32,64,128,256,512):
        wave=2*np.pi/N;lam=4*np.sin(wave/2)**2
        a=kappa*lam+K/m;product=(kappa*K-g*g)*lam/m
        plus=(a+np.sqrt(a*a-4*product))/2
        minus=product/plus
        rows.append({'N':N,'phase_speed':float(np.sqrt(minus)/wave),
                     'expected_limit':float(np.sqrt(effective)),
                     'squared_optical_frequency':float(plus)})
    # Exact static response to a balanced test force after minimizing z.
    v=np.cos(2*np.pi*np.arange(n)/n)
    q=np.linalg.pinv(effective*L)@v
    zz=g/K*B.T@q
    residual=max(max(abs(kappa*L@q-g*B@zz-v)),max(abs(K*zz-g*B.T@q)))
    assert residual<1e-10
    print(json.dumps({'forced_scalar':forced,'closed_reciprocal':dynamic,
        'dispersion':rows,'static_coupled_residual':float(residual),
        'effective_stiffness':effective,
        'limitation':'sources are signed divergences; compact edge organization has zero net monopole; topology and laws assumed'},indent=2))

if __name__=='__main__':main()
