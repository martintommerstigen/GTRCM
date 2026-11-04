#!/usr/bin/env python3
"""Egil R18: local Madelung equations underdetermine global phase circulation."""
import json
import sympy as s
theta,t=s.symbols("theta t",real=True)
p,m,R,h=s.symbols("p m R h",positive=True)
rho=1/(2*s.pi) # normalized using angular measure
S=p*theta-p*p*t/(2*m*R*R)
continuity=s.diff(rho,t)+s.diff(rho*s.diff(S,theta)/(m*R*R),theta)
HJ=s.diff(S,t)+s.diff(S,theta)**2/(2*m*R*R)
assert s.simplify(continuity)==0 and s.simplify(HJ)==0
cases=[]
for a in (s.S(0),s.Rational(1,2),s.S(1),s.Rational(3,2),s.S(2),s.Rational(5,3)):
    mon=s.simplify(s.exp(2*s.pi*s.I*a))
    allowed=s.simplify(mon-1)==0
    assert allowed==a.is_integer
    cases.append([str(a),str(mon),allowed])
s0=s.symbols("s0",positive=True)
sigma=s.sqrt(s0*s0+(h*t/(2*m*s0))**2)
assert s.simplify(s.diff(sigma,t,2)-h*h/(4*m*m*sigma**3))==0
print(json.dumps({"status":"PASS","local_density_phase":"ALL p","monodromy":cases,
 "free_gaussian_width_squared":"s0^2+(h*t/(2*m*s0))^2",
 "negative":"Local equations admit p=h/2 though phase returns sign -1; global quantization must be supplied",
 "limits":"Chosen ring topology, local clocks, geometry, positive density and h"},indent=2))
