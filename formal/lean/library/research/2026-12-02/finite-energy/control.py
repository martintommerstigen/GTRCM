import numpy as np
from scipy.integrate import quad
from fractions import Fraction as F
from math import pi,sqrt
cases=[('A',[F(1)],[F(1)]),('B',[F(1,5),F(4,5)],[F(1,2),F(2)])]
T=2*pi/sqrt(2)
for name,aa,ww in cases:
    S=sum(aa); W=sum(a/w**2 for a,w in zip(aa,ww))
    assert S==W==1
    a=np.array(aa,float); w=np.array(ww,float); c=w*np.sqrt(a)
    K=np.diag(np.r_[sum(a),w*w]); K[0,1:]=-c; K[1:,0]=-c
    lam,U=np.linalg.eigh(K); assert min(lam)>-1e-12
    om=np.sqrt(np.maximum(lam,0)); om[lam<1e-12]=0
    h=U[0,:]
    def state(t):
        x=U@(h*t*np.sinc(om*t/pi))
        v=U@(h*np.cos(om*t))
        dv=-K@x
        E=np.sum((v[1:]**2+w*w*(x[1:]-c*x[0]/w**2)**2)/2)
        return x,v,dv,E
    def f(t):return state(t)[1][0]
    def g(t):return state(t)[2][0]
    x,v,dv,E=state(T)
    Q=sum(ai/2*(quad(lambda t:f(t)*np.cos(wi*(T-t)),0,T,epsabs=1e-12)[0]**2+quad(lambda t:f(t)*np.sin(wi*(T-t)),0,T,epsabs=1e-12)[0]**2) for ai,wi in zip(a,w))
    L=quad(lambda t:abs(f(t)),0,T,epsabs=1e-10,limit=300)[0]
    V=abs(f(0))+abs(f(T))+quad(lambda t:abs(g(t)),0,T,epsabs=1e-10,limit=300)[0]
    err=max(abs(state(t)[3]+state(t)[1][0]**2/2-0.5) for t in np.linspace(0,4*T,801))
    assert err<1e-12 and abs(Q-E)<1e-12 and E<=min(L*L/2,V*V/2)+1e-12
    if name=='A': assert E<1e-24 and abs(v[0]-1)<1e-12
    else: assert E>0.01
    print(name,'S',S,'W',W,'T',T,'Eint',E,'Fourier',Q,'collective energy',v[0]**2/2,'energy_error',err,'bounds',L*L/2,V*V/2)
print('PASS autonomous controls')
