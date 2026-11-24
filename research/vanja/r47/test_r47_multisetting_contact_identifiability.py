#!/usr/bin/env python3
"""R47 conditional identifiability ladder: two independently varied readout settings.

Pure exact Fraction arithmetic; NOT a natural-physics experiment.  The
four-state CTMC source and multiplicative contact response are assumed.
Historical dependencies: Riss R7/R7b/R7c and Kime R108/R109.
"""
from fractions import Fraction as F


def generator(a, b):
    """Four labelled responses, adjacent transitions a, opposite transitions b."""
    return tuple(tuple((-2*a-b) if i == j else (b if (j-i) % 4 == 2 else a)
                       for j in range(4)) for i in range(4))


def contacted(source, gain, relative_setting):
    a, b = source
    u, v = gain
    c, d = relative_setting
    return generator(a*u*c, b*v*d)


def run():
    source_a = (F(1,2), F(2))
    source_b = (F(3,4), F(3,2))
    gain_a = (F(2), F(1,2))
    gain_b = (F(4,3), F(2,3))
    settings = ((F(1),F(1)), (F(2),F(3,2)), (F(1,2),F(2)))
    tests = 0
    assert generator(*source_a) != generator(*source_b); tests += 1
    assert source_a[1]/source_a[0] == F(4)
    assert source_b[1]/source_b[0] == F(2); tests += 1
    for setting in settings:
        qa = contacted(source_a,gain_a,setting)
        qb = contacted(source_b,gain_b,setting)
        assert qa == qb; tests += 1
        assert all(sum(row) == 0 for row in qa); tests += 1
        assert qa[0][1] == setting[0] and qa[0][2] == setting[1]; tests += 1
    # Positive control: independent absolute calibration resolves source rates.
    assert (F(1)/gain_a[0], F(1)/gain_a[1]) == source_a; tests += 1
    assert (F(1)/gain_b[0], F(1)/gain_b[1]) == source_b; tests += 1
    # Another positive control: a known non-perturbative readout exposes the gap.
    assert contacted(source_a,(F(1),F(1)),settings[0]) != contacted(source_b,(F(1),F(1)),settings[0]); tests += 1
    # Common but unknown contact multiplier preserves b/a, unlike type-specific gains.
    for common in (F(1,3),F(1),F(5,2)):
        q = contacted(source_a,(common,common),settings[0])
        assert q[0][2]/q[0][1] == F(4); tests += 1
    print(f"R47: {tests}/{tests} PASS; 3 settings alias under unknown type-specific absolute gains")


if __name__ == '__main__':
    run()
