#!/usr/bin/env python3
"""Conditional GTRCM SRG transport witness; standard library, no physical GEN.

Derives source-conditioned response differences despite equal unmarked spectral
measure, plus measurement-induced shortcut and a toy safe-readout window.
Tuva's Shrikhande/rook distinction is explicitly prior work.
"""
from collections import Counter
from fractions import Fraction as Q
from itertools import combinations, product
from math import exp, log, sqrt

VERTICES=list(product(range(4), repeat=2))
N=16
SH_DELTAS={(1,0),(3,0),(0,1),(0,3),(1,1),(3,3)}

def adjacent(kind,x,y):
    if x==y: return False
    if kind=='rook': return x[0]==y[0] or x[1]==y[1]
    return ((y[0]-x[0])%4,(y[1]-x[1])%4) in SH_DELTAS

def matrix(kind):
    return [[int(adjacent(kind,x,y)) for y in VERTICES] for x in VERTICES]

def common_neighbors(A,u,v):
    return [w for w in range(N) if A[u][w] and A[v][w]]

def four_cliques(A):
    return sum(all(A[i][j] for i,j in combinations(nodes,2))
               for nodes in combinations(range(N),4))

def laplace_plus_entry(A,i,j):
    return (Q(3,16) if i==j else Q(0))+Q(A[i][j],32)-Q(3,128)

def resistance(A,i,j):
    return (laplace_plus_entry(A,i,i)+laplace_plus_entry(A,j,j)
            -2*laplace_plus_entry(A,i,j))

def response_coefficients(A,i,j):
    # For b=e_i-e_j, L eigenprojectors at 4 and 8 have these weights.
    a=A[i][j]
    return Q(1)-Q(a,2), Q(1)+Q(a,2)

def dipole_response(A,i,j,t):
    p4,p8=response_coefficients(A,i,j)
    return float(p4)*exp(-4*t)+float(p8)*exp(-8*t)

def audit_graph(kind):
    A=matrix(kind)
    assert all(sum(row)==6 for row in A)
    assert all(sum(A[i][k]*A[k][j] for k in range(N)) == 4*(i==j)+2
               for i in range(N) for j in range(N))
    # L L+ = I-J/16 (also verifies every entry in analytic pseudoinverse).
    for i in range(N):
        for j in range(N):
            a=6*laplace_plus_entry(A,i,j)-sum(
                A[i][k]*laplace_plus_entry(A,k,j) for k in range(N))
            assert a==(int(i==j)-Q(1,16))

    # Every unlabeled uniformly chosen 2-terminal measurement has SAME law.
    hist=Counter((A[i][j],resistance(A,i,j))
                 for i,j in combinations(range(N),2))
    assert hist=={(1,Q(5,16)):48,(0,Q(3,8)):72}

    witnesses=[]
    for u,v in combinations(range(N),2):
        if not A[u][v]: continue
        pair=common_neighbors(A,u,v)
        assert len(pair)==2
        w,z=pair
        witnesses.append((u,v,w,z))
        a=A[w][z]
        assert a==(1 if kind=='rook' else 0)
        R=resistance(A,w,z)
        assert R==(Q(5,16) if kind=='rook' else Q(3,8))
        p4,p8=response_coefficients(A,w,z)
        assert p4/4+p8/8==R
        # Active write-before-read edge test destroys binary distinction,
        # but state-changing feedback is different: 0 for rook; 1 for Shr.
        changed=1-a
        assert changed==(0 if kind=='rook' else 1)
        B=[row[:] for row in A]
        B[w][z]=B[z][w]=1
        assert B[w][z]==1
        assert four_cliques(B)==(8 if kind=='rook' else 1)

    assert len(witnesses)==48
    assert four_cliques(A)==(8 if kind=='rook' else 0)
    mean_res=sum((resistance(A,w,z) for _,_,w,z in witnesses),Q(0))/48
    assert mean_res==(Q(5,16) if kind=='rook' else Q(3,8))
    print(kind,'4cliques:',four_cliques(A),'context resistance:',mean_res,
          'unconditioned pair-response histogram:',hist)
    return A,witnesses

