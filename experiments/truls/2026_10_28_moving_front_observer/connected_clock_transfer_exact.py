#!/usr/bin/env python3
"""A connected microevent conservation kernel and an INTERNAL clock exchange.
Selected REP; all rates/energies/packet transport are assumed, NOT generated.
For an already existing local source-meter-clock neighborhood, use exact
symbolic stoichiometry and rational CTMC absorbing probabilities.
"""
import sympy as sp
from collections import deque
from fractions import Fraction

q=4
# Micro event species: E structural links, C contact bonds, T clock marks,
# F_s physically present local source fuel, F_c physically present clock fuel.
birth=sp.Matrix([q,0,0,-q,0])
contact=sp.Matrix([0,1,0,-1,0])
tick=sp.Matrix([0,0,1,0,-1])
exchange=sp.Matrix([0,0,0,-1,1])
S0=sp.Matrix.hstack(birth,contact,tick)
S1=sp.Matrix.hstack(birth,contact,tick,exchange)
assert S0.rank()==3 and S1.rank()==4
assert len(S0.T.nullspace())==2 and len(S1.T.nullspace())==1
assert S1.T.nullspace()[0]==sp.Matrix([1,1,1,1,1])
assert sp.Matrix([[1,1,1,1,1]])*S1==sp.zeros(1,4)

def solve(q,initial_fuel,lam,nu,rho,alpha,beta):
    start=(q-2,initial_fuel,0)
    rates=(sp.Rational(lam),sp.Rational(nu),sp.Rational(rho),
           sp.Rational(alpha),sp.Rational(beta))
    L,nu,rho,alpha,beta=rates
    Q=deque([start]);seen={start};reaches={}
    while Q:
        s=Q.popleft();m,fs,fc=s
        trans=[]
        if fs>=q and m>0:trans.append((L,(m-1,fs-q,fc))) # right birth, left birth is fail
        if fs>0:trans.append((alpha,(m,fs-1,fc+1)))
        if fc>0:trans.append((beta,(m,fs+1,fc-1)))
        trans=[(w,s2) for w,s2 in trans if w>0 and s2[0]>0]
        reaches[s]=trans
        for w,s2 in trans:
            if s2 not in seen:seen.add(s2);Q.append(s2)
    states=sorted(seen);ix={s:i for i,s in enumerate(states)};n=len(states)
    A=sp.zeros(n,n);B=sp.zeros(n,1)
    for s,i in ix.items():
        m,fs,fc=s;signal=(nu*m*(m+1)/2) if fs>0 else sp.Rational(0)
        clock=rho if fc>0 else sp.Rational(0)
        source_birth=L if fs>=q and m>0 else sp.Rational(0)
        # Right birth handled only if new m>0, left birth fails.
        z=signal+clock+2*source_birth
        if fs>0:z+=alpha
        if fc>0:z+=beta
        if z==0:A[i,i]=1;continue
        A[i,i]=z;B[i]=signal
        for w,t in reaches.get(s,[]):A[i,ix[t]]-=w
    return A.LUsolve(B)[ix[start]],len(states),A.rank()

def main():
    print('PREEXCHANGE rank',S0.rank(),'nullity',len(S0.T.nullspace()),'nullbasis',S0.T.nullspace())
    print('POSTEXCHANGE rank',S1.rank(),'nullity',len(S1.T.nullspace()),'nullbasis',S1.T.nullspace())
    for F in (1,2,3,4,5,6,7,8,9):
      for alpha,beta in [(0,0),(1,1),(2,2),(8,8)]:
        p,n,rank=solve(4,F,24,1,1,alpha,beta)
        assert 0<=p<=1
        print('q=4 fuel',F,'physical_source_clock_transfer',alpha,beta,
          'available full microstates',n,'P_contact_before_clock',p,
          float(p),flush=True)
    print('PASS exact stoichiometric physical source-clock connection and rational finite physical CTMC')
if __name__=='__main__':main()
