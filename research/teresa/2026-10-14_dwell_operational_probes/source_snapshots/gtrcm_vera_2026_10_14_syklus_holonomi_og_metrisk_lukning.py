#!/usr/bin/env python3
"""GTRCM Vera: conditional symplectic transport, Floquet stability, graph
holonomy and metric-constitutive closure. Standard library only.
This is a test of model classes, not a derivation from GTRCM P0/D0.
"""
import math, cmath

def coeff(t,eps,Omega):
    k=1+eps*math.cos(Omega*t)
    return k**4,k**2

def rhs(t,y,eps,Omega):
    T,M=coeff(t,eps,Omega)
    u1,p1,u2,p2=y
    return (p1/T,-M*u1,p2/T,-M*u2)

def rk4_step(t,y,h,eps,Omega):
    k1=rhs(t,y,eps,Omega)
    k2=rhs(t+h/2,[z+h*v/2 for z,v in zip(y,k1)],eps,Omega)
    k3=rhs(t+h/2,[z+h*v/2 for z,v in zip(y,k2)],eps,Omega)
    k4=rhs(t+h,[z+h*v for z,v in zip(y,k3)],eps,Omega)
    return [z+h*(a+2*b+2*c+d)/6 for z,a,b,c,d in zip(y,k1,k2,k3,k4)]

def evolve(eps,Omega,n_periods=1,steps_per_period=3000):
    period=2*math.pi/Omega
    h=period/steps_per_period
    y=[1.,0.,0.,1.]
    for n in range(n_periods*steps_per_period):
        y=rk4_step(n*h,y,h,eps,Omega)
    return y

def floquet(eps,Omega):
    u1,p1,u2,p2=evolve(eps,Omega)
    tr=u1+p2
    det=u1*p2-u2*p1
    disc=cmath.sqrt(tr*tr-4*det)
    eigen=((tr+disc)/2,(tr-disc)/2)
    gamma=max(0.,math.log(max(abs(eigen[0]),abs(eigen[1])))/(2*math.pi/Omega))
    assert abs(det-1)<1e-9,(Omega,det)
    return tr,det,eigen,gamma

print('FLOQUET (epsilon=0.02, omega_*=1):')
for Omega in (1.5,1.9,2.0,2.1,2.5):
    tr,det,eig,gamma=floquet(.02,Omega)
    print(f'Omega={Omega:.1f} tr={tr:.12f} det={det:.12f} eigen={eig} gamma={gamma:.9f}')
assert abs(floquet(.02,2.)[-1]-.0300046782733)<2e-7
u1,p1,u2,p2=evolve(.02,2.,50)
W=u1*p2-u2*p1
k0=1.02;T0=k0**4;M0=k0**2
E0=.5*M0
E1=.5*(p1*p1/T0+M0*u1*u1)
print(f'50 periods: W={W:.13f}, energy ratio={E1/E0:.6f}')
assert abs(W-1)<1e-7
assert 6000<E1/E0<6200

# Three-node ring with a U(1) phase on edges. Pure node scalar differences
# have zero loop phase; nontrivial phase is a separate operative distinction.
Phi=math.pi/2
phases=[.4,.7,Phi-1.1]
chi=[.9,-.2,.6]
transformed=[phases[0]+chi[0]-chi[1],
             phases[1]+chi[1]-chi[2],
             phases[2]+chi[2]-chi[0]]
assert abs(sum(phases)-sum(transformed))<1e-13
print('PHASE LOOP original=',sum(phases),'gauge-transformed=',sum(transformed))
for flux in (0.,math.pi/6,math.pi/2,math.pi):
    spectrum=sorted(2*(1-math.cos((2*math.pi*m+flux)/3)) for m in range(3))
    assert abs(sum(spectrum)-6)<1e-12
    print(f'flux={flux:.8f} eigenvalues=',*[f'{v:.9f}' for v in spectrum])
# Metric-constitutive closure for d effective spatial dimensions:
# T=B^d/N, X=N B^(d-2), M=N B^d -> T X^d=M^(d-1).
for d in (1,2,3,4):
    N,B=.77,1.43
    T=B**d/N; X=N*B**(d-2); M=N*B**d
    assert math.isclose(T*X**d,M**(d-1),rel_tol=1e-12)
    print('d',d,'metric closure residual',T*X**d-M**(d-1))
# A common multiplicative f preserves local frequency and speed but breaks
# metric closure when d=3, unless f=1 (with fixed field normalization).
N,B=.77,1.43;d=3
T=B**d/N;X=N*B;M=N*B**d
for f in (1,2,3):
    ratio=(f*T)*(f*X)**3/(f*M)**2
    assert math.isclose(ratio,f*f,rel_tol=1e-12)
    print('common multiplier f=',f,'closure ratio=',ratio)
# Exact static isotropic Schwarzschild response, with x=A/r, s=x/2:
for x in (.0000021225667544,.1,1/3,.5):
    s=x/2;N=(1-s)/(1+s);B=(1+s)**2
    q_time=-math.log(N);q_space=math.log(B)
    X=N*B
    assert math.isclose(q_time-q_space,-math.log1p(-s*s),rel_tol=1e-9,abs_tol=2e-16)
    assert math.isclose(X,1-s*s,rel_tol=1e-12)
    print(f'A/r={x:.9f} q_time-q_space={q_time-q_space:.12g} X={X:.12g}')
print('ALL TESTS PASSED')