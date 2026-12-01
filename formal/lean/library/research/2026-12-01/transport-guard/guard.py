import ast, pathlib, numpy as np, json
from scipy.integrate import solve_ivp
src=pathlib.Path('../phase-transport/transport.py').read_text()
tree=ast.parse(src)
node=next(n for n in tree.body if isinstance(n,ast.FunctionDef) and n.name=='model')
d=5/36;B=7/1296
exec(compile(ast.Module(body=[node],type_ignores=[]),'prior model','exec'))
def longest(mask,dt):
 a=np.flatnonzero(mask & ~np.r_[False,mask[:-1]])
 b=np.flatnonzero(mask & ~np.r_[mask[1:],False])
 return float(max(b-a+1)*dt) if len(a) else 0.
def run(n,k,v,rtol=2e-11):
 f,en,y=model(n,k)
 y[3+n:5+n]=v
 t=np.linspace(0,400,8001);dt=t[1]-t[0]
 sol=solve_ivp(f,(0,400),y,t_eval=t,method='DOP853',rtol=rtol,atol=rtol/100)
 assert sol.success
 ec,ch=en(sol.y);energy=ec+ch.sum(axis=0);E=energy[0]
 assert max(abs(energy-E))<1e-7
 L=np.sqrt(k)*(E+25/1296)
 s=sol.y[0];outside=s*s>1/6
 out=outside[:-1]&outside[1:];inside=~outside[:-1]&~outside[1:]
 ix=np.flatnonzero(outside)
 row={'n':n,'k':k,'v':v,'first':float(t[ix[0]]) if len(ix) else None,'drift':float(max(abs(energy-E))),'E':float(E),'L':float(L)}
 for m in (0,4):
  r=ch[m:].sum(axis=0)
  mask=np.minimum(r[:-1],r[1:])>E-B+L*dt/2+1e-6
  row[str(m)]={'longest_outside':longest(mask&out,dt),'longest_inside':longest(mask&inside,dt),'guard_fraction':float(mask.mean()),'min_margin_after_20':float(np.min(r[t>=20]-(E-B)))}
 print(row,flush=True)
 return row,sol.y[0]
rows=[]
for n in (8,32,128,512):
 for k in (.1,.4,1.):
  r,s=run(n,k,.15);rows.append(r)
  if n==32 and k==.1:base=s
for n in (32,128):
 for k in (.1,.4):
  for v in (.08,.10,.20):
   r,_=run(n,k,v);rows.append(r)
ref,s=run(32,.1,.15,2e-13)
err=float(max(abs(base-s))); print('refinement difference in s',err)
json.dump({'rows':rows,'refined':ref,'difference_s':err},open('results.json','w'),indent=2)
