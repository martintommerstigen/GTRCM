#!/usr/bin/env python3
"""
Runde 2 (Claude, 2026-11-28): hvilke av R95V-R97V-paastandene er finjusterte
(gjelder bare i r*) og hvilke er robuste (gjelder i et aapent intervall av r)?

Uavhengig 4-tilstands drept generator, bygd fra R95V C414-beskrivelsen:
 tilstander (Z,F); klokkeflipp (z,f)->(1-z,1) rate 1; (z,1)->(z,0) rate r;
 stopp med rate u ved Z=0, v ved Z=1; u = 6v/(1+v); start (0,0).
Hypotese 0: v=5, hypotese 1: v=4 (R95V C416 / R97V C440).
REP/DER/DEM i valgt endelig modell; ingen GEN.
"""
import math, json, sys
import numpy as np

STATES = [(0,0), (0,1), (1,0), (1,1)]
IDX = {s: i for i, s in enumerate(STATES)}

def stop_law(v, r):
    u = 6*v/(1+v)
    G = np.zeros((4, 4)); kill = np.zeros(4)
    for (z, f), i in IDX.items():
        k = u if z == 0 else v
        kill[i] = k
        j = IDX[(1-z, 1)]; G[i, j] += 1.0; G[i, i] -= 1.0
        if f == 1:
            j = IDX[(z, 0)]; G[i, j] += r; G[i, i] -= r
        G[i, i] -= k
    N = np.linalg.inv(-G)
    p = N[IDX[(0,0)], :]*kill            # P(stopp i tilstand s | start (0,0))
    return {s: float(p[IDX[s]]) for s in STATES}

def B_formula(v, r):
    return (r*v*v + 2*r*v + 7*r + 7*(v+1)**2)/(7*(r+v+1)*(r*(v+1) + 7*v + 1))

def first_tv_loss(P0, P1, nmax=60):
    """Minste n der parity-only (W=Z xor F) mister TV mot full (Z,F), iid-forsoek.
    Kriterium (R97V C442-C443): tap ved n iff en XOR-klasse inneholder poster med
    likelihood-ratio paa begge sider av 1."""
    lq = {s: math.log(P1[s]/P0[s]) for s in STATES}
    w0 = sorted([lq[(0,0)], lq[(1,1)]]); w1 = sorted([lq[(0,1)], lq[(1,0)]])
    for n in range(1, nmax+1):
        for k in range(0, n+1):
            lo = (n-k)*w0[0] + k*w1[0]; hi = (n-k)*w0[1] + k*w1[1]
            if lo < 0 < hi:
                return n
    return None

def main():
    rstar = (math.sqrt(849) - 17)/8
    out = {"r_star": rstar}
    # Kontroll mot R95V/R97V sine tall
    P0, P1 = stop_law(5, rstar), stop_law(4, rstar)
    out["check_B_formula_max_abs_err"] = max(abs((P[(0,1)]+P[(1,1)]) - B_formula(v, r))
        for v in (4, 5) for r in (0.0, 0.7, rstar, 2.3) for P in [stop_law(v, r)])
    out["check_checkerboard_P0_minus_P1"] = {str(s): P0[s]-P1[s] for s in STATES}
    out["check_q"] = {str(s): P1[s]/P0[s] for s in STATES}
    out["check_n_star_at_rstar"] = first_tv_loss(P0, P1)
    # Skann i r
    rs = np.round(np.arange(0.05, 6.0001, 0.0005), 6)
    rows = []
    for r in rs:
        P0, P1 = stop_law(5, r), stop_law(4, r)
        d = {s: P0[s]-P1[s] for s in STATES}
        marg_flag = (P0[(0,1)]+P0[(1,1)]) - (P1[(0,1)]+P1[(1,1)])
        xor_single_ok = (d[(0,0)]*d[(1,1)] >= 0) and (d[(0,1)]*d[(1,0)] >= 0)
        rows.append((float(r), marg_flag, xor_single_ok, first_tv_loss(P0, P1)))
    # Intervaller rundt r*
    i0 = int(np.argmin(np.abs(rs - rstar)))
    def interval(pred):
        if not pred(rows[i0]): return None
        lo = i0; hi = i0
        while lo-1 >= 0 and pred(rows[lo-1]): lo -= 1
        while hi+1 < len(rows) and pred(rows[hi+1]): hi += 1
        return [rows[lo][0], rows[hi][0]]
    out["marginal_flag_zero_crossings"] = [rows[i][0] for i in range(1, len(rows))
                                          if rows[i-1][1]*rows[i][1] <= 0]
    out["xor_single_shot_tv_equal_interval"] = interval(lambda t: t[2])
    out["n_star_equals_5_interval"] = interval(lambda t: t[3] == 5)
    ns = {}
    for r, _, _, n in rows:
        ns.setdefault(str(n), [r, r]); ns[str(n)][1] = r
    out["n_star_ranges_over_scan"] = ns
    json.dump(out, sys.stdout, indent=1); print()

if __name__ == "__main__":
    main()
