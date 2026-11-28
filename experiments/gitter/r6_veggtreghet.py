#!/usr/bin/env python3
"""
Runde 6 (Gitter, 2026-11-28), svar paa Aapnings runde 6.

Aapning viste at tyngdepunktet av phi^2 blander deformasjon og forflytning:
  Xdd(0) = 2*eps*Var_{phi^2}(x)   =>   m_eff(0) = M_R / (4 Var).
Her maales translasjon ved veggenes posisjoner (|phi| = phi*/2, lineaer interpolasjon).
Senteret er gjennomsnittet av veggene, antisymmetrisert i +-eps.
Akselerasjonen tilpasses som X(t) = c0 + c1 t + a t^2/2 paa t i [2, 20], saa overgangen utelates.
Tre virkninger av boelgehistorien skilles:
  indre struktur (M_R, M_trans, bredde), kraft (eps*M_R/2) og motstand mot translasjon (m_wall = F/a_wall).
REP/DEM; ingen GEN.
"""
import json, sys, os
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import r5_aapning as r

h, x, n, A, dt, PHI = r.h, r.x, r.n, r.A, r.dt, r.PHI
SHAPES = {"bredde10": [(123.0, 133.0)], "bredde20": [(118.0, 138.0)], "to_x5": [(120.0, 125.0), (131.0, 136.0)]}

def build(parts):
    p = PHI*sum(r.dom(a, b) for a, b in parts); buf = np.empty(n+2); a0 = np.full(n, A)
    for _ in range(int(20.0/dt)): p = p + dt*r.force(p, buf, a0)
    return p

def walls(p, lo=110.0, hi=146.0):
    s = np.abs(p) - PHI/2; idx = np.where((x[:-1] > lo) & (x[:-1] < hi) & (np.sign(s[:-1]) != np.sign(s[1:])))[0]
    return x[idx] + h*s[idx]/(s[idx] - s[idx+1])

def bath_state(p0, amp, seed):
    if amp == 0: return p0.copy(), np.zeros(n)
    rng = np.random.default_rng(seed); win = r.WIN
    noise = rng.standard_normal(n)*(~win)
    k = np.exp(-0.5*((np.arange(-40, 41)*h)/1.5)**2); noise = np.convolve(noise, k/k.sum(), mode='same')
    v = amp*noise/np.std(noise[~win]); p = p0.copy(); buf = np.empty(n+2); a0 = np.full(n, A)
    for _ in range(int(60.0/dt)): v = v + dt*r.force(p, buf, a0); p = p + dt*v
    return p, v

def track(p, v, afield, T=20.0, every=10):
    buf = np.empty(n+2); p = p.copy(); v = v.copy(); ts, xs = [], []
    for k in range(int(T/dt)+1):
        if k % every == 0:
            w = walls(p); ts.append(k*dt); xs.append(np.mean(w) if len(w) else np.nan)
        v = v + dt*r.force(p, buf, afield); p = p + dt*v
    return np.array(ts), np.array(xs)

def measure(p0, amp=0.0, seed=0, eps=2e-4):
    p, v = bath_state(p0, amp, seed)
    MR = h*np.sum(p**2*r.WIN); g = (np.roll(p, -1) - np.roll(p, 1))/(2*h); MT = h*np.sum(g**2*r.WIN)
    w0 = r.WIN*p*p; X0 = np.sum(w0*x)/np.sum(w0); var = np.sum(w0*(x - X0)**2)/np.sum(w0)
    tp, xp = track(p, v, np.where(r.WIN, A + eps*(x - r.XC), A))
    tm, xm = track(p, v, np.where(r.WIN, A - eps*(x - r.XC), A))
    d = (xp - xm)/2.0; sel = (tp >= 2.0) & np.isfinite(d)
    c = np.polyfit(tp[sel], d[sel], 2); a_wall = 2*c[0]
    F = eps*MR/2.0
    return {"M_R": MR, "M_trans": MT, "Var": var, "F": F, "a_wall": a_wall,
            "m_wall": F/a_wall, "m_com0_Aapning": MR/(4*var), "n_walls": len(walls(p))}

def main():
    out = {}
    for name, parts in SHAPES.items():
        p0 = build(parts); base = measure(p0)
        ratios, mts, mrs, ok = [], [], [], 0
        for s in range(32):
            m = measure(p0, amp=0.1, seed=s)
            if m["n_walls"] == base["n_walls"] and np.isfinite(m["m_wall"]):
                ratios.append(m["m_wall"]/base["m_wall"]); mts.append(m["M_trans"]/base["M_trans"]); mrs.append(m["M_R"]/base["M_R"]); ok += 1
        se = lambda a: float(np.std(a)/np.sqrt(len(a))) if len(a) > 1 else float('nan')
        out[name] = {"base": base, "intakte_frø": ok,
                     "m_wall_ratio": [float(np.mean(ratios)), se(ratios)],
                     "M_trans_ratio": [float(np.mean(mts)), se(mts)],
                     "M_R_ratio": [float(np.mean(mrs)), se(mrs)]}
    json.dump(out, sys.stdout, indent=1, default=float); print()

if __name__ == "__main__":
    main()
