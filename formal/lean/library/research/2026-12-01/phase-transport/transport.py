import numpy as np,json
from scipy.integrate import solve_ivp
d=5/36; B=7/1296
def model(n,k):
 def en(y):
  s,z,x=y[:3];q=y[3:3+n];vs,vz,vx=y[3+n:6+n];p=y[6+n:]
  dif=np.diff(np.concatenate([s[None,...],q],axis=0),axis=0)
  core=.5*(vs*vs+vz*vz+vx*vx+(z-s)**2+x*x)+d*s*s/2+s**4/4+s**6/6-x*s*s
  chain=.5*(p*p+k*dif*dif)
  return core,chain
 def f(t,y):
  s,z,x=y[:3];q=y[3:3+n];v=y[3+n:];f=k*np.diff(np.r_[s,q])
  back=f[0] if n else 0
  return np.r_[v,z-s-d*s-s**3-s**5+2*x*s+back,s-z,s*s-x,np.diff(np.r_[f,0.])]
 y=np.r_[.02,.02,0,np.full(n,.02),.15,.15,0,np.zeros(n)]
 return f,en,y
def run(n,k,rtol=2e-10):
 f,en,y=model(n,k)
 ts=np.linspace(0,400,8001)
 sol=solve_ivp(f,(0,400),y,t_eval=ts,method='DOP853',rtol=rtol,atol=rtol/100)
 assert sol.success
 ec,chain=en(sol.y); E=ec+chain.sum(axis=0)
 drift=max(abs(E-E[0]));assert drift<1e-7
 s=sol.y[0];out=s*s>1/6; ix=np.flatnonzero(out)
 ret=np.flatnonzero(~out & (np.arange(len(ts))>ix[0])) if len(ix) else []
 starts=np.flatnonzero(out & ~np.r_[False,out[:-1]])
 ends=np.flatnonzero(out & ~np.r_[out[1:],False])
 longest=max(ts[ends]-ts[starts]) if len(starts) else 0.
 row=dict(n=n,k=k,first=float(ts[ix[0]]) if len(ix) else None,return_at=float(ts[ret[0]]) if len(ret) else None,longest=float(longest),final_out=bool(out[-1]),max_far_energy=float(np.max(chain[min(4,n):].sum(axis=0))),max_chain=float(np.max(chain.sum(axis=0))),drift=float(drift))
 print(row,flush=True)
 return row,s[:601]
rows=[];pre={}
for n,k in [(0,0)]+[(n,k) for n in (8,32,128,512) for k in (.1,.4,1.)]:
 r,p=run(n,k);rows.append(r);pre[n,k]=p
for k in (.1,.4,1.):
 err=max(abs(pre[128,k]-pre[512,k]));print('prefix',k,err);assert err<1e-6
# flux: e_i=p_i²/2+k(q_i-q_prev)²/2; derivative telescopes
rng=np.random.default_rng(20261201)
for n in (1,8,32):
 for _ in range(100):
  f,en,y=model(n,.4);y=rng.normal(size=len(y));dy=f(0,y)
  q=y[3:3+n];p=y[6+n:];s=y[0];v=y[3+n];r=.4*np.diff(np.r_[s,q])
  de=p*dy[6+n:]+r*np.diff(np.r_[v,p])
  for m in range(1,n+1):
   expected=(p[m-1]*r[m] if m<n else 0)-r[0]*v
   assert abs(sum(de[:m])-expected)<1e-10
print('flux checks',100*(1+8+32))
f,en,y=model(32,.4)
end=solve_ivp(f,(0,20),y,method='DOP853',rtol=1e-12,atol=1e-14).y[:,-1];end[35:]*=-1
back=solve_ivp(f,(0,20),end,method='DOP853',rtol=1e-12,atol=1e-14).y[:,-1];y[35:]*=-1
err=max(abs(back-y));assert err<1e-6
print('reversal',err)
json.dump(dict(rows=rows,reversal_error=float(err)),open('results.json','w'),indent=2)
print('LOCKED TRANSPORT CHECKS PASSED')
