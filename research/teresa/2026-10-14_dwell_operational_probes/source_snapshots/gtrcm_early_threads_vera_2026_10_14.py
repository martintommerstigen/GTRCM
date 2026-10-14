#!/usr/bin/env python3
"""GTRCM archaeology: finite representations, NOT a solution to generator problem G0.
Reconstructs three auditable mathematics checks from old conversations.
Python standard library only.
"""
from itertools import permutations, product
from math import exp

N=5
V=tuple(range(N))
directed={(i,(i+1)%N) for i in V}
undirected=directed|{(b,a) for a,b in directed}

def automorphisms(edges):
    return [p for p in permutations(V) if {(p[a],p[b]) for a,b in edges}==edges]

def orbit_sizes(perms, order):
    remaining=set(product(V, repeat=order))
    sizes=[]
    while remaining:
        t=min(remaining)
        orbit={tuple(p[i] for i in t) for p in perms}
        sizes.append(len(orbit))
        remaining-=orbit
    return sorted(sizes)

for title, edges, ng, nu, npairs in (("directed C5",directed,5,1,5),
                                        ("undirected C5",undirected,10,1,3)):
    autos=automorphisms(edges)
    unary=orbit_sizes(autos,1)
    pairs=orbit_sizes(autos,2)
    assert (len(autos),len(unary),len(pairs))==(ng,nu,npairs)
    print(f"{title}: automorphisms={len(autos)}, unary_orbits={len(unary)}, "
          f"ordered_pair_orbits={len(pairs)}, pair_orbit_sizes={pairs}")

M=7
A=lambda s: ((s[0]+1)%M,s[1])
Ai=lambda s: ((s[0]-1)%M,s[1])
B=lambda s: (s[0],(s[1]+s[0])%M)
Bi=lambda s: (s[0],(s[1]-s[0])%M)

def run(s, ops):
    for op in ops:
        s=op(s)
    return s

for x,w in product(range(M),repeat=2):
    assert run((x,w),(A,B))==((x+1)%M,(w+x+1)%M)
    assert run((x,w),(B,A))==((x+1)%M,(w+x)%M)
    assert run((x,w),(A,B,Ai,Bi))==(x,(w+1)%M)
    assert run((x,w),(B,A,Bi,Ai))==(x,(w-1)%M)

def phi(s):
    x,w=s
    return ((x+w)%M,(x+2*w)%M)
def phi_inv(s):
    x,w=s
    return ((2*x-w)%M,(-x+w)%M)
def reencode(op):
    return lambda s: phi(op(phi_inv(s)))

for s in product(range(M), repeat=2):
    assert phi(phi_inv(s))==s
    assert phi(run(s,(A,B,Ai,Bi)))==run(phi(s),tuple(map(reencode,(A,B,Ai,Bi))))

state=(0,0)
for n in range(M+1):
    assert state==(0,n%M)
    print(f"loop_count={n}, current_state={state}, probe=(x+w)={sum(state)%M}")
    state=run(state,(A,B,Ai,Bi))

# Older May 2026 candidate: beta(g)=epsilon*g-A*g^2, solved conditionally.
def flow(l,epsilon,g0=0.2,coeff=1.0):
    if epsilon==0:
        return g0/(1+coeff*g0*l)
    e=exp(epsilon*l)
    return epsilon*g0*e/(epsilon+coeff*g0*(e-1))

for epsilon in (0.5,0.,-0.5):
    xs=[flow(l,epsilon) for l in (0,5,10,20)]
    print('epsilon=',epsilon,'g(l) at [0,5,10,20]=',
          ', '.join(f'{v:.8f}' for v in xs))
assert abs(flow(20,0)-0.04)<1e-12
print('ALL CHECKS PASS. Results are conditional demonstrations, not G0 or physical laws.')
