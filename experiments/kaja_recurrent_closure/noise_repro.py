#!/usr/bin/env python3
"""Noisy fatal controls; assumptions matter (REP/DER/NEG)."""
from math import comb,log,ceil

def majority(k,p):
    return sum(comb(k,j)*p**j*(1-p)**(k-j) for j in range(k//2+1,k+1))

def k_for_cycle(n,p):
    D=.5*log(.5/p)+.5*log(.5/(1-p))
    k=ceil(3*log(n+1)/D)
    return k if k%2 else k+1

def run():
    p=.1
    q={k:majority(k,p) for k in (1,3,5,7,9)}
    assert abs(q[3]-.028)<1e-14 and abs(q[5]-.00856)<1e-14
    assert all(q[k]>0 for k in q)
    survival={k:(1-v)**1000 for k,v in q.items()}
    assert abs(survival[9]-.410115232)<1e-8
    for n in (2,10,100,1000):
        k=k_for_cycle(n,p)
        assert majority(k,p)<=(n+1)**-3
    assert sum((n+1)**-3 for n in range(1,100000))<1
    print('PASS noise tails, surviving n=1000',survival)
    print('Increasing odd k_n',[(n,k_for_cycle(n,p)) for n in (1,10,100,1000)])

if __name__=='__main__':run()
