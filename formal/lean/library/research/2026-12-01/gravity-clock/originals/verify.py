#!/usr/bin/env python3
"""Reproduce ring non-identifiability and velocity-jump counterexamples.

Requires: Python >= 3.10, numpy.
Status: REP / DER / DEM / NEG; not a derivation of physical gravity.
"""
import math
import numpy as np

MU = np.array([1., 2., 3., 4.])
PI = MU / MU.sum()

def generator(s: float) -> np.ndarray:
    if not -1 < s < 1:
        raise ValueError("Need -1 < s < 1 for a connected positive-rate ring")
    c = (1+s, 1-s, 1+s, 1-s)
    Q = np.zeros((4, 4))
    for i, weight in enumerate(c):
        j = (i + 1) % 4
        Q[i, j] += weight / MU[i]
        Q[j, i] += weight / MU[j]
    np.fill_diagonal(Q, -Q.sum(axis=1))
    return Q

def check_ring(s: float) -> tuple[float, float]:
    Q = generator(s)
    lam = -Q.diagonal()
    P = Q.copy()
    np.fill_diagonal(P, 0.)
    P /= lam[:, None]
    assert np.allclose(PI @ Q, 0., atol=1e-12)
    assert np.allclose(lam, 2 / MU)
    assert np.allclose((PI * lam) / (PI @ lam), np.full(4, .25))
    two_step = np.diag(P @ P)
    assert np.allclose(two_step, .5 * (1+s*s))
    # Detailed balance lets us diagonalize a real symmetric similarity.
    root = np.sqrt(PI)
    H = -root[:, None] * Q / root[None, :]
    assert np.allclose(H, H.T, atol=1e-12)
    eigen = np.linalg.eigvalsh(H)
    gap = eigen[1]
    assert gap > 0
    if s >= 0:
        assert gap <= 20 * (1-s) / 21 + 1e-12
    # Characteristic polynomial of -Q: t * (6 t^3 - 25 t^2
    # + (29-2s-6s^2)t - 10(1-s^2))/6.
    coeff = np.poly(eigen)
    expected = np.array(
        [1., -25/6, (29-2*s-6*s*s)/6,
         -10*(1-s*s)/6, 0.])
    assert np.allclose(coeff, expected, atol=1e-10)
    return gap, two_step[0]

def check_kinetic(v: float) -> float:
    # Periodic represented coordinate, no ontologically primitive space/time.
    x = np.linspace(0, 2*math.pi, 16384, endpoint=False)
    amp = .8
    q = amp * np.cos(x)
    q_prime = -amp * np.sin(x)
    r = 1 + .5 * np.cos(x)
    eps = v * q_prime / (2*r)
    assert np.max(np.abs(eps)) < 1.
    rho = np.exp(q) / (2 * math.pi * np.i0(amp))
    rho_prime = rho * q_prime
    plus = minus = rho / 2
    r_plus = r * (1-eps)
    r_minus = r * (1+eps)
    # Exact steady PDE residuals: derivative of plus/minus = rho_prime/2.
    eplus = -v*rho_prime/2-r_plus*plus+r_minus*minus
    eminus = v*rho_prime/2+r_plus*plus-r_minus*minus
    assert max(np.max(np.abs(eplus)), np.max(np.abs(eminus))) < 1e-12
    assert abs(rho.max()/rho.min() - math.exp(2*amp)) < 1e-10
    # Same r(x), but eps=0, gives uniform stationary density.
    uniform_plus = uniform_minus = 1 / (4*math.pi)
    assert np.max(np.abs(-r*uniform_plus + r*uniform_minus)) < 1e-12
    # For initially uniform rho and J=0, a_eff = d(J/rho)/du = 2vr eps.
    x0 = math.pi / 2
    r0 = 1 + .5*math.cos(x0)
    q_prime0 = -amp*math.sin(x0)
    eps0 = v*q_prime0/(2*r0)
    a0 = 2*v*r0*eps0
    assert abs(a0 - v*v*q_prime0) < 1e-12
    return a0

def main() -> None:
    print("s, spectral_gap, relaxation_time, return_after_2_jumps")
    for s in (0., .3, .6, .9, .95, .99, -.6, -.9):
        gap, ret = check_ring(s)
        print(f"{s:+.2f}, {gap:.12f}, {1/gap:.12f}, {ret:.9f}")
    a_half = check_kinetic(.5)
    a_one = check_kinetic(1.)
    print("initial responses at x=pi/2:", a_half, a_one)
    assert abs(a_one/a_half - 4.) < 1e-12
    print("PASS: independent ring/kinetic numerical checks")

if __name__ == "__main__":
    main()
