import numpy as np
from scipy.integrate import solve_ivp
from scipy.signal import find_peaks
from scipy.linalg import eigh
from itertools import combinations
from math import comb
import json
def setup(N,p,delta):
    g=np.sqrt(1+delta)
    B=np.eye(N)-np.roll(np.eye(N),1,axis=0)
    D=B.T
    a=max(delta,0)**(1/(p-2))
    s=a*(-1.)**np.arange(N)
    phi=np.linalg.lstsq(D,s,rcond=None)[0]
    z=g*s
    q=np.r_[phi,z]
    t=1+(p-1)*s**(p-2)
    H=np.block([[B@np.diag(t)@D,-g*B],[-g*D,np.eye(N)]])
    def grad(q):
        s=D@q[:N]; z=q[N:]
        return np.r_[B@(s+s**(p-1)-g*z), z-g*s]
    def pot(q):
        s=D@q[:N];z=q[N:]
        return np.sum(.5*s*s+.5*z*z-g*s*z+s**p/p)
    return g,B,D,q,H,grad,pot
def measure(N,p,delta):
    g,B,D,q,H,grad,pot=setup(N,p,delta)
    assert np.max(np.abs(grad(q)))<1e-10
    assert np.linalg.norm(B@q[N:]) >= 0
    assert abs(np.sum(g*B@q[N:]))<1e-10
    vals=eigh(H,eigvals_only=True,subset_by_index=[0,2])
    assert abs(vals[0])<1e-9 and vals[1]>0
    ell=4*np.sin(np.pi/N)**2
    slope=vals[1]/ell # optical gap squared=1
    return slope
rows=[]
for d in (.05,.1,.2,.4):
    errors=[]
    for N in (16,32,64,128,256):
        base=measure(N,4,-d); assert abs(base-measure(N,6,-d))<1e-10
        r4=measure(N,4,d)/base; r6=measure(N,6,d)/base
        err=max(abs(r4/2-1),abs(r6/4-1))
        errors.append(err)
        rows.append(dict(d=d,N=N,r4=r4,r6=r6,error=err))
    assert errors[-1]<.005 and all(x>y for x,y in zip(errors,errors[1:]))
    print('refinement',rows[-1],flush=True)
# independent static response and full nonlinear dynamics
def evolution(q,H,grad,pot,v0,T,t_eval,rtol=2e-10):
    n=len(q);init=np.r_[q,v0]
    def f(t,y):return np.r_[y[n:],-grad(y[:n])]
    sol=solve_ivp(f,(0,T),init,t_eval=t_eval,method='DOP853',rtol=rtol,atol=rtol/50)
    assert sol.success
    E=np.array([pot(x[:n])+.5*np.dot(x[n:],x[n:]) for x in sol.y.T])
    drift=np.max(np.abs(E-E[0]));assert drift<1e-7
    return sol,drift
dyn=[]
for p in (4,6):
    N=16;d=.2
    g,B,D,q,H,grad,pot=setup(N,p,d)
    assert np.linalg.norm(grad(np.zeros(2*N)))==0
    rng=np.random.default_rng(20261201)
    seed=rng.normal(size=2*N)*1e-4
    sol,drift=evolution(seed,H,grad,pot,np.zeros(2*N),80,np.linspace(0,80,1601))
    rms=np.sqrt(np.mean((D@sol.y[:N])**2,axis=0))
    assert rms.max()>.05
    first=sol.t[np.flatnonzero(rms>.05)[0]]
    # solve an independent node load; compare to Schur complement prediction
    f=np.cos(2*np.pi*np.arange(N)/N);f/=np.linalg.norm(f)
    force=np.r_[f,np.zeros(N)]
    resp=np.linalg.pinv(H,rcond=1e-12)@force
    ell=4*np.sin(np.pi/N)**2
    comp=force@resp;expected=1/((p-2)*d*ell)
    assert abs(comp/expected-1)<1e-9
    vals,vecs=eigh(H);a=vecs[:,1];omega=np.sqrt(vals[1])
    optical=np.r_[np.zeros(N),np.ones(N)/np.sqrt(N)]
    assert np.linalg.norm(H@optical-optical)<1e-9
    T=12*2*np.pi/omega
    sol2,drift2=evolution(q+1e-4*(a+optical),H,grad,pot,np.zeros(2*N),T,np.linspace(0,T,18001))
    def freq(mode):
        y=mode@(sol2.y[:2*N]-q[:,None])
        ix,_=find_peaks(y,prominence=5e-5)
        assert len(ix)>5
        return 2*np.pi/np.mean(np.diff(sol2.t[ix]))
    actual=freq(a)/freq(optical)
    assert abs(actual/omega-1)<.01
    row=dict(p=p,first_threshold=float(first),max_rms=float(rms.max()),energy_drift=float(drift),static_compliance=float(comp),frequency_ratio=float(actual),predicted_ratio=float(omega),oscillation_energy_drift=float(drift2),source_sum=float(np.sum(g*B@q[N:])))
    dyn.append(row);print('dynamics',row,flush=True)
# explicit equal-energy patterns with different ordering and identical Hessian
N=8;d=.2
for p in (4,6):
    g,B,D,q,H,grad,pot=setup(N,p,d)
    a=d**(1/(p-2));s=np.r_[np.ones(N//2),-np.ones(N//2)]*a
    q2=np.r_[np.linalg.lstsq(D,s,rcond=None)[0],g*s]
    assert np.linalg.norm(grad(q2))<1e-10
    assert abs(pot(q)-pot(q2))<1e-10
    assert np.linalg.norm(g*B@(q[N:]-q2[N:]))>1e-4
    print('degeneracy',p,'balanced sign patterns',comb(N,N//2),'source difference',np.linalg.norm(g*B@(q[N:]-q2[N:])),flush=True)
with open('results.json','w') as f:json.dump(dict(refinement=rows,dynamics=dyn),f,indent=2)
print('ALL SYNTHETIC CONTROLS PASSED',flush=True)
