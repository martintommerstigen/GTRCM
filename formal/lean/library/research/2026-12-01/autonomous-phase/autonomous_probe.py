import numpy as np
from scipy.integrate import solve_ivp
import json
d=5/36; barrier=7/1296
def V(q,feedback=True):
 s,z,x=q
 return .5*(z-s)**2+d*s*s/2+s**4/4+s**6/6+x*x/2-(x*s*s if feedback else 0)
def F(t,y,feedback=True):
 s,z,x,vs,vz,vx=y
 return [vs,vz,vx,-(s-z+d*s+s**3+s**5-(2*x*s if feedback else 0)),s-z,-x+(s*s if feedback else 0)]
def run(label,vel,feedback=True,origin=False,rtol=1e-10,n=10001):
 q0=np.zeros(3) if origin else np.array([.02,.02,0.])
 y0=np.r_[q0,vel]
 sol=solve_ivp(lambda t,y:F(t,y,feedback),(0,100),y0,t_eval=np.linspace(0,100,n),method='DOP853',rtol=rtol,atol=rtol/100)
 assert sol.success
 s,z,x,vs,vz,vx=sol.y
 E=.5*(vs*vs+vz*vz+vx*vx)+V(sol.y[:3],feedback)
 Hx=.5*(x*x+vx*vx)
 drift=np.max(np.abs(E-E[0]))
 assert drift<1e-8
 cross=np.flatnonzero(s*s>1/6)
 coupl=np.flatnonzero(x>5/72)
 large=np.flatnonzero(s*s>5/6)
 after_return=bool(len(cross) and np.any(s[cross[0]:]**2<1/6))
 row=dict(label=label,E=float(E[0]),ratio=float(E[0]/barrier),cross=float(sol.t[cross[0]]) if len(cross) else None,threshold=float(sol.t[coupl[0]]) if len(coupl) else None,large=float(sol.t[large[0]]) if len(large) else None,returned=after_return,max_s2=float(max(s*s)),max_x=float(max(x)),max_Hx=float(max(Hx)),drift=float(drift))
 if feedback and E[0]<barrier: assert not len(cross)
 print(row,flush=True)
 return row
rows=[run(str(v),[v,v,0]) for v in [0,.02,.04,.06,.08,.10,.15,.20,.30,.40,.60]]
assert any(r['cross'] is not None for r in rows)
orig=run('origin',[0,0,0],origin=True);assert orig['max_s2']==0
control=run('no feedback',[.15,.15,0],False);assert control['cross'] is None
equal=[run('energy channel '+str(i),np.eye(3)[i]*.3) for i in range(3)]
assert max(r['E'] for r in equal)-min(r['E'] for r in equal)<1e-14
ref=run('refined .15',[.15,.15,0],rtol=1e-12,n=20001)
base=next(r for r in rows if r['label']=='.15' or r['label']=='0.15')
assert (ref['cross'] is None)==(base['cross'] is None)
if ref['cross'] is not None: assert abs(ref['cross']-base['cross'])<=.011
with open('results.json','w') as f:json.dump(rows+[orig,control]+equal+[ref],f,indent=2)
print('ALL LOCKED CONTROLS PASSED')
