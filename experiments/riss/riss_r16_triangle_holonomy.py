#!/usr/bin/env python3
"""Riss R16: contact-relative loop phase, directed short-time asymmetry.

Only standard Python libraries.  A three-site Hermitian quantum model is
ASSUMED (not generated from GTRCM ontology); gauges and derived quantitative
relations are checked against direct coherent evolution.

Reproduce: python3 riss_r16_triangle_holonomy.py
"""
from __future__ import annotations
import cmath
import math
import random

N = 3


def zeros():
    return [[0j for _ in range(N)] for _ in range(N)]


def identity():
    m = zeros()
    for i in range(N):
        m[i][i] = 1 + 0j
    return m


def dot(a, b):
    return [[sum(a[i][k] * b[k][j] for k in range(N)) for j in range(N)]
            for i in range(N)]


def evolve(h, t, order=75):
    """U=exp(-i H t) by convergent matrix Taylor expansion."""
    result, term = identity(), identity()
    for n in range(1, order + 1):
        term = dot(term, h)
        term = [[(-1j * t / n) * term[i][j] for j in range(N)]
                for i in range(N)]
        for i in range(N):
            for j in range(N):
                result[i][j] += term[i][j]
        if max(abs(z) for row in term for z in row) < 1e-17:
            break
    return result


def make_h(a, b, c, flux, onsite=(0.0, 0.0, 0.0)):
    assert min(a, b, c) >= 0
    h = zeros()
    for i in range(N):
        h[i][i] = complex(onsite[i])
    h[0][1] = a * cmath.exp(1j * flux)
    h[1][0] = h[0][1].conjugate()
    h[1][2] = h[2][1] = complex(b)
    h[2][0] = h[0][2] = complex(c)
    return h


def gauge_transform(h, theta):
    """Independent local rephasings, H' = D H D^dagger."""
    return [[cmath.exp(1j * (theta[i] - theta[j])) * h[i][j]
             for j in range(N)] for i in range(N)]


def probability(h, source, detector, t):
    return abs(evolve(h, t)[detector][source]) ** 2


def skew(h, t):
    return probability(h, 0, 1, t) - probability(h, 1, 0, t)


def loop_product(h):
    return h[0][1] * h[1][2] * h[2][0]


def trace_cube(h):
    cube = dot(dot(h, h), h)
    return sum(cube[i][i] for i in range(N)).real


def spectral_cosine(h):
    """Recover cos(flux) from tr(H^3), onsite and |hopping|.

    Numerator correctly subtracts onsite terms. Formula requires an EXACT
    three-site Hermitian representation and calibrated Hamiltonian spectrum.
    """
    d = [h[i][i].real for i in range(N)]
    es = ((0, 1), (1, 2), (2, 0))
    abc = abs(loop_product(h))
    if abc == 0:
        raise ValueError("No three-edge loop: flux is not identifiable")
    local = sum(x ** 3 for x in d)
    local += 3 * sum((d[i] + d[j]) * abs(h[i][j]) ** 2 for i, j in es)
    return (trace_cube(h) - local) / (6 * abc)


def short_time_sine(h):
    """Analytic normalized directional cubic coefficient, no time sample."""
    z = loop_product(h)
    if abs(z) == 0:
        raise ValueError("No three-edge loop")
    delta3 = 2 * z.imag
    q01 = abs(h[0][1]) ** 2
    q12 = abs(h[1][2]) ** 2
    q20 = abs(h[2][0]) ** 2
    return delta3 / (2 * math.sqrt(q01 * q12 * q20))


def close(x, y, tol=1e-11):
    return abs(x - y) <= tol


