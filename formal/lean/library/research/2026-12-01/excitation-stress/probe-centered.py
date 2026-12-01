import numpy as np,json
g=.4; L=12.
def run(n,dt,kind,seedE):
 dx=L/n; a=np.arange(n)*2*np.pi/n
 c=np.cos(a)
 shape={'zero':(0,0,0),'axis':(1,0,0),'equal':(1,1,1),'unequal':(1,.2,.1)}[kind]
 ch=shape[0]*c[:,None,None]+shape[1]*c[None,:,None]+shape[2]*c[None,None,:]
 ph=np.full((n,n,n),-1.); vp=np.full_like(ph,.8); vc=np.zeros_like(ph)
 def gradpowers(q):return np.array([np.mean(((np.roll(q,-1,axis=i)-q)/dx)**2) for i in range(3)])
 def lap(q):return sum(np.roll(q,1,i)+np.roll(q,-1,i)-2*q for i in range(3))/dx**2
 def force(p,c):return lap(p)-p*(p*p-1)-g*c*c/2,lap(c)-(1+g*p)*c-c**3
 if seedE:
  A=(sum(gradpowers(ch))+.6*np.mean(ch**2))/2; B=np.mean(ch**4)/4
  ch=ch*np.sqrt(2*seedE/(A+np.sqrt(A*A+4*B*seedE)))
 def measure(p,c,v,w):
  P=gradpowers(p);C=gradpowers(c);G=(P+C)/2
  K=np.mean(v*v+w*w)/2
  U=np.mean((p*p-1)**2/4+(1+g*p)*c*c/2+c**4/4)
  E=K+sum(G)+U
  Ec=(np.mean(w*w)+sum(C))/2+np.mean((1+g*p)*c*c/2+c**4/4)
  # diagonal stress difference; full off-diagonal also computed with centered gradients
  gradp=[(np.roll(p,-1,i)-np.roll(p,1,i))/(2*dx) for i in range(3)]
  gradc=[(np.roll(c,-1,i)-np.roll(c,1,i))/(2*dx) for i in range(3)]
  M=np.array([[np.mean(gradp[i]*gradp[j]+gradc[i]*gradc[j]) for j in range(3)] for i in range(3)])
  tr=np.trace(M); anis=np.linalg.norm(M-np.eye(3)*tr/3)/tr if tr>1e-18 else 0.
  return E,Ec,anis,(K-sum(G)/3-U)/E,float(np.mean(p)),float(np.min(1+g*p)),float(np.max(1+g*p)),C.tolist(),float(np.linalg.norm(M-np.eye(3)*tr/3)/E)
 E0=measure(ph,ch,vp,vc)
 assert abs(E0[1]-seedE)<1e-12
 rows=[E0]; f,h=force(ph,ch)
 for j in range(round(120/dt)):
  vp+=dt*f/2;vc+=dt*h/2
  ph+=dt*vp;ch+=dt*vc
  f,h=force(ph,ch)
  vp+=dt*f/2;vc+=dt*h/2
  if (j+1)%round(.4/dt)==0:rows.append(measure(ph,ch,vp,vc))
 E=np.array([r[0] for r in rows]);Ec=np.array([r[1] for r in rows]);an=np.array([r[2] for r in rows]);pr=np.array([r[3] for r in rows]);pm=np.array([r[4] for r in rows])
 dr=float(max(abs(E-E[0])));assert dr<.001
 if kind=='zero':assert max(abs(Ec))==0
 if kind=='axis':assert max(max(r[7][1:]) for r in rows)<1e-20
 result=dict(n=n,dt=dt,kind=kind,seedE=seedE,energy=float(E[0]),drift=dr,peak_chi=float(max(Ec)),final_chi=float(Ec[-1]),phi_range=[float(min(pm)),float(max(pm))],mass_range=[min(r[5] for r in rows),max(r[6] for r in rows)],anis_tail=float(np.mean(an[-50:])),stress_anis_over_E_tail=float(np.mean([r[8] for r in rows[-50:]])),pressure_tail=float(np.mean(pr[-50:])),direction_powers_tail=np.mean([r[7] for r in rows[-50:]],axis=0).tolist())
 print(result,flush=True)
 return result
rows=[run(12,.04,'zero',0)]
for E in (.0001,.01):
 for kind in ('axis','equal','unequal'):rows.append(run(12,.04,kind,E))
for kind in ('axis','unequal'):rows.append(run(16,.02,kind,.01))
json.dump(rows,open('results-centered.json','w'),indent=2)
print('DONE')
