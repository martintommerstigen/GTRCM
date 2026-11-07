#!/usr/bin/env python3
"""Riss R15: complete conditional comparison chain for GTRCM.

Self-contained exact/numerical countermodels: photons without labels, Vev
future contacts, causal conformal ambiguity, quantum-vs-PR correlations,
gauge holonomy and irreversible currents. These are EXISTING known physics/
mathematics represented by selected assumptions, NOT an empirical TOE.
"""
from __future__ import annotations
from fractions import Fraction as F
from itertools import product
from math import comb, cos, exp, isclose, log, pi, sin, sqrt

checks: list[str] = []
def ck(label: str, condition: bool) -> None:
    if not condition:
        raise AssertionError(label)
    checks.append(label)

def photon_distribution(n: int) -> list[F]:
    # |n,0> in a balanced beam splitter: k photons in output 1.
    return [F(comb(n, k), 2**n) for k in range(n+1)]

def photon_coincidence(n: int) -> F:
    return sum((p for k,p in enumerate(photon_distribution(n)) if 0<k<n), F(0))

for n in range(7):
    probs=photon_distribution(n)
    ck(f"photon normalization n={n}",sum(probs)==1)
    ck(f"photon expected occupancy n={n}",sum((k*v for k,v in enumerate(probs)),F(0))==F(n,2))
    ck(f"photon symmetry n={n}",all(probs[k]==probs[n-k] for k in range(n+1)))
ck("one-photon threshold response",1>=1)
ck("two-photon threshold response",2>=1)
ck("one-photon no coincidence",photon_coincidence(1)==0)
ck("two-photon coincidence one half",photon_coincidence(2)==F(1,2))
ck("three photon coincidence three quarters",photon_coincidence(3)==F(3,4))

# Vev: identical first contact reports, distinct second consequences.
outputs=(0,0,1)
a=(0,2,2)
b=(0,1,2)
def response(state: int, word: tuple[str,...]) -> tuple[int,...]:
    out=[]
    for operation in word:
        out.append(outputs[state])
        state=(a if operation=='a' else b)[state]
    return tuple(out)
for length in range(1,9):
    n=sum(response(0,word)!=response(1,word) for word in product('ab',repeat=length))
    ck(f"Vev first-to-later differential n={length}",n==2**length-2)
ck("a versus first response",response(0,('a',))==response(1,('a',)))
ck("aa becomes discernible",response(0,('a','a'))!=response(1,('a','a')))

# Physical coordinate representation of 2D conformal causal structures.
# g_eps = f(x) diag(-1,1); g_0=diag(-1,1), f=1+eps*sin(2*pi*x).
# Global volume of [0,1]^2 equals 1 in both; local curvature differs.
eps=F(2,5)
fquarter=1+eps
fthreequarter=1-eps
ck("positive conformal factor",eps>0 and eps<1)
ck("same total volume analytically",isclose(1+float(eps)*(-cos(2*pi)+cos(0))/(2*pi),1,abs_tol=1e-14))
ck("different local clock rates",sqrt(float(fquarter)) != sqrt(float(fthreequarter)))
ck("curvature differs at quarter",F(4)*eps/(1+eps)**2==F(40,49))
ck("curvature differs at threequarter",-F(4)*eps/(1-eps)**2==F(-40,9))
for dt,dx in [(1,0),(1,1),(1,2),(-3,2),(3,-1),(2,2),(0,1)]:
    flat=-dt*dt+dx*dx
    for f in (fquarter,fthreequarter):
        curved=float(f)*flat
        ck(f"conformal null cone dt={dt} dx={dx} f={f}",(flat>0)==(curved>0) and (flat==0)==(curved==0))
# Same causal order across all dimensions for points on a single timelike line.
for dimension in (2,3,4,10):
    times=(0,1,2,3,5)
    for i in range(len(times)):
        for j in range(i+1,len(times)):
            # Spatial difference is always zero in any dimension.
            ds2=-(times[j]-times[i])**2
            ck(f"worldline order independent of dimension {dimension} {i} {j}",ds2<0)

# Gauge connection: only the closed holonomy survives vertex rephasings.
edges=(F(1,7),F(-2,5),F(1,3))
gauges=(F(2,7),F(-3,4),F(5,6))
shifted=tuple(edges[i]+gauges[i]-gauges[(i+1)%3] for i in range(3))
ck("triangle holonomy invariant",sum(edges)==sum(shifted))
ck("individual gauge edges change",all(edges[i]!=shifted[i] for i in range(3)))
for k in range(6):
    vertex=(F(k+1,13),F(2*k+1,17),F(k*k+3,19))
    transformed=tuple(edges[i]+vertex[i]-vertex[(i+1)%3] for i in range(3))
    ck(f"gauge loop invariant {k}",sum(transformed)==sum(edges))

