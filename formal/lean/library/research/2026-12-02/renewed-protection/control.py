from pathlib import Path
from itertools import product
from fractions import Fraction as F
import numpy as np
exec((Path(__file__).parents[1]/'retained-contact'/'control.py').read_text().split('D=list(map(F,')[0])
D=list(map(F,[-2,-1,0,1,2]));count=0;eq=0
for p,d,k,c,r in product(D,repeat=5):
 k=abs(k);C=p*p/2+abs(c);R=k*d*d/2+abs(r);H=C+R
 lhs=(p*k*d)**2;bound=4*k*C*R
 assert lhs<=bound<=k*H*H
 eq+=lhs==bound;count+=1
print('EXACT',count,'split equality',eq,flush=True)
for N in [8,32,128]:
 t,y,c,b,E,e=run(N,.1,tol=2e-12)
 q=y[1];p=y[4];d=y[6]-q;J=-p*.1*d
 assert max(J*J-4*.1*c*b)<1e-10
 assert max(abs(J))<=E*np.sqrt(.1)+1e-10
 print('RUN',N,'max_energy_error',e,'q_min_after_2',min(q[80:]),'max_flux',max(abs(J)),flush=True)
 if N==32:
  _,y2,c2,b2,*_=run(N,.1,tol=2e-10)
  print('REFINE',max(abs(q-y2[1])),max(abs(b-b2)),flush=True)
 for step in [1,4,20,40,80,160]:
  idx=list(range(80,len(t),step))
  if idx[-1]!=len(t)-1:idx.append(len(t)-1)
  i=np.array(idx[:-1]);j=np.array(idx[1:]);dt=t[j]-t[i]
  Q=q[i]+q[j]>np.sqrt(2*E)*dt
  R=(q[i]>0)&(b[i]+b[j]>2*(E-.25)+E*np.sqrt(.1)*dt)
  S=Q|R
  for a,z in zip(i[S],j[S]):
   assert np.min(q[a:z+1])>0
  l=np.where(S,dt,0);best=cur=0.
  for good,w in zip(S,dt):
   cur=cur+w if good else 0.;best=max(best,cur)
  print('GRID',N,step*.025,'q_only',int(sum(Q&~R)),'energy_only',int(sum(R&~Q)),'both',int(sum(Q&R)),'uncert',int(sum(~S)),'covered',sum(l),'longest',best,flush=True)
print('PASS',flush=True)
