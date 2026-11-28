#!/usr/bin/env python3
"""
Runde 1b (Claude, 2026-11-28).
(i)  Laasevindu: for hvilke a staar lukningene stille paa h=1, og paa h=1/4?
(ii) Impulsrespons: gi en generert lukning hastighetsfeltet -U dPhi/dx under den
     kanoniske andreordens kompletteringen (phi_tt = -dE/dphi) som NR-2026-10-05-01
     selv brukte, og maal faktisk forflytning. Sammenlign h=1 med h=1/4.
REP/DEM i valgt leketoey; ingen GEN.
"""
import math, json, sys
import numpy as np
sys.path.insert(0, __import__("os").path.dirname(__import__("os").path.abspath(__file__)))
from r1_pinning import regenerate, refine, components, D

B_, C_ = 1.0, 1.0

def force(phi, a, d_lat, buf):
    buf[:,1:-1] = phi; buf[:,0] = phi[:,-1]; buf[:,-1] = phi[:,0]
    p2 = phi*phi
    return phi*(a + p2*(B_ - C_*p2)) + d_lat*(buf[:,:-2] + buf[:,2:] - 2.0*phi)

def relax(phi, a, d_lat, t, dt):
    phi = phi.copy(); buf = np.empty((phi.shape[0], phi.shape[1]+2))
    for _ in range(int(round(t/dt))): phi += dt*force(phi, a, d_lat, buf)
    return phi

def active_len(phi, h, thr=0.3):
    return h*np.sum(np.abs(phi) > thr, axis=1)

def window(phi0, a_values, k, t=2400.0):
    h = 1.0/k; pf = refine(phi0, k) if k > 1 else phi0.copy()
    d_lat = D/h**2; dt = min(0.02, 0.2/d_lat)
    out = {}
    for a in a_values:
        p_short = relax(pf, a, d_lat, 20.0, dt)          # la plataa-amplituden tilpasse seg
        p_long = relax(p_short, a, d_lat, t, dt)
        dlen = active_len(p_long, h) - active_len(p_short, h)
        out[f"{a:.4f}"] = {"median_change_active_length": float(np.median(dlen)),
                           "min": float(np.min(dlen)), "max": float(np.max(dlen))}
    return out

def single_bubble(phi_row, thr=0.3):
    """Behold én sammenhengende aktiv region (den lengste), sett resten til 0."""
    act = np.abs(phi_row) > thr; n = len(act)
    if act.all() or not act.any(): return None
    start = int(np.argmax(~act)); best, cur, cur_start = (0, 0), 0, None
    idx = [(start + i) % n for i in range(n)]
    for i in idx + [idx[0]]:
        if act[i]:
            if cur == 0: cur_start = i
            cur += 1
        else:
            if cur > best[0]: best = (cur, cur_start)
            cur = 0
    L, s = best; keep = np.zeros(n, bool)
    for j in range(-2, L+2): keep[(s + j) % n] = True
    out = np.where(keep, phi_row, 0.0)
    return out

def center(phi, h):
    n = phi.shape[-1]; ang = 2*np.pi*np.arange(n)/n; w = phi**2
    z = np.sum(w*np.exp(1j*ang), -1)
    return np.angle(z)*n*h/(2*np.pi)

def impulse(bubble, a, k, U_values, T=300.0):
    h = 1.0/k; d_lat = D/h**2
    pf = refine(bubble[None, :], k) if k > 1 else bubble[None, :].copy()
    pf = relax(pf, a, d_lat, 200.0, min(0.02, 0.2/d_lat))
    res = {}
    for U in U_values:
        phi = pf.copy(); buf = np.empty((1, phi.shape[1]+2))
        grad = (np.roll(phi, -1, -1) - np.roll(phi, 1, -1))/(2*h)
        v = -U*grad
        dt = min(0.02, 0.2/math.sqrt(d_lat))
        x0 = center(phi, h); L = phi.shape[1]*h
        for _ in range(int(round(T/dt))):
            v += dt*force(phi, a, d_lat, buf); phi += dt*v
        dx = (center(phi, h) - x0 + L/2) % L - L/2
        res[f"U={U}"] = {"displacement": float(dx[0]), "free_translation_U*T": U*T,
                         "ratio": float(dx[0]/(U*T))}
    return res

def main():
    phi = regenerate()
    alive = np.sum(phi**2, 1) > 1e-6
    p = phi[alive]
    out = {}
    a_vals = [-0.150, -0.165, -0.175, -0.180, -0.1850, -0.1875, -0.1900, -0.200, -0.215]
    out["window_h1"] = window(p, a_vals, 1)
    out["window_h1/4"] = window(p, a_vals, 4)
    comp = components(phi)
    r = int(np.flatnonzero(alive & (comp >= 1))[0])
    bub = single_bubble(phi[r])
    out["impulse_replica"] = r
    Us = [0.005, 0.02, 0.05, 0.1, 0.2]
    out["impulse_h1_a=-0.18"] = impulse(bub, -0.18, 1, Us)
    out["impulse_h1_a=-0.1875"] = impulse(bub, -0.1875, 1, Us)
    out["impulse_h1/4_a=-0.1875"] = impulse(bub, -0.1875, 4, Us)
    json.dump(out, sys.stdout, indent=1); print()

if __name__ == "__main__":
    main()
