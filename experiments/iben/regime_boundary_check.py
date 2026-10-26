"""Iben Rolf, 2026-10-26.
Independent numerical REP/DER/DEM of a wave crossing two identical-dispersion
bulk regimes with different kinetic normalization. Not empirical cosmology.
Python 3.10+, NumPy, SciPy. Run from repo root:
    python experiments/iben/regime_boundary_check.py
"""
import json
import numpy as np
from scipy.integrate import solve_ivp

MU = 0.7
KL, KR = 1.0, 4.0
LNR = np.log(KR / KL)

def Kfun(x, width):
    return np.exp(LNR * (1 + np.tanh(x / width)) / 2)

def scatter(k, width):
    """Integrate (K u')' + K*k*k*u=0 with left incidence.

    The chosen domain wall is phi(x)=tanh(x/width). Only width=sqrt(2)
    solves the static phi equation of the specified full action.
    """
    xend = max(24 * width, 25.0)
    xmin, xmax = -xend, xend
    left, right = Kfun(xmin, width), Kfun(xmax, width)

    def rhs(x, y):
        K = Kfun(x, width)
        u, p = y[:2], y[2:]
        return np.r_[p / K, -k * k * K * u]

    # Basis 0: left incoming, basis 1: left outgoing.
    y0 = np.array([1+0j, 1+0j, 1j*k*left, -1j*k*left])
    sol = solve_ivp(rhs, (xmin, xmax), y0, rtol=4e-11,
                    atol=4e-12, max_step=min(.02, width / 8))
    if not sol.success:
        raise RuntimeError(sol.message)
    u1, u2, p1, p2 = sol.y[:, -1]
    refl = -(p1 - 1j*k*right*u1) / (p2 - 1j*k*right*u2)
    trans = u1 + refl*u2
    R, T = abs(refl)**2, (right / left)*abs(trans)**2
    return dict(k=k, width=width, R=float(R), T=float(T),
                flux_error=float(abs(R+T-1)))

def main():
    sharp_r=(KL-KR)/(KL+KR)
    sharp_R=sharp_r**2
    sharp_T=4*KL*KR/(KL+KR)**2
    scans=[scatter(k, width) for width in (.08, .5, 2**.5, 3.)
           for k in (.3, 1., 3.)]
    bulk=[dict(k=k, omega_L=float(np.hypot(k,MU)),
               omega_R=float(np.hypot(k,MU))) for k in (.3,1.,3.)]
    out=dict(
        action="L=1/2(phi_t^2-phi_x^2)-(phi^2-1)^2/4+K(phi)/2*(chi_t^2-chi_x^2-mu^2 chi^2)",
        K_of_phi="exp(ln(4)*(1+phi)/2)", mu=MU, KL=KL, KR=KR,
        sharp=dict(r=sharp_r,R=sharp_R,T=sharp_T),
        bulk=bulk, scans=scans)
    print(json.dumps(out, indent=2))
    assert abs(sharp_R+sharp_T-1)<1e-14
    assert max(s["flux_error"] for s in scans)<1e-7
    assert abs(next(s["R"] for s in scans if s["width"]==.08 and s["k"]==1.)-sharp_R)<.01
    assert next(s["R"] for s in scans if s["width"]==3. and s["k"]==3.)<1e-8

if __name__=="__main__":
    main()
