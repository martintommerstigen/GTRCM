#!/usr/bin/env python3
"""Inger Lise 2026-10-27: autonomous mobile Sigrid-type cycle + field.
REP/DER/DEM/NEG only; topology, oscillator, kinetic metric assumed.
All exact algebra in SymPy plus independent nonlinear ODE tests in scipy.
"""
import numpy as np
import sympy as S
from scipy.integrate import solve_ivp
from scipy.signal import find_peaks
from math import pi
N=8
one=S.ones(N,1)
B=S.zeros(N,N)
for e in range(N):
    B[e,e]=1
    B[(e+1)%N,e]=-1
L=B*B.T
kappa=K=w0=lam=M0=S.Integer(1)
g=S.Rational(3,5); h=S.Rational(1,5)
P0=one*one.T/N
A=h
b0=S.zeros(N,1);b0[0]=1
bp=S.zeros(N,1);bp[1]=2;bp[2]=-2
bpp=S.zeros(N,1);bpp[0]=-8;bpp[1]=4;bpp[2]=4
assert sum(bp)==sum(bpp)==0
assert b0.dot(bp)==0
assert b0.dot(bpp)==-8
alph=K-g*g/kappa
z0=A*((b0-one/N)/alph+one/N/K)
phi0=(kappa*L+P0).inv()*(g*B*z0)  # mean-zero representative
chi=z0[0]/A
J2=w0*w0+lam-2*h*z0[0]
assert J2>0
# y=(phi,z,R) full Hessian at X=0,R=1; X appended last
hy=S.zeros(2*N+1)
hy[:N,:N]=kappa*L+P0
hy[:N,N:2*N]=-g*B
hy[N:2*N,:N]=-g*B.T
hy[N:2*N,N:2*N]=K*S.eye(N)
hy[N:2*N,2*N]=-2*h*b0
hy[2*N,N:2*N]=(-2*h*b0).T
hy[2*N,2*N]=w0*w0+3*lam+3*J2-2*h*z0[0]
hyx=S.zeros(2*N+1,1)
hyx[N:2*N,0]=-h*bp
hyx[2*N,0]=-2*h*bp.dot(z0)
hxx=-h*bpp.dot(z0)
H=hy.row_join(hyx).col_join(hyx.T.row_join(S.Matrix([[hxx]])))
assert H==H.T
assert hy.det()!=0
u=-hy.inv()*hyx
assert u[-1]==0, ('radial derivative',u[-1])
assert S.simplify(hxx-(hyx.T*hy.inv()*hyx)[0])==0
assert H*(u.col_join(S.Matrix([1])))==S.zeros(2*N+2,1)
phi_prime=u[:N,0];z_prime=u[N:2*N,0]
assert z_prime == A/alph*bp
assert phi_prime==(kappa*L+P0).inv()*(g*B*z_prime)
profile_static=(phi_prime.T*phi_prime)[0]
profile_edge=(z_prime.T*z_prime)[0]
assert profile_edge==S.Rational(25,32)
print('RATIONAL α, χ, J²:',alph,chi,J2)
print('RATIONAL exact φ prime², z prime²:',profile_static,profile_edge)
print('RATIONAL source at X=0:', [str(v) for v in g*B*z0])
print('RATIONAL relaxed Schur curvature:', hxx-(hyx.T*hy.inv()*hyx)[0])

def b_np(x):
    c=np.zeros(N);c[:3]=1/3
    w=np.zeros(N);w[:3]=np.array([2,-1,-1])/3
    v=np.zeros(N);v[1:3]=[1,-1]
    return c+(1-3*x*x)/(1+3*x*x)*w+2*x/(1+3*x*x)*v

def bprime_np(x):
    w=np.zeros(N);w[:3]=np.array([2,-1,-1])/3
    v=np.zeros(N);v[1:3]=[1,-1]
    return -12*x/(1+3*x*x)**2*w + (2*(1-3*x*x)/(1+3*x*x)**2)*v

bn=np.asarray(b0,dtype=float).reshape(-1)
assert np.max(abs(b_np(0)-bn))<1e-15
assert np.max(abs(bprime_np(0)-np.asarray(bp,dtype=float).reshape(-1)))<1e-15
for t in np.linspace(-10,10,300):
    b=b_np(t)
    assert abs(sum(b)-1)<2e-15 and abs(np.dot(b,b)-1)<4e-15
assert np.max(abs(b_np(1)-np.eye(N)[1]))<5e-16
assert np.max(abs(b_np(-1)-np.eye(N)[2]))<5e-16
Lnp=np.array(L).astype(float)
Bnp=np.array(B).astype(float)
P0np=np.array(P0).astype(float)
phi00=np.asarray(phi0,dtype=float).reshape(-1)
z00=np.asarray(z0,dtype=float).reshape(-1)

def V(phi,z,R,X,tau):
    b=b_np(X)
    return (.5*float(kappa)*phi@Lnp@phi+.5*phi@P0np@phi +.5*float(K)*z@z
            -float(g)*phi@Bnp@z-float(h)*R*R*(b@z)+.5*R*R+.25*R**4
            +float(J2)/(2*R*R)+.5*tau*X*X)

