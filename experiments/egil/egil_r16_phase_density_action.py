#!/usr/bin/env python3
"""Egil R16: symbolic conditional Madelung bridge, NOT generation from P0/P1a."""
import json
import sympy as s
x,t=s.symbols("x t",real=True)
m,h,w,g=s.symbols("m h w g",positive=True)
rho=s.Function("rho")(x,t)
S=s.Function("S")(x,t)
V=s.Function("V")(x,t)
k=h*h/(8*m)
L=-rho*(s.diff(S,t)+s.diff(S,x)**2/(2*m)+V)-k*s.diff(rho,x)**2/rho-g*rho**2/2
def EL(f):
    return s.simplify(s.diff(L,f)-s.diff(s.diff(L,s.diff(f,t)),t)-s.diff(s.diff(L,s.diff(f,x)),x))
continuity=s.diff(rho,t)+s.diff(rho*s.diff(S,x)/m,x)
Q=-h*h/(2*m)*s.diff(s.sqrt(rho),x,2)/s.sqrt(rho)
hj=s.diff(S,t)+s.diff(S,x)**2/(2*m)+V+Q+g*rho
assert s.simplify(EL(S)-continuity)==0
assert s.simplify(EL(rho)+hj)==0
psi=s.sqrt(rho)*s.exp(s.I*S/h)
res=(s.I*h*s.diff(psi,t)+h*h*s.diff(psi,x,2)/(2*m)-V*psi-g*rho*psi)/psi
assert s.simplify(res+hj-s.I*h*continuity/(2*rho))==0
family=[]
for heff in (s.Rational(1,2),s.Integer(1),s.Integer(2),s.Integer(4)):
    rr=s.sqrt(1/(s.pi*heff))*s.exp(-x*x/heff)
    phase=-heff*t/2
    QQ=-heff**2*s.diff(s.sqrt(rr),x,2)/(2*s.sqrt(rr))
    assert s.simplify(s.diff(phase,t)+x*x/2+QQ)==0
    family.append([str(heff),str(heff**2/8),str(heff/2)])
chi=s.Function("chi")(x,t)
A=s.Function("A")(x,t)
Phi=s.Function("Phi")(x,t)
q=s.symbols("q")
assert s.simplify(s.diff(S+q*chi,x)-q*(A+s.diff(chi,x))-(s.diff(S,x)-q*A))==0
assert s.simplify(s.diff(S+q*chi,t)+q*(Phi-s.diff(chi,t))-(s.diff(S,t)+q*Phi))==0
assert not EL(S).has(g) and EL(rho).has(g)
print(json.dumps({"status":"PASS","Madelung_to_Schrodinger":"exact","gauge":"exact","free_hbar_and_nonlin":family,"premises":"chosen continuous measure, time, metric, mass, potential and action coefficient"},indent=2))
