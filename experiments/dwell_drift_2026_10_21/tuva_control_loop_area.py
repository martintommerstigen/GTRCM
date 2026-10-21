#!/usr/bin/env python3
"""Tuva Rolf/GTRCM: exact input-loop area & counterexamples.
REP/DER/DEM/NEG; mathematical toy model, not physical gravity.
Python >=3.10; standard library only.
"""
from math import isclose, tanh
from random import Random


def evolve(steps, initial=(0., 0.), law=lambda x: x):
    x, y = initial
    control_a = area = 0.
    for kind, amount in steps:
        if kind == 'A':
            x += amount
            control_a += amount
        elif kind == 'B':
            y += amount * law(x)
            area += amount * control_a
        elif kind == 'C':
            x += amount * y  # an active, backreacting probe
        else:
            raise ValueError(kind)
    return x, y, area


def rectangle(a, b, forward=True):
    if forward:
        return [('A', a), ('B', b), ('A', -a), ('B', -b)]
    return [('B', b), ('A', a), ('B', -b), ('A', -a)]


def main():
    a, b, c = .05, .2, 3.
    fwd = evolve(rectangle(a, b))
    rev = evolve(rectangle(a, b, False))
    assert isclose(fwd[1], a*b, abs_tol=1e-14)
    assert isclose(rev[1], -a*b, abs_tol=1e-14)
    assert isclose(c*fwd[1], .03, abs_tol=1e-14)
    print('orientation +/-:', c*fwd[1], c*rev[1])

    rng = Random(20261021)
    for _ in range(2500):
        seq = [(rng.choice('AB'), rng.uniform(-1, 1))
               for _ in range(rng.randint(2, 50))]
        da = sum(v for k, v in seq if k == 'A')
        db = sum(v for k, v in seq if k == 'B')
        seq += [('A', -da), ('B', -db)]
        x0, y0 = rng.uniform(-1, 1), rng.uniform(-1, 1)
        x, y, area = evolve(seq, (x0, y0))
        assert isclose(x, x0, abs_tol=5e-12)
        assert isclose(y-y0, area, rel_tol=1e-10, abs_tol=5e-12)
    print('2500 arbitrary closed-loop area checks: PASS')

    for _ in range(500):
        s = 10**rng.uniform(-2, 2)
        a, b, c = (rng.uniform(-.8, .8) for _ in range(3))
        assert isclose(c*a*b, (c/s)*a*(s*b), abs_tol=1e-12)
    print('500 gauge rescaling checks: PASS')

    c = 3.
    for a, b, expected in ((.5, .4, .5545405887120117),
                           (2., .1, .28920827402274507)):
        x, y, area = evolve(rectangle(a, b), law=tanh)
        assert isclose(area, .2, abs_tol=1e-13)
        assert isclose(c*y, expected, abs_tol=1e-12)
        print('nonlinear same-area test', a, b, c*y)

    # Identical terminal state under no mid-probing; different after active C.
    for a, b, expected in ((1., 1., .36), (2., .5, .38)):
        assert all(isclose(k, v, abs_tol=1e-12)
                   for k, v in zip(evolve(rectangle(a, b))[:2], (0., 1.)))
        z = evolve([('A', a), ('B', b), ('C', .2),
                    ('A', -a), ('B', -b), ('C', .2)])
        assert isclose(z[0], expected, abs_tol=1e-12)
        print('mid-probe', a, b, z[0])

    u, v, w, theta = .017, .009, .011, .03
    def reading(orientation, probe_sign, cross_artifact=0.):
        return (u + v*orientation + w*probe_sign
                + (theta+cross_artifact)*orientation*probe_sign)
    def contrast(artifact):
        return (reading(1,1,artifact)-reading(1,-1,artifact)
                -reading(-1,1,artifact)+reading(-1,-1,artifact))/4
    assert isclose(contrast(0.), theta, abs_tol=1e-14)
    assert isclose(contrast(.006), .036, abs_tol=1e-14)
    print('four-way bias cancellation; interaction bias survives: PASS')
    print('PASS')


if __name__ == '__main__':
    main()
