#!/usr/bin/env python3
"""Check clock-lapse vs acceleration for static 1+1 regime metrics.

Mathematical test only: metrics need not solve Einstein's equations.
No interpretation of coordinates or metric components as GTRCM primitives.
"""
import math

A = 0.8
C = 1.0
X = math.pi / 2

def q(x):
    return A * math.cos(x)

def lapse(x):
    return math.exp(-q(x))

def metric_tt(x):
    return -C*C*lapse(x)**2

def coordinate_acceleration(beta):
    # For ds^2 = -alpha(x)^2 c^2 dt^2 + beta^2 dx^2:
    # at initially dx/dt=0, d2x/dt2 = -Gamma^x_tt
    # Gamma^x_tt = -(1/(2 beta^2)) d_x g_tt.
    # So d2x/dt2 = +(1/(2 beta^2)) d_x g_tt.
    h = 1e-5
    d_gtt = (metric_tt(X+h)-metric_tt(X-h))/(2*h)
    return d_gtt/(2*beta**2)

def proper_static_accel(beta):
    # Signed acceleration required to remain at rest, measured
    # in local orthonormal spatial direction.
    h = 1e-5
    d_log_lapse = (math.log(lapse(X+h)) -
                   math.log(lapse(X-h)))/(2*h)
    return C*C*d_log_lapse/beta

def main():
    # Same stationary-clock comparison alpha(x) for both beta choices.
    assert math.isclose(lapse(0)/lapse(math.pi), math.exp(-2*A),
                        rel_tol=1e-12)
    for beta in (1., 2.):
        qprime = -A * math.sin(X)
        expected_coordinate = C*C*lapse(X)**2*qprime / beta**2
        expected_proper_static = -C*C*qprime/beta
        calculated_coordinate = coordinate_acceleration(beta)
        calculated_static = proper_static_accel(beta)
        assert math.isclose(calculated_coordinate, expected_coordinate,
                            rel_tol=1e-9, abs_tol=1e-9)
        assert math.isclose(calculated_static, expected_proper_static,
                            rel_tol=1e-9, abs_tol=1e-9)
        print(f"beta={beta}: lapse={lapse(X):.6f}, "
              f"coordinate_freefall={calculated_coordinate:.6f}, "
              f"proper_hold={calculated_static:.6f}")
    print("PASS: equal lapse profile does not fix spatial acceleration")

if __name__ == "__main__":
    main()
