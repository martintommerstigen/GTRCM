import numpy as np
from scipy.integrate import solve_ivp
import json
d=5/36; B=7/1296
def model(n,k,degenerate=False):
 w=np.full(n,1.5) if degenerate else .2+2.6*(np.arange(n)+.5)/max(1,n)
 c=np.sqrt(k/max(1,n))/w
 def energies(y):
  s,z,x=y[:3]; q=y[3:3+n]; vs,vz,vx=y[3+n:6+n]; p=y[6+n:]
  r=q-c.reshape((-1,)+(1,)*(q.ndim-1))*s
  eb=.5*np.sum(p*p+w.reshape((-1,)+(1,)*(q.ndim-1))**2*r*r,axis=0)
  ec=.5*(vs*vs+vz*vz+vx*vx+(z-s)**2+x*x)+d*s*s/2+s**4/4+s**6/6-x*s*s
  return ec,eb
 def f(t,y):
  s,z,x=y[:3]; q=y[3:3+n]; v=y[3+n:]; f=w*w*(q-c*s)
  return np.r_[v,z-s-d*s-s**3-s**5+2*x*s+c@f,s-z,s*s-x,-f]
 y=np.r_[.02,.02,0,c*.02,.15,.15,0,np.zeros(n)]
 return f,energies,y
def run(n,k,degenerate=False,rtol=2e-10):
 f,en,y=model(n,k,degenerate)
 t=np.linspace(0,200,10001)
 sol=solve_ivp(f,(0,200),y,t_eval=t,method='DOP853',rtol=rtol,atol=rtol/100)
 assert sol.success
 ec,eb=en(sol.y); E=ec+eb; drift=max(abs(E-E[0]))
 assert drift<1e-7 and min(eb)>=0
 assert np.all(ec[sol.y[0]**2>=1/6] >= -25/1296-1e-10)
 outside=sol.y[0]**2>1/6; ix=np.flatnonzero(outside); large=np.flatnonzero(sol.y[0]**2>5/6)
 r=np.flatnonzero(~outside & (np.arange(len(t))>ix[0])) if len(ix) else []
 starts=np.flatnonzero(outside & ~np.r_[False,outside[:-1]])
 ends=np.flatnonzero(outside & ~np.r_[outside[1:],False])
 longest=max(t[ends]-t[starts]) if len(starts) else 0.
 row=dict(n=n,k=k,degenerate=degenerate,first=float(t[ix[0]]) if len(ix) else None,large=float(t[large[0]]) if len(large) else None,return_at=float(t[r[0]]) if len(r) else None,longest=float(longest),fraction=float(np.mean(outside[ix[0]:])) if len(ix) else 0.,max_bath=float(max(eb)),min_core=float(min(ec)),outside_core_below_barrier=float(np.mean(outside & (ec<B))),drift=float(drift))
 print(row,flush=True)
 return row
rows=[run(0,0)]+[run(n,k) for n in (1,8,32,128) for k in (.05,.15,.4)]
rows.append(run(32,.15,True))
ref=run(32,.15,rtol=2e-12)
base=next(r for r in rows if r['n']==32 and r['k']==.15 and not r['degenerate'])
assert (ref['first'] is None)==(base['first'] is None)
if ref['first'] is not None: assert abs(ref['first']-base['first'])<=.021
f,en,y=model(32,.15)
end=solve_ivp(f,(0,20),y,method='DOP853',rtol=1e-12,atol=1e-14).y[:,-1]
end[35:]*=-1
back=solve_ivp(f,(0,20),end,method='DOP853',rtol=1e-12,atol=1e-14).y[:,-1]
y[35:]*=-1
err=np.max(np.abs(back-y));assert err<1e-6
print('reversal error',err)
json.dump(dict(rows=rows,refined=ref,reversal_error=float(err)),open('results.json','w'),indent=2)
print('LOCKED CHECKS PASSED')