def run():
    rng = random.Random(1607)
    count = 0

    def check(name, ok):
        nonlocal count
        if not ok:
            raise AssertionError(name)
        count += 1

    a, b, c = 0.73, 0.97, 1.31
    product = a * b * c
    phi = 0.9
    h = make_h(a, b, c, phi)
    hzero = make_h(a, b, c, 0.0)
    hneg = make_h(a, b, c, -phi)
    htree = make_h(a, b, 0.0, phi)
    for u in (h, hzero, hneg, htree):
        for i in range(N):
            for j in range(N):
                check('Hermitian', close(u[i][j], u[j][i].conjugate()))

    for t in (0.03, 0.11, 0.30, 0.55):
        for j in range(N):
            check('Column normalization', close(sum(abs(evolve(h,t)[i][j])**2
                                                     for i in range(N)), 1, 1e-12))
        check('Zero flux reciprocity', abs(skew(hzero, t)) < 1e-13)
        check('No loop reciprocity', abs(skew(htree, t)) < 1e-13)
        check('Flux sign reversal', close(skew(h,t), -skew(hneg,t), 1e-12))

    check('Leading t^3 skew coefficient',
          close(short_time_sine(h), math.sin(phi)))
    check('Spectrum determines cosine',
          close(spectral_cosine(h), math.cos(phi)))
    check('Flux sign makes sine negative',
          close(short_time_sine(hneg), -math.sin(phi)))
    check('Phi=0 and pi have identical cubic skew',
          abs(short_time_sine(hzero)) < 1e-15 and
          abs(short_time_sine(make_h(a,b,c,math.pi))) < 1e-14)
    check('But their spectral cosines differ',
          close(spectral_cosine(hzero), 1) and
          close(spectral_cosine(make_h(a,b,c,math.pi)), -1))

    # Verify the t^3 coefficient experimentally in the model with decreasing t.
    target = 2 * product * math.sin(phi)
    residuals = []
    for t in (.12, .06, .03):
        estimate = skew(h, t) / t**3
        err = abs(estimate - target)
        residuals.append(err)
        check('Finite time cubic coefficient convergence', err < 6 * t*t)
    check('Expected O(t^2) normalized error decrease',
          residuals[0] > 3.8*residuals[1] and
          residuals[1] > 3.8*residuals[2])

    for _ in range(45):
        theta = [rng.uniform(-math.pi, math.pi) for i in range(N)]
        g = gauge_transform(h, theta)
        check('Gauge invariant loop product',
              close(loop_product(g), loop_product(h), 1e-11))
        check('Gauge invariant spectral cosine',
              close(spectral_cosine(g), math.cos(phi), 1e-11))
        check('Gauge invariant short-time sine',
              close(short_time_sine(g), math.sin(phi), 1e-11))
        for t in (.07, .24):
            for i in range(N):
                for j in range(N):
                    check('Full transition gauge invariance',
                          close(probability(g,i,j,t), probability(h,i,j,t),1e-11))

    # Random direct model family gives an inequality that can be tested from rates.
    # delta3=lim_{t->0} [P0->1(t)-P1->0(t)]/t^3
    # qij=lim_{t->0} Pij(t)/t^2 = |Hij|^2
    # |delta3| <= 2 sqrt(q01 q12 q20).
    for _ in range(100):
        aa,bb,cc = [rng.uniform(.25,2.) for i in range(3)]
        ff=rng.uniform(-math.pi,math.pi)
        d=(rng.uniform(-.5,.5),rng.uniform(-.5,.5),rng.uniform(-.5,.5))
        hh=make_h(aa,bb,cc,ff,onsite=d)
        z=loop_product(hh)
        qprod=abs(hh[0][1]*hh[1][2]*hh[2][0])
        check('Normalized bound |delta3| <= 2 product hoppings',
              abs(2*z.imag) <= 2*qprod+1e-12)
        check('Recovered sin, including onsite shifts',
              close(short_time_sine(hh),math.sin(ff),1e-11))
        check('Recovered cos, including onsite shifts',
              close(spectral_cosine(hh),math.cos(ff),1e-11))

    hpi=make_h(a,b,c,math.pi/2)
    check('Cubic asymmetry bound saturated at pi/2',
          close(short_time_sine(hpi), 1))
    for factor in (0.27,1.0,4.3):
        hh=[[factor*z for z in row] for row in h]
        check('Dimensionless sine scale independent',
              close(short_time_sine(hh),math.sin(phi)))
        check('Dimensionless cosine scale independent',
              close(spectral_cosine(hh),math.cos(phi)))
        check('Uncalibrated absolute rate degeneracy',
              close(probability(hh,0,1,.13/factor), probability(h,0,1,.13),1e-12))

    # Classical reversible 3-site Markov chains with the same positive edge
    # *magnitudes* have exp(Qt) symmetric, hence cannot create this directed skew.
    rates={(0,1):a*a,(1,2):b*b,(0,2):c*c}
    q=zeros()
    for (i,j),rate in rates.items():
        q[i][j]=q[j][i]=rate
        q[i][i]-=rate
        q[j][j]-=rate
    # Here evolve(...) is quantum; classical exp(Qt) via real matrix Taylor:
    for t in (.1,.3,.5):
        term=identity();p=identity()
        for k in range(1,65):
            term=dot(term,q)
            term=[[term[i][j]*t/k for j in range(N)] for i in range(N)]
            for i in range(N):
                for j in range(N):p[i][j]+=term[i][j]
        check('Classical symmetric rates imply reciprocal transport',
              abs(p[1][0]-p[0][1])<1e-13)
        for i in range(N):
            check('Classical probability normalization',
                  abs(sum(p[j][i].real for j in range(N))-1)<1e-12)

    print('Riss R16: PASS',count,'formal checks')
    print('Model source: three-site Hermitian Hamiltonian, NOT a physics-from-P0 result')
    print('a,b,c =',a,b,c,'phi=',phi)
    print('Expected directed cubic coefficient=',target)
    for t in (.12,.06,.03):
        print('t=',t,'delta/t^3=',skew(h,t)/t**3)
    print('Recovered sin and cos=',short_time_sine(h),spectral_cosine(h))
    print('No loop -> zero directed asymmetry; gauge-relabeling -> unchanged response.')
    print('OPEN: actual physical generator, source calibration, real holdout experiment.')


if __name__ == '__main__':
    run()
