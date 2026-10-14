#!/usr/bin/env python3
"""GTRCM 2026-10-14: operativ komposisjon, motstand, klokker og negativ gravitasjonsprøve.
Kjør: python3 notes/gtrcm_operativ_videreforing_2026_10_14.py
Kun standardbiblioteket. Alle modeller er REP/DER/NEG, ikke fysisk GEN.
"""
from itertools import product
from fractions import Fraction
from math import exp, log, pi

# Endelig prosessalgebra: alle funksjoner {0,1,2}->{0,1,2}.
def compose(a,b): return tuple(a[b[i]] for i in range(3))
f=(1,0,1);e=compose(f,f)
assert e==(0,1,0) and f!=e
assert compose(e,e)==e and compose(f,e)==compose(e,f)==f
for a in product(range(3),repeat=3):
    x=a
    for _ in range(30):
        if compose(x,x)==x: break
        x=compose(x,a)
    else: raise AssertionError("missing idempotent")
print("27/27 maps have an idempotent power; f*f=e and f!=e")

# Vekter for additive uavhengige seriemotstander.
weight=lambda r:exp(-r)
assert abs(weight(.4+.7)-weight(.4)*weight(.7))<1e-14
print("R=1 vs R=2:",weight(1)/(weight(1)+weight(2)))

# Ingen retningskraft fra rent lokalt syklusdwell.
k=list(map(Fraction,[1,2,4]));n=3
Q=[[Fraction(0) for _ in range(n)] for _ in range(n)]
for i in range(n):
    for j in ((i-1)%n,(i+1)%n): Q[i][j]+=Fraction(1,2)/k[i]
    Q[i][i]=-sum(Q[i])
steady=[v/sum(k) for v in k]
assert all(sum(steady[i]*Q[i][j] for i in range(n))==0 for j in range(n))
assert all(Q[i][(i-1)%n]==Q[i][(i+1)%n] for i in range(n))
print("dwell stationary probabilities",*[str(v) for v in steady],"without local direction bias")

# Symmetriske nabokoblinger + lokal rate 1/k gir betinget drift til høy k.
k5=[1,2,4,2,1]
for i,expected in [(1,2/3),(3,1/3)]:
    pm=(k5[i-1]**.5)/(k5[i-1]**.5+k5[i+1]**.5)
    pp=1-pm
    assert abs(pp-expected)<1e-14
    print("at position",i,"right probability",pp,"drift per reference",(pp-pm)/k5[i])

# Skalart klokkelandskap krever løkkeprodukt 1.
loop=.98*.97*1.05
assert abs(loop-1)>.001
print("clock loop holonomy",loop)

# Fysiske tester av et allerede etablert, statisk metriske regime.
c=299792458.;G=6.67430e-11;M_sun=1.98847e30;R_sun=6.957e8
v=200000.;beta=(v/c)**2
print("flat rotation alpha(10r)/alpha(r)",exp(beta*log(10)))
unit=2*G*M_sun/(R_sun*c*c)*180*3600/pi
print("solar limb bending clock-only vs GR completion (arcsec)",unit,2*unit)
print("operational identity 100-event survival",(.999)**100)
print("PASS — conditional checks; gravity/quantum/cosmology GEN not derived")
