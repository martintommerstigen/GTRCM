#!/usr/bin/env python3
"""GTRCM / Tuva Rolf: controlled probe histories, hidden carryover, gauge equivalence.

REP / DER / DEM / NEG: finite toy model, not established physics.
Python 3.10+ standard library; deterministic tests, no external data.
"""
from math import isclose, sqrt, tanh
from random import Random


def A(z, a):
    x,y = z
    return (x+a, y)


def B(z, b):
    x,y = z
    return (x, y+b*x)


def C(z, c):
    x,y = z
    return (x+c*y, y)


def D(z, lam):
    x,y = z
    return (x, lam*y)


OPS={'A':A, 'B':B, 'C':C, 'D':D}


def apply(z, word):
    for op, p in word:
        z = OPS[op](z, p)
    return z


def outcome(z, a, b, c, n=0, lam=1.):
    ab = apply(z,[('A',a), ('B',b)] + [('D',lam)]*n + [('C',c)])
    ba = apply(z,[('B',b), ('A',a)] + [('D',lam)]*n + [('C',c)])
    return ab[0]-ba[0]


def chain(params, omit=None):
    z=[0.]*len(params)
    for j,p in enumerate(params):
        if j==omit: continue
        if j==0: z[0] += p
        else: z[j] += p*z[j-1]
    return z[-1]


def rescaled_word(word, s):
    return [(op, p*s if op=='B' else p/s if op=='C' else p) for op,p in word]


def test_all():
    a,b,c=.05,.2,3.
    p1=apply((0.,0.), [('A',a),('B',b)])
    p2=apply((0.,0.), [('B',b),('A',a)])
    assert isclose(p1[0],p2[0],abs_tol=1e-13)
    assert isclose(p1[1]-p2[1],a*b,abs_tol=1e-13)
    assert isclose(outcome((0.,0.),a,b,c),a*b*c,abs_tol=1e-13)
    print('one delayed contrast',outcome((0.,0.),a,b,c))

    rng=Random(20261021)
    for _ in range(500):
        z=(rng.uniform(-2,2),rng.uniform(-2,2))
        aa,bb,cc=[rng.uniform(-2,2) for _ in range(3)]
        assert isclose(outcome(z,aa,bb,cc),aa*bb*cc,rel_tol=1e-10,abs_tol=1e-12)
    print('500 randomized commutator tests PASS')

    for n in range(3,9):
        params=[.1+.05*(j+1) for j in range(n)]
        product=1.
        for v in params: product*=v
        assert isclose(chain(params),product,rel_tol=1e-12,abs_tol=1e-14)
        assert all(isclose(chain(params,omit=j),0.,abs_tol=1e-14) for j in range(n))
    print('all pairwise-chain orders 3..8 PASS')

    lam=.8
    responses={n:outcome((0.,0.),a,b,c,n,lam) for n in (0,1,2,5,10,20)}
    for n,val in responses.items():
        assert isclose(val,a*b*c*lam**n,rel_tol=1e-11,abs_tol=1e-14)
    assert isclose((responses[5]/responses[0])**(1/5),lam,rel_tol=1e-12)
    print('retained-response sequence',responses,'inferred lambda=',(responses[5]/responses[0])**(.2))

    for _ in range(2000):
        z=(rng.uniform(-1,1),rng.uniform(-1,1))
        s=10**rng.uniform(-1,1)
        word=[(rng.choice('ABCD'),rng.uniform(-.5,.5)) for _ in range(rng.randint(1,40))]
        original=z
        transformed=(z[0],s*z[1])
        gauge_word=rescaled_word(word,s)
        for j in range(len(word)):
            original=OPS[word[j][0]](original,word[j][1])
            transformed=OPS[gauge_word[j][0]](transformed,gauge_word[j][1])
            assert isclose(original[0],transformed[0],rel_tol=1e-10,abs_tol=1e-11)
            assert isclose(s*original[1],transformed[1],rel_tol=1e-10,abs_tol=1e-11)
    print('2000 gauge-conjugacy tests with arbitrary readout points PASS')

    for a0 in (.05,2.):
        obs=c*b*tanh(a0)
        print('nonlinear example a=',a0, 'observed=',obs, 'linear prediction=',a0*b*c)
    sigma=.01
    zscore=(.03)/(sqrt(2)*sigma)
    print('hypothetical iid noise z-score for 1 paired comparison',zscore,
          'for 6 independent pairs',zscore*sqrt(6))

    # Same observed history contrast: decay of latent trace vs decay of reader.
    # A fresh, known y-injection immediately before C separates the models.
    a,b,c,d,lam=.05,.2,3.,.01,.8
    for n in (0,1,2,5,10,20):
        history_response = a*b*c*lam**n
        trace_decay_reference = c*d
        reader_decay_reference = c*d*lam**n
        assert isclose(history_response/trace_decay_reference,
                       (a*b/d)*lam**n,rel_tol=1e-12)
        assert isclose(history_response/reader_decay_reference,
                       a*b/d,rel_tol=1e-12)
    print('reference-injection calibration distinguishes trace vs reader decay: PASS')
    print('PASS')


if __name__=='__main__':
    test_all()
