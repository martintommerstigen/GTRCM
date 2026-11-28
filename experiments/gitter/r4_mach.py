#!/usr/bin/env python3
"""
Runde 4 (Gitter, 2026-11-28): Machs prinsipp gjennom GTRCM.

A) Lokal leketoey (kontinuum h=1/4, Maxwell, kanonisk andreordens dynamikk):
   avhenger en lukning sin respons paa et stoet av andre lukninger rundt den?
B) Relasjonell (Weber/Sciama-type) kinetisk energi T = (k/2) m sum_j m_j (v.n_j)^2 / r_j:
   treghet uten omgivelser, universalitet for sammensatte legemer, anisotropi fra naer masse.
REP/DER/DEM/NEG; ingen GEN.
"""
import math, json, sys
import numpy as np

# ---------- A: lokal leketoey ----------
A, B_, C_, D = -0.1875, 1.0, 1.0, 0.12
PHI = math.sqrt(4*abs(A)/B_); XI = math.sqrt(D/abs(A))
h = 0.25; L = 256.0; n = int(L/h); x = np.arange(n)*h; dl = D/h**2; dt = 0.02

def dom(a, b):
    w = 0.5*XI
    return 0.5*(np.tanh((x-a)/w) - np.tanh((x-b)/w))

def force(p, buf):
    buf[1:-1] = p; buf[0] = p[-1]; buf[-1] = p[0]; p2 = p*p
    return p*(A + p2*(B_ - C_*p2)) + dl*(buf[:-2] + buf[2:] - 2*p)

def relax(p, t):
    buf = np.empty(n+2)
    for _ in range(int(t/dt)): p = p + dt*force(p, buf)
    return p

def com(p, mask):
    w = p*p*mask; return np.sum(w*x)/np.sum(w)

def probe_response(gap, U=0.02, T=150.0, n_env=4):
    """Proeve: domene [118,138]. Omgivelse: n_env domener paa hver side, avstand 'gap' fra proeven."""
    parts = [dom(118.0, 138.0)]
    if gap is not None:
        for k in range(n_env):
            parts.append(dom(118.0 - gap - 20.0*(k+1) - gap*k, 118.0 - gap - 20.0*k - gap*k))
            parts.append(dom(138.0 + gap + 20.0*k + gap*k, 138.0 + gap + 20.0*(k+1) + gap*k))
    p = relax(PHI*sum(parts), 20.0)
    mask = ((x > 112.0) & (x < 144.0)).astype(float)
    g = (np.roll(p, -1) - np.roll(p, 1))/(2*h)
    v = -U*g*mask
    x0 = com(p, mask); buf = np.empty(n+2)
    for _ in range(int(T/dt)):
        v = v + dt*force(p, buf); p = p + dt*v
    return (com(p, mask) - x0)/(U*T)

# ---------- B: relasjonell treghet ----------
def inertia_tensor(m, env_m, env_r, env_n, k):
    """I_ab = k m sum_j m_j n_a n_b / r_j  (Weber/Sciama-type relasjonell kinetisk energi)."""
    w = k*m*env_m/env_r
    return np.einsum('j,ja,jb->ab', w, env_n, env_n)

def main():
    out = {}
    out["A_isolated"] = probe_response(None)
    out["A_env_gap"] = {str(g): probe_response(g) for g in (2.0, 4.0, 8.0, 16.0)}
    rng = np.random.default_rng(1)
    N = 200_000
    n_hat = rng.standard_normal((N, 3)); n_hat /= np.linalg.norm(n_hat, axis=1)[:, None]
    r = rng.uniform(1.0, 100.0, N); m_env = rng.uniform(0.5, 1.5, N)
    k = 3.0/np.sum(m_env/r)                       # normaliser: isotrop treghet = m
    I1 = inertia_tensor(1.0, m_env, r, n_hat, k)
    out["B_isotropic_eigs_for_m=1"] = sorted(np.linalg.eigvalsh(I1).tolist())
    out["B_no_environment_inertia"] = float(np.trace(inertia_tensor(1.0, m_env[:0], r[:0], n_hat[:0], k)))
    # sammensatt legeme: to deler (m=0.3 og 0.7) bundet sammen -> treghet = sum
    Ic = inertia_tensor(0.3, m_env, r, n_hat, k) + inertia_tensor(0.7, m_env, r, n_hat, k)
    out["B_composite_inertia_over_source_mass"] = float(np.trace(Ic)/3/1.0)
    # anisotropi fra naer masse i virkelige tall: Sciama-normalisering G*sum(m/r)/c^2 ~ 1/2 (Omega=1)
    G, c = 6.674e-11, 2.998e8
    cosmic = 0.5
    def aniso(M, d):
        local = G*M/(d*c*c)
        Iiso = cosmic/3.0*np.eye(3); Iloc = local*np.diag([1.0, 0.0, 0.0])
        I = Iiso + Iloc; e = np.linalg.eigvalsh(I)
        return float((e[-1]-e[0])/np.mean(e))
    out["B_anisotropy_galaxy(1e12 Msun, 8 kpc)"] = aniso(1e12*1.989e30, 8.0*3.0857e19)
    out["B_anisotropy_sun(1 AU)"] = aniso(1.989e30, 1.496e11)
    out["B_anisotropy_earth(surface)"] = aniso(5.972e24, 6.371e6)
    out["HughesDrever_bound"] = 1e-20
    json.dump(out, sys.stdout, indent=1); print()

if __name__ == "__main__":
    main()
