#!/usr/bin/env python3
"""Svale 2026-10-28: exhaustive operational loop comparisons / no universal clock.
ASSUMED finite registers, reversible gates and explicit reference transformations.
Nothing here generates an ontic clock, observer or physical law.
"""
from itertools import product
from collections import Counter
from fractions import Fraction
import json, hashlib

I=(1,0,0,1)
A=(1,1,0,1)  # x'=x XOR y
B=(1,0,1,1)  # y'=y XOR x

def mul(m,n):
    a,b,c,d=m; e,f,g,h=n
    return ((a*e+b*g)%2,(a*f+b*h)%2,(c*e+d*g)%2,(c*f+d*h)%2)

def act(m,v):
    a,b,c,d=m; x,y=v
    return ((a*x+b*y)%2,(c*x+d*y)%2)

def inv(m):
    a,b,c,d=m
    assert (a*d-b*c)%2==1
    return (d,b,c,a)

GL=[m for m in product((0,1),repeat=4) if (m[0]*m[3]-m[1]*m[2])%2==1]
assert len(GL)==6
assert all(mul(g,inv(g))==I==mul(inv(g),g) for g in GL)

def order(g):
    k=I
    for n in range(1,13):
        k=mul(g,k)
        if k==I:return n
    raise ValueError(g)

def cycle(e):
    x,y,z=e # A->B, B->C, C->A
    return mul(z,mul(y,x))

# 216 edge assignments. Each holonomy element occurs exactly 36 times.
count=Counter(cycle(edges) for edges in product(GL,repeat=3))
assert set(count)==set(GL) and set(count.values())=={36}
conj=Counter(order(g) for g in count)
assert conj=={1:1,2:3,3:2}

# Every possible reference change is local, no distinguished global frame.
checks=0
for edges in product(GL, repeat=3):
    L=cycle(edges)
    for gauges in product(GL,repeat=3):
        ga,gb,gc=gauges
        x,y,z=edges
        changed=(mul(gb,mul(x,inv(ga))),
                 mul(gc,mul(y,inv(gb))),
                 mul(ga,mul(z,inv(gc))))
        expected=mul(ga,mul(L,inv(ga)))
        assert cycle(changed)==expected
        assert order(cycle(changed))==order(L)
        checks+=1
assert checks==46656

# A,B,A yields the SWAP; a route can be physically different from no route.
L=cycle((A,B,A))
assert L==(0,1,1,0)
assert act(L,(1,0))==(0,1)
assert act(L,(1,1))==(1,1)
assert act(I,(1,0))==(1,0)

# A reversible physically passed packet: current physical register at each station.
def visit(carriers, edges):
    r=list(carriers) # 4 separate 2bit physical registers, stages 0->1->2->3
    for i,m in enumerate(edges):
        r[i]=act(m,r[i])
        r[i],r[i+1]=r[i+1],r[i]
    return tuple(r)

def inverse_visit(carriers,edges):
    r=list(carriers)
    for i in reversed(range(3)):
        r[i],r[i+1]=r[i+1],r[i]
        r[i]=act(inv(edges[i]),r[i])
    return tuple(r)

pass_checks=0
for carriers in product(product((0,1),repeat=2),repeat=4):
    for e in product(GL,repeat=3):
        end=visit(carriers,e)
        assert inverse_visit(end,e)==carriers
        pass_checks+=1
assert pass_checks==256*216
input_packet=((1,0),(0,0),(0,0),(0,0))
assert visit(input_packet,(A,B,A))[-1]==(0,1)
assert visit(input_packet,(I,I,I))[-1]==(1,0)
assert all(visit(input_packet,(A,B,A))[i]==(0,0) for i in range(3))

# Physical comparison of two actually contacted reference protocols:
# witness is prepared by XOR-copy, NOT a read-only imaginary oracle.
def witness(v,loop):
    w=(0,0)
    w=tuple(w[i]^v[i] for i in range(2)) # one physical CNOT copy
    out=visit((v,(0,0),(0,0),(0,0)),loop)[-1]
    return tuple(out[i]^w[i] for i in range(2))

assert witness((1,0),(A,B,A))==(1,1)
assert witness((1,0),(I,I,I))==(0,0)

# Positive local scalar clock-rate ratios, exact rescaling g_i>0.
def rescale(edges,units):
    u,v,w=units; p,q,r=edges
    return (v*p/u,w*q/v,u*r/w)
edge=(Fraction(2),Fraction(3),Fraction(1,5))
flat=(Fraction(2),Fraction(3),Fraction(1,6))
assert edge[0]*edge[1]*edge[2]==Fraction(6,5)
assert flat[0]*flat[1]*flat[2]==1
for units in product((Fraction(1,2),Fraction(1),Fraction(3)),repeat=3):
    assert __import__('math').prod(rescale(edge,units))==Fraction(6,5)
    assert __import__('math').prod(rescale(flat,units))==1


if __name__ == '__main__':
    print('PASS: GL2/F2 loop exhaustive, physical carrier bijection, nonflat/flat reference ratios')
    print('Group size:',len(GL),'edge triples:',sum(count.values()),'gauge checks:',checks,'carrier checks:',pass_checks)
