#!/usr/bin/env python3
"""
Runde 3 (Claude, 2026-11-28): NR-2026-10-05-01 sin «Next test», punkt 3,
i det eneste regimet runde 1 fant konsistent (kontinuum h=1/8, eksakt Maxwell).
Kildevirkning S(C): hvor raskt en fast proeve-lukning (lengde 20) trekkes inn mot
kilden C over et fast gap g0. Maales som 1/(tid til sammensmelting).
Treghet I(C) = M_trans(C) (kanonisk), mengde Q(C) = M_R(C).
Varier kildens stoerrelse og sammensetning (1 eller 2 domener).
REP/DEM i valgt leketoey; ingen GEN.
"""
import json, sys, math
import numpy as np

A, B_, C_, D = -0.1875, 1.0, 1.0, 0.12
PHI = math.sqrt(4*abs(A)/B_)               # Maxwell: phi*^2 = 4|a|/b
h = 1/8; L = 256.0; n = int(L/h); x = np.arange(n)*h; d_lat = D/h**2; dt = 0.02
xi = math.sqrt(D/abs(A))

def domain(x0, x1):
    w = 0.5*xi
    return 0.5*(np.tanh((x-x0)/w) - np.tanh((x-x1)/w))

def evolve_until_merge(phi, gap_lo, gap_hi, tmax=4000.0):
    buf = np.empty(n+2); t = 0.0
    mid = (x >= gap_lo) & (x <= gap_hi)
    while t < tmax:
        buf[1:-1] = phi; buf[0] = phi[-1]; buf[-1] = phi[0]
        p2 = phi*phi
        phi += dt*(phi*(A + p2*(B_ - C_*p2)) + d_lat*(buf[:-2] + buf[2:] - 2*phi))
        t += dt
        if mid.any() and np.min(np.abs(phi[mid])) > 0.5*PHI:
            return t, phi
    return None, phi

def measures(phi, sel):
    p = np.where(sel, phi, 0.0)
    mr = h*np.sum(p**2); g = (np.roll(p,-1)-np.roll(p,1))/(2*h); mt = h*np.sum(g**2)
    return mr, mt

def run_case(src_domains, g0=3.0):
    probe = (src_domains[-1][1] + g0, src_domains[-1][1] + g0 + 20.0)
    phi = PHI*(sum(domain(a, b) for a, b in src_domains) + domain(*probe))
    src_sel = x < src_domains[-1][1] + 0.5*g0
    # maal Q og I paa kilden alene etter avslapning til den egentlige veggprofilen
    src_alone = PHI*sum(domain(a, b) for a, b in src_domains)
    _, src_relaxed = evolve_until_merge(src_alone, 0.0, -1.0, tmax=100.0)
    mr, mt = measures(src_relaxed, np.ones(n, bool))
    walls = 2*len(src_domains)
    tm, _ = evolve_until_merge(phi.copy(), src_domains[-1][1], probe[0])
    return {"source_domains": src_domains, "Q_source": mr, "I_source_Mtrans": mt,
            "walls": walls, "merge_time": tm, "S=1/merge_time": (1/tm if tm else None)}

def main():
    cases = []
    for Ls in (10.0, 20.0, 40.0, 80.0):
        cases.append(run_case([(20.0, 20.0+Ls)]))
    gap_scan = {g: run_case([(20.0, 40.0)], g0=g)["merge_time"] for g in (2.0, 3.0, 4.0, 5.0)}
    cases.append(run_case([(20.0, 30.0), (38.0, 48.0)]))       # sammensatt: 2 domener
    cases.append(run_case([(20.0, 60.0), (68.0, 108.0)]))      # sammensatt, stoerre
    S = np.array([c["S=1/merge_time"] for c in cases]); I = np.array([c["I_source_Mtrans"] for c in cases])
    Q = np.array([c["Q_source"] for c in cases])
    out = {"cases": cases,
           "S_relative_spread": float((S.max()-S.min())/S.mean()),
           "S_over_I": [float(s/i) for s, i in zip(S, I)],
           "S_over_Q": [float(s/q) for s, q in zip(S, Q)],
           "merge_time_vs_gap": gap_scan, "xi": xi}
    json.dump(out, sys.stdout, indent=1, default=float); print()

if __name__ == "__main__":
    main()