def symmetric_pulse_response(A,i,j,t):
    # Identical +1 impulses at i and j; read summed response at i and j.
    # Unlike dipole current, this requires no arbitrary source/sink orientation.
    a=A[i][j]
    p0=Q(1,4)
    p4=Q(1,2)+Q(a,2)
    p8=Q(5,4)-Q(a,2)
    assert p0+p4+p8==2
    return float(p0)+float(p4)*exp(-4*t)+float(p8)*exp(-8*t)

def audit_comparison():
    Ar,wr=audit_graph('rook')
    As,ws=audit_graph('shrikhande')
    # This averaged contextual descriptor is independent of vertex names.
    delta=Q(3,8)-Q(5,16)
    assert delta==Q(1,16)
    assert delta==Q(8,128) # equivalently difference in 4clique count /128
    # Source-condition heat response difference, max at log(2)/4.
    for t in (0.,0.03,log(2)/4,0.25,0.5,1.):
        Rw=wr[0][2:];Sw=ws[0][2:]
        dr=dipole_response(Ar,*Rw,t)
        ds=dipole_response(As,*Sw,t)
        expected=0.5*(exp(-4*t)-exp(-8*t))
        assert abs(ds-dr-expected)<1e-12
        print('heat t',round(t,6),'rook',round(dr,9),
              'shrikhande',round(ds,9),'difference',round(expected,9))
    tstar=log(2)/4
    max_delta=Q(1,8)
    assert abs(.5*(exp(-4*tstar)-exp(-8*tstar))-float(max_delta))<1e-12
    # Integral of heat difference over [0,infinity] equals resistance gap.
    assert Q(1,2)*(Q(1,4)-Q(1,8))==delta

    # A symmetric local probe avoids assigning opposite source/sink labels.
    # Two *identical* impulses at w and z, jointly read at both sites:
    # Cplus_adj(t)=1/4+e^-4t+3/4 e^-8t;
    # Cplus_nonadj(t)=1/4+1/2 e^-4t+5/4 e^-8t.
    for t in (0.,log(2)/4,0.25,1.):
        r_values={round(symmetric_pulse_response(Ar,w,z,t),12)
                  for _,_,w,z in wr}
        s_values={round(symmetric_pulse_response(As,w,z,t),12)
                  for _,_,w,z in ws}
        assert len(r_values)==len(s_values)==1
        r_val=r_values.pop();s_val=s_values.pop()
        expected=.5*(exp(-4*t)-exp(-8*t))
        assert abs(r_val-s_val-expected)<1e-11
        print('symmetric +/+ pulse t',round(t,6),'rook',r_val,
              'Shrikhande',s_val,'gap',round(expected,9))
    assert abs(symmetric_pulse_response(Ar,*wr[0][2:],tstar)-Q(15,16))<1e-12
    assert abs(symmetric_pulse_response(As,*ws[0][2:],tstar)-Q(13,16))<1e-12

    # Adding identical shunt conductance g to the selected source/sink pair
    # reduces its resistance by Sherman-Morrison rank-one update.
    for g in [Q(0),Q(1),Q(10),Q(100)]:
        x=Q(5,16)/(1+g*Q(5,16))
        y=Q(3,8)/(1+g*Q(3,8))
        gap=y-x
        assert gap==delta/((1+g*Q(5,16))*(1+g*Q(3,8)))
        print('shunt g',g,'R pair rook',x,'S',y,'gap',gap)

    # A very restricted safe-response test: inject current I for one unit of
    # model duration; simultaneously read both potentials with bounded error
    # eta per read, and require worst-case total dissipation <= budget.
    eta=Q(1,1000); I=Q(1,10); budget=Q(1,100)
    assert I>64*eta # exact midpoint classification against ±2eta readout
    worst_energy=I*I*Q(3,8)
    assert worst_energy<=budget
    # A feasible I exists iff 64eta < sqrt(budget/(3/8)).
    assert 64*float(eta)<sqrt(float(budget/Q(3,8)))
    print('safe-response example: I=',I,'eta=',eta,
          'worst total model energy=',worst_energy,'budget=',budget)
    print('PASS conditional mathematical model; no physical calibration')

if __name__=='__main__': audit_comparison()