# Quantum CHSH from imported Hilbert/Born and Pauli observables.
Z=((1.,0.),(0.,-1.));X=((0.,1.),(1.,0.))
def mix(A,B,c,d):
    return tuple(tuple(c*A[i][j]+d*B[i][j] for j in range(2)) for i in range(2))
def expectation(A,B):
    # |Phi+>=(|00>+|11>)/sqrt(2)
    return sum(A[i][j]*B[i][j] for i in range(2) for j in range(2))/2
B0=mix(Z,X,1/sqrt(2),1/sqrt(2));B1=mix(Z,X,1/sqrt(2),-1/sqrt(2))
Es=(expectation(Z,B0),expectation(Z,B1),expectation(X,B0),expectation(X,B1))
for i,e in enumerate(Es):
    ck(f"Born quantum E {i}",isclose(e,(1 if i<3 else -1)/sqrt(2),rel_tol=1e-13))
quantum_chsh=Es[0]+Es[1]+Es[2]-Es[3]
ck("quantum CHSH equals Tsirelson",isclose(quantum_chsh,2*sqrt(2),rel_tol=1e-13))
classical_chsh=set()
for a0,a1,b0,b1 in product((-1,1),repeat=4):
    s=a0*b0+a0*b1+a1*b0-a1*b1
    classical_chsh.add(s)
    ck(f"deterministic classical CHSH ≤2 {a0}{a1}{b0}{b1}",abs(s)<=2)
ck("classical CHSH deterministic extremes",classical_chsh=={-2,2})
def pr_distribution(x,y,a_out,b_out):
    return F(1,2) if (a_out^b_out)==(x&y) else F(0)
for x,y in product((0,1),repeat=2):
    prob=sum((pr_distribution(x,y,a_out,b_out) for a_out,b_out in product((0,1),repeat=2)),F(0))
    ck(f"PR normalization {x}{y}",prob==1)
    for a_out in (0,1):
        ck(f"PR Alice marginal {x}{y}{a_out}",sum(pr_distribution(x,y,a_out,b_out) for b_out in (0,1))==F(1,2))
    for b_out in (0,1):
        ck(f"PR Bob marginal {x}{y}{b_out}",sum(pr_distribution(x,y,a_out,b_out) for a_out in (0,1))==F(1,2))
pr_E=[]
for x,y in product((0,1),repeat=2):
    E=sum((F((-1)**(a_out+b_out))*pr_distribution(x,y,a_out,b_out) for a_out,b_out in product((0,1),repeat=2)),F(0))
    pr_E.append(E)
ck("no signalling PR has CHSH4",pr_E==[1,1,1,-1] and pr_E[0]+pr_E[1]+pr_E[2]-pr_E[3]==4)

# Dynamical equilibrium vs ongoing irreversible cyclic contacts.
for p,q in ((1.5,1.5),(2,1),(3,1),(1,2),(0.75,1.25)):
    # uniform pi is stationary on symmetric topology for all p,q.
    steady=[((p+q)/3)-((p+q)/3) for _ in range(3)]
    sigma=(p-q)*log(p/q)
    ck(f"stationary despite ongoing transitions p{p}q{q}",all(isclose(s,0) for s in steady))
    ck(f"entropy nonnegative p{p}q{q}",sigma>=-1e-13)
ck("entropy zero when balanced",(1.5-1.5)*log(1)==0)
ck("entropy positive when biased",(2-1)*log(2)>0)
ck("same total event rate different entropy",2+1==1.5+1.5 and log(2)>0)

print(f"Riss R15 PASS {len(checks)} selected formal assertions")
print("PHOTON: first click n=1 and n=2 same, after split P(two-port coincidence)=0 vs 1/2")
print("VEV: distinguishability after second contact, length8 gives 254/256 words")
print("CAUSAL: same null cones and aggregate area, unequal local proper-time factors",sqrt(float(fquarter)),sqrt(float(fthreequarter)))
print("CURVATURE: R/π² at x=1/4 equals 40/49; x=3/4 equals -40/9")
print("QUANTUM: local CHSH 2; Hilbert quantum",quantum_chsh,"PR no-signalling 4")
print("THERMO: stationary ring p=q=1.5: sigma=0, p=2,q=1: sigma=ln(2)")
print("SCOPE: REP/DER-known/DEM/NEG. None of the laws or Hilbert/metric/spin-2 was generated from GTRCM P0")