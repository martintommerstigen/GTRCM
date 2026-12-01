import numpy as np
rng=np.random.default_rng(20261201)
for n in (3,5,8):
 for _ in range(100):
  p,c,v,w=rng.normal(size=(4,n,n,n))
  lap=lambda q:sum(np.roll(q,1,i)+np.roll(q,-1,i)-2*q for i in range(3))
  g=.4
  fp=lap(p)-p*(p*p-1)-g*c*c/2
  fc=lap(c)-(1+g*p)*c-c**3
  grad=lambda q,u:sum(np.mean((np.roll(q,-1,i)-q)*(np.roll(u,-1,i)-u)) for i in range(3))
  dchi=np.mean(w*fc+(1+g*p)*c*w+c**3*w+g*v*c*c/2)+grad(c,w)
  dphi=np.mean(v*fp+p*(p*p-1)*v)+grad(p,v)
  exchange=np.mean(g*v*c*c/2)
  assert abs(dchi-exchange)<1e-12 and abs(dphi+exchange)<1e-12
print('300 independent instantaneous lattice energy-exchange checks PASS')
