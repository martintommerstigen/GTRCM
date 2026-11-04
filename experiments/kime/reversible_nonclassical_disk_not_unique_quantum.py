#!/usr/bin/env python3
"""Kime R49. Continuous reversible affine maps exist on non-simplex balls,
but do not single out 3D quantum Bloch ball.

d-dimensional spin-factor state space B^d={r∈R^d: ||r||<=1}, effects
p_a(r)=(1+a·r)/2 for ||a||<=1. Every SO(d) rotation acts continuously,
reversibly, preserves purity (unit sphere) and effect values with a co-rotated
a. Such states exist as GPT single systems d=2,3,4,5; d=3 realizes the
qubit Bloch ball but other dimensions are not ordinary complex qubits.

Uses a plane rotation taking any unit vector u to a unit v; the group
connectedness and transitivity are standard mathematics. All this assumes
a Euclidean ball, real vector space and probabilities, so no GTRCM GEN.
"""
import numpy as np
from math import pi,acos,cos,sin,isclose

def rotation_between(u,v,t):
    n=len(u)
    dot=np.clip(float(u@v),-1,1)
    theta=acos(dot)
    w=v-dot*u
    if np.linalg.norm(w)<1e-12:
        w=np.zeros(n);k=int(np.argmin(abs(u)));w[k]=1
        w-=u*(u@w)
    w/=np.linalg.norm(w)
    P=np.outer(u,u)+np.outer(w,w)
    J=np.outer(w,u)-np.outer(u,w)
    R=np.eye(n)+(cos(t*theta)-1)*P+sin(t*theta)*J
    return R

def main():
    count=0
    for d in (2,3,4,5,6):
        u=np.zeros(d);u[0]=1
        test_targets=[np.eye(d)[k] for k in range(d)]
        test_targets.append(-u)
        for v in test_targets:
            assert abs(np.linalg.norm(v)-1)<1e-14
            for t in (0,.2,.5,.8,1):
                R=rotation_between(u,v,t)
                assert np.linalg.norm(R.T@R-np.eye(d))<1e-12
                assert abs(np.linalg.det(R)-1)<1e-12
                assert np.max(abs(R.T@(R@u)-u))<1e-12
                assert np.linalg.norm(R@u-u if t==0 else R@u-v if t==1 else np.zeros(d))<1e-12
                r=.7*u
                a=.6*v
                effect0=(1+a@r)/2
                effect1=(1+(R@a)@(R@r))/2
                assert 0<=effect1<=1
                assert isclose(effect0,effect1,rel_tol=1e-12)
                count+=1
        print('ball dimension d',d,'continuous reversible SO(d) pure-state transitive group exists')
    print('PASS',count,'rotations, inverses, affine effects and purity checks')
    print('NEG: continuous reversible pure-state reachability does not by itself fix qubit d=3')
    print('LIMIT: real inner-product ball and effect-duality PREASSUMED; composites unknown.')
if __name__=='__main__':main()
