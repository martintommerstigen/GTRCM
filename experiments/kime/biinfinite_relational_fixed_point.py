#!/usr/bin/env python3
"""Kime R107 — a true Z-indexed, no-first/no-last relational closure can
have a unique bounded mathematically self-consistent solution, yet
no physical actualization law follows.

Chosen REP, not ontological primitive parts:
x_j = a_j + q_j*x_(j+1), for each j in ALL integers Z;
a_{j mod3}=(1,-1/2,1/3), q_{j mod3}=(1/2,1/3,1/4).
On bounded two-sided sequences, Phi is a strict contraction with
sup |q_j|=1/2; Banach's theorem gives a unique bounded fixed point,
with no explicit terminal boundary.

The exact solution is periodic and equals a convergent infinite
sum. Partial probes of depth N are guaranteed within 2*(1/2)^N
from the full infinite solution. No one can infer from a particular
finite probe that exactly this one physical world exists.

Remove contraction: q_j=1,a_j=0 => ALL constant sequences work,
q_j=1,a_j=1 => NO bounded two-sided solutions.
Thus infinite mutual constraint may be unique, many, or impossible,
depending on extra compatibility assumptions.
This illustrates mathematical coinduction; no evidence for inner
experiences, 'electron' substances, or a single cosmic observer.
"""
from fractions import Fraction as F

AA=(F(1),F(-1,2),F(1,3))
QQ=(F(1,2),F(1,3),F(1,4))
def a(j):return AA[j%3]
def q(j):return QQ[j%3]

def finite(j,n):
    z=F(0);weight=F(1)
    for k in range(n):
        z+=weight*a(j+k)
        weight*=q(j+k)
    return z

def exact(j):
    z=F(0);w=F(1)
    for k in range(3):
        z+=w*a(j+k)
        w*=q(j+k)
    assert w==F(1,24)
    return z/(1-w)

def main():
    values=tuple(exact(j) for j in range(3))
    print('exact infinite two-sided periodic fixed point:',values)
    assert all(abs(x)<=2 for x in values)
    checked=0
    for j in range(-200,201):
        assert exact(j)==a(j)+q(j)*exact(j+1)
        assert exact(j)==values[j%3]
        checked+=1
    for n in (1,2,3,5,8,13,21,34,55):
        worst=max(abs(exact(j)-finite(j,n)) for j in range(-20,21))
        bound=F(2)*(F(1,2)**n)
        assert worst<=bound
        print('probe-depth',n,'worst discrepancy',float(worst),
              'certified bound',float(bound))
    for n in range(1,100):
        for j in (-12,-3,0,13):
            delta=abs(finite(j,n+1)-finite(j,n))
            assert delta<=F(1)*(F(1,2)**n)
    print('PASS',checked,'infinite two-sided recurrence checks;'
          ' all finite-depth bounds.')
    print('Noncontractive x_j=x_(j+1) has infinitely many constant solutions.')
    print('Noncontractive x_j=1+x_(j+1) has NO bounded bi-infinite solution.')
    print('LIMIT: indexed Z, boundedness, contraction and coefficients imported.')
if __name__=='__main__':main()
