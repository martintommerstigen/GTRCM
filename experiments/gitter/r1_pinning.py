#!/usr/bin/env python3
"""
Runde 1 (Claude, 2026-11-28): er lukningene i NR-2026-10-05-01 gitterlaaste?

Viderefører Tuvas kontrollforslag (tuva/clock-holonomy-response-2026-10-21,
notes/2026-10-23_tuva_source_audit_mass_gravity.md, punkt 1-3):
  1. samme parametre og seed  -> gjenskaper profilene bit for bit
  2. alternative gradientestimater paa samme profiler (kant vs sentral)
  3. variert gitteravstand med konsistent skalering av diffusjon og maaling
Eget tillegg: lang stille kjoring (pinning-test) og forfining av gitteret.

Status: REP/DEM/NEG-kandidat i den valgte leketoey-modellen. Ingen GEN.
"""
import math, sys, json
import numpy as np

A, B, C, D = -0.18, 1.0, 1.0, 0.12          # samme som Params() i main
N, DT, WARM, QUIET = 256, 0.02, 12_000, 12_000
NOISE, INIT = 0.12, 0.03

def lap(phi):
    return np.roll(phi, 1, -1) + np.roll(phi, -1, -1) - 2.0 * phi

def drift(phi, d_lat):
    return A*phi + B*phi**3 - C*phi**5 + d_lat*lap(phi)

def regenerate(replicas=24, seed=12345):
    """Identisk RNG-sekvens som falsify_shared_density.simulate_batch."""
    rng = np.random.default_rng(seed)
    phi = INIT * rng.standard_normal((replicas, N))
    s = math.sqrt(DT)
    for _ in range(WARM):
        phi += DT*drift(phi, D) + s*NOISE*rng.standard_normal(phi.shape)
    for _ in range(QUIET):
        phi += DT*drift(phi, D)
    return phi

def quiet_run(phi, d_lat, t_total, dt=DT, checkpoints=()):
    """Deterministisk (stoeyfri) dynamikk; returnerer profiler ved sjekkpunkter.
    Samme likning som drift(), men skrevet uten pow() for fart (ikke bitlik)."""
    out, phi = {}, phi.copy()
    buf = np.empty((phi.shape[0], phi.shape[1]+2))
    steps = int(round(t_total/dt)); cps = {int(round(c/dt)): c for c in checkpoints}
    for k in range(1, steps+1):
        buf[:,1:-1] = phi; buf[:,0] = phi[:,-1]; buf[:,-1] = phi[:,0]
        p2 = phi*phi
        phi += dt*(phi*(A + p2*(B - C*p2)) + d_lat*(buf[:,:-2] + buf[:,2:] - 2.0*phi))
        if k in cps: out[cps[k]] = phi.copy()
    return out

def components(phi, thr=0.3):
    act = np.abs(phi) > thr
    return np.array([0 if not r.any() else (1 if r.all() else int(np.sum((~np.roll(r,1)) & r))) for r in act])

def refine(phi, k):
    """Lineaer periodisk interpolasjon til gitteravstand h=1/k."""
    n = phi.shape[-1]; x = np.arange(n); xf = np.arange(n*k)/k
    return np.stack([np.interp(xf, np.append(x, n), np.append(r, r[0])) for r in phi])

def main():
    phi = regenerate()
    mr = np.sum(phi**2, 1)
    edge = np.sum((np.roll(phi,-1,-1)-phi)**2, 1)
    cen = np.sum((0.5*(np.roll(phi,-1,-1)-np.roll(phi,1,-1)))**2, 1)
    alive = mr > 1e-6
    res = {"check_replica5_MR": mr[5], "check_replica10_MR": mr[10],
           "check_replica5_Mtrans_central": cen[5], "check_replica10_Mtrans_central": cen[10]}
    # --- Tuva punkt 2: kant- vs sentraldifferanse paa samme profiler
    res["corr_MR_central"] = float(np.corrcoef(mr[alive], cen[alive])[0,1])
    res["corr_MR_edge"] = float(np.corrcoef(mr[alive], edge[alive])[0,1])
    res["edge_over_central_mean"] = float(np.mean(edge[alive]/cen[alive]))
    res["edge_over_central_range"] = [float(np.min(edge[alive]/cen[alive])), float(np.max(edge[alive]/cen[alive]))]
    res["pair_5_10_edge"] = [float(edge[5]), float(edge[10]), float(abs(edge[5]-edge[10])/(0.5*(edge[5]+edge[10])))]
    # --- Pinning-test: fortsett stille dynamikk paa h=1 mye lenger
    cps = (240.0, 2400.0, 6000.0)
    long = quiet_run(phi, D, 6000.0, checkpoints=cps)
    res["h1_MR_ratio_after"] = {str(t): [float(np.min(np.sum(p**2,1)[alive]/mr[alive])), float(np.max(np.sum(p**2,1)[alive]/mr[alive]))] for t,p in long.items()}
    res["h1_max_abs_change_after_6000"] = float(np.max(np.abs(long[6000.0]-phi)))
    # --- Tuva punkt 3: forfin gitteret, skaler diffusjon D/h^2, maal M_R = h*sum phi^2
    res["refined"] = {}
    for k in (2, 4, 8):
        h = 1.0/k
        pf = refine(phi[alive], k)
        d_lat = D/h**2
        dt = min(DT, 0.2/d_lat)
        snaps = quiet_run(pf, d_lat, 2400.0, dt=dt, checkpoints=(60.0, 240.0, 1200.0, 2400.0))
        mr0 = h*np.sum(pf**2, 1)
        row = {}
        for t, p in sorted(snaps.items()):
            m = h*np.sum(p**2, 1)
            row[str(t)] = {"MR_ratio_median": float(np.median(m/mr0)),
                           "MR_ratio_min": float(np.min(m/mr0)), "MR_ratio_max": float(np.max(m/mr0)),
                           "components_median": float(np.median(components(p)))}
        res["refined"][f"h=1/{k}"] = row
    json.dump(res, sys.stdout, indent=1, default=float); print()

if __name__ == "__main__":
    main()
