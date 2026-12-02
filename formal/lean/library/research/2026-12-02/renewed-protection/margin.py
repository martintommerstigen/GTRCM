from pathlib import Path
import numpy as np
exec((Path(__file__).parents[1]/'retained-contact'/'control.py').read_text().split('D=list(map(F,')[0])
for N in [8,32,128]:
 t,y,c,b,E,e=run(N,.1,tol=2e-12)
 for step in [1,4]:
  idx=list(range(80,len(t),step))
  i=np.array(idx[:-1]);j=np.array(idx[1:]);dt=t[j]-t[i]
  m=(y[1,i]+y[1,j]-np.sqrt(2*E)*dt)/2
  print(N,'spacing',step*.025,'min admissible equal endpoint error (strict)',min(m),'positive cells',sum(m>0),flush=True)