def gradV(phi,z,R,X,tau):
    b=b_np(X);db=bprime_np(X)
    aphi=Lnp@phi+P0np@phi-float(g)*(Bnp@z)
    az=z-float(g)*(Bnp.T@phi)-float(h)*R*R*b
    aR=R+R**3-float(J2)/(R**3)-2*float(h)*R*(b@z)
    aX=-float(h)*R*R*(db@z)+tau*X
    return np.concatenate([aphi,az,[aR,aX]])

def numerical_H(tau,step=1e-5):
    y0=np.concatenate([phi00,z00,[1,0]])
    out=np.empty((len(y0),len(y0)))
    for j in range(len(y0)):
        e=np.zeros(len(y0));e[j]=step
        z1=y0+e;z2=y0-e
        out[:,j]=(gradV(z1[:N],z1[N:2*N],z1[-2],z1[-1],tau)-gradV(z2[:N],z2[N:2*N],z2[-2],z2[-1],tau))/(2*step)
    return out

H_np=np.array(H).astype(float)
assert np.linalg.eigvalsh(np.array(hy).astype(float)).min()>0.05
H_fd=numerical_H(0)
err=np.max(np.abs(H_np-H_fd))
print('INDEPENDENT finite difference Hessian max err:',err)
assert err<1e-8
assert np.max(np.abs(gradV(phi00,z00,1,0,0)))<1e-13

for m in (1.0,2.0,4.0):
    mdiag=np.array([1.]*N+[m]*N+[1.,1.])
    M=np.diag(mdiag)
    expected_m=float(M0+profile_static+m*profile_edge)
    tangent=np.asarray(u.col_join(S.Matrix([1])),dtype=float).reshape(-1)
    eff=tangent@M@tangent
    assert abs(eff-expected_m)<1e-12
    evals,evects=np.linalg.eigh(H_np/np.sqrt(mdiag[:,None]*mdiag[None,:]))
    assert abs(evals[0])<1e-12 and evals[1]>1e-3, (m,evals[:5])
    print('m=',m,'operational tangent mass=',eff,'next gap ω²=',evals[1])
    for tau in (1e-3,1e-4,1e-5):
        Kp=H_np.copy();Kp[-1,-1]+=tau
        vals=np.linalg.eigvalsh(Kp/np.sqrt(mdiag[:,None]*mdiag[None,:]))
        approx=tau/eff
        print('tau',tau,'exact lowest omega²',vals[0],'adiabatic predicted',approx,'relative error',vals[0]/approx-1)
        assert abs(vals[0]/approx-1)<0.018*(tau/1e-3)+1e-8

def equilibrium_at_X(X):
    bb=b_np(X)
    zb=float(A)*((bb-np.ones(N)/N)/float(alph)+np.ones(N)/N)
    ph=np.linalg.solve(Lnp+P0np,float(g)*Bnp@zb)
    return ph,zb

def run_dynamic(m,tau=1e-3,eps=0.003):
    phi,z=equilibrium_at_X(eps)
    d=2*N+2
    coords=np.concatenate([phi,z,[1.,eps]])
    vel=np.zeros(d)
    initial=np.concatenate([coords,vel,[0.]])  # internal cycle phase
    mm=np.array([1.]*N+[m]*N+[1.,1.])
    def deriv(_,u):
        q=u[:d];v=u[d:2*d];grad=gradV(q[:N],q[N:2*N],q[-2],q[-1],tau)
        return np.concatenate([v,-grad/mm,[np.sqrt(float(J2))/(q[-2]**2)]])
    horizon=1300
    tt=np.linspace(0,horizon,6501)
    sol=solve_ivp(deriv,(0,horizon),initial,method='DOP853',t_eval=tt,rtol=3e-11,atol=1e-12)
    assert sol.success
    E0=.5*np.sum(mm*initial[d:2*d]**2)+V(phi,z,1,eps,tau)
    Es=[]
    for j in range(0,len(tt),30):
        q=sol.y[:d,j];vel=sol.y[d:2*d,j]
        Es.append(.5*np.sum(mm*vel**2)+V(q[:N],q[N:2*N],q[-2],q[-1],tau))
    residual=max(abs(e-E0) for e in Es)
    xx=sol.y[d-1]
    maxima,_=find_peaks(xx,prominence=.00025)
    frequency=2*pi/np.mean(np.diff(tt[maxima])) if len(maxima)>=2 else np.nan
    vals=np.linalg.eigvalsh((H_np+np.diag([0]*(d-1)+[tau]))/np.sqrt(mm[:,None]*mm[None,:]))
    predicted=np.sqrt(vals[0])
    alpha=sol.y[2*d]
    cycles=np.mean(np.diff(alpha[maxima]))/(2*pi)
    expected_cycles=float(np.sqrt(float(J2)))/predicted
    print('NONLINEAR autonomous m=',m,'energy max error',residual,'peaks',len(maxima),'measured ω',frequency,'linear ω',predicted,'internal cycles per X cycle',cycles,'linear prediction',expected_cycles)
    assert abs(cycles/expected_cycles-1)<.005
    assert residual<2e-8
    assert abs(frequency/predicted-1)<.005
    return frequency,predicted,residual
for m in (1.,2.):run_dynamic(m)
print('PASS: exact conserved source, exact soft collective translation, inertia from same Hamiltonian, nonlinear measured slow frequency')
print('NEG: m changes inertial response at identical static source/energy, no universal equivalence from these assumptions')
