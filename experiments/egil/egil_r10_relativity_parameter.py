#!/usr/bin/env python3
"""Egil R10: conditional relativity kinematics with a free universal kappa.

These rational examples audit a known Ignatowsky-type family. Homogeneity,
inertial frames, isotropy, reciprocity and group composition are premises,
not outcomes of GTRCM's P0/P1a.
"""
from fractions import Fraction as F
import json

def matmul(a,b):
    return tuple(tuple(sum(a[i][k]*b[k][j] for k in (0,1)) for j in (0,1)) for i in (0,1))

def boost(kappa,v,gamma):
    return ((gamma,-gamma*kappa*v),(-gamma*v,gamma))

def audit_one(kappa,u,w,g_u,g_w,g_sum):
    combined=(u+w)/(1+kappa*u*w)
    a=boost(kappa,u,g_u)
    b=boost(kappa,w,g_w)
    c=boost(kappa,combined,g_sum)
    assert matmul(a,b)==c
    assert g_u*g_u*(1-kappa*u*u)==1
    assert g_w*g_w*(1-kappa*w*w)==1
    assert g_sum*g_sum*(1-kappa*combined*combined)==1
    eta=((F(1),F(0)),(F(0),-kappa))
    for M in (a,b,c):
        mt=((M[0][0],M[1][0]),(M[0][1],M[1][1]))
        assert matmul(matmul(mt,eta),M)==eta
    return {'kappa':str(kappa),'u':str(u),'w':str(w),
            'composed_velocity':str(combined),'composed_gamma':str(g_sum)}

def audit():
    cases=[
        audit_one(F(0),F(3,5),F(4,5),F(1),F(1),F(1)),
        audit_one(F(1),F(3,5),F(4,5),F(5,4),F(5,3),F(37,12)),
        audit_one(F(1,4),F(6,5),F(8,5),F(5,4),F(5,3),F(37,12))
    ]
    return {'status':'PASS','cases':cases,
            'interpretation':'one-dimensional inertial-frame group structure is compatible with Galilean and Lorentzian families; it does not fix empirical finite signal speed',
            'not_derived':'inertial laboratories, rods, clocks, spacetime homogeneity/isotropy, measured speed c, Einstein dynamics'}

if __name__=="__main__":
    print(json.dumps(audit(),indent=2,ensure_ascii=False))
