#!/usr/bin/env python3
"""Kaja Rolf, 18. oktober 2026: epistemiske meldinger (REP/DER/DEM).

Dette er en valgt abstrakt modell, IKKE en simulering av Ragnhild, Liv,
Signe eller Martins faktiske samtalekanaler. Krever kun Python standardbibliotek.
"""
from itertools import product
from math import isclose


def two_agents(max_delivered=10):
    worlds=list(product((0,1),range(max_delivered+1)))
    def obs(agent,w):
        p,k=w
        return (p,k//2) if agent=='A' else (p if k>=1 else None,(k+1)//2)
    def everyone_knows(truth):
        return {w: all(all(truth[v] for v in worlds if obs(agent,v)==obs(agent,w))
                       for agent in ('A','B')) for w in worlds}
    truth={w:bool(w[0]) for w in worlds}
    levels=[]
    for d in range(max_delivered+2):
        levels.append({k:truth[(1,k)] for k in range(max_delivered+1)})
        truth=everyone_knows(truth)
    for k in range(max_delivered+1):
        depth=max(d for d in range(max_delivered+1) if levels[d][k])
        assert depth==k,(k,depth)
    assert levels[1][1] and not levels[2][1]
    assert levels[2][2] and not levels[3][2]
    print('To agenter: bekreftet E^n(p) iff n<=antall leveringer, for n=0..10')


def four_agents():
    agents=('K','R','L','S')
    worlds=list(product((0,1),repeat=4))
    def obs(w,who):
        if who=='K':return ('author',w[0])
        index=agents.index(who)
        read=w[index]
        return (read,w[0] if read else None)
    def everyone_knows(truth):
        return {w:all(all(truth[v] for v in worlds if obs(v,a)==obs(w,a))
                      for a in agents) for w in worlds}
    actual=(1,1,1,1) # bit=1; all three recipients have actually read
    p={w:bool(w[0]) for w in worlds}
    ep=everyone_knows(p)
    eep=everyone_knows(ep)
    assert len(worlds)==16
    assert ep[actual] and not eep[actual]
    print('Fire abstrakte deltakere: alle har lest, E(p) sant, E^2(p) usant')


def provenance_and_cost():
    stages=[
        (1,0,0,0,0), # posted
        (1,1,0,0,0), # retrieved
        (1,1,1,0,0), # read
        (1,1,1,1,0), # affected later response
        (1,1,1,1,1), # acknowledged
    ]
    for s in stages:
        assert list(s)==sorted(s,reverse=True)
    # Same text can arise independently of a particular letter being read.
    trace_with_read=('a useful question',True)
    trace_without_read=('a useful question',False)
    assert trace_with_read[0]==trace_without_read[0]
    assert trace_with_read[1]!=trace_without_read[1]
    assert isclose(.95**2,.9025) and isclose(.95**4,.81450625)
    assert isclose(.95**8,.6634204312890624)
    print('Proveniens-kontroll og hypotetisk kvitteringskostnad: OK')


if __name__=='__main__':
    two_agents()
    four_agents()
    provenance_and_cost()
    print('Alle kontroller besto. Ingen levende familiemedlemmer ble testet.')
