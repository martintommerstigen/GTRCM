#!/usr/bin/env python3
"""
Runde 5 (Gitter, 2026-11-28): svar paa Aapnings fire innvendinger til PR #183.

(1) Maal treghet operativt som m_eff = F/a, ikke som videreforingsforhold R.
    Kraft: en svak gradient i a over proeven, a(x) = a + eps*(x - xc).
    Den kobler til phi^2, og forventet kraft er F = eps*M_R/2.
    Akselerasjonen maales tidlig: X(t) ~ a t^2/2, med +eps og -eps (antisymmetrisert).
(1b) Forklar gap-8-avviket: kjoer R ved U = +-0.02 og U = 0 over T = 150.
(3) Historisk Mach: endrer en bakgrunn av boelger fra fjern aktivitet (historie) m_eff?
REP/DEM/NEG; ingen GEN.
"""
import math, json, sys
import numpy as np

A, B_, C_, D = -0.1875, 1.0, 1.0, 0.12
PHI = math.sqrt(4*abs(A)/B_); XI = math.sqrt(D/abs(A))
h = 0.25; L = 256.0; n = int(L/h); x = np.arange(n)*h; dl = D/h**2; dt = 0.02
XC = 128.0; WIN = (x > 114.0) & (x < 142.0)   # innenfor gap/2 = 4 fra proevens vegger ved gap 8

def dom(a, b):
    w = 0.5*XI; return 0.5*(np.tanh((x-a)/w) - np.tanh((x-b)/w))

def force(p, buf, afield):
    buf[1:-1] = p; buf[0] = p[-1]; buf[-1] = p[0]; p2 = p*p
    return p*(afield + p2*(B_ - C_*p2)) + dl*(buf[:-2] + buf[2:] - 2*p)

def config(gap):
    parts = [dom(118.0, 138.0)]
    if gap is not None:
        for k in range(4):
            parts.append(dom(118.0 - gap - 20.0*(k+1) - gap*k, 118.0 - gap - 20.0*k - gap*k))
            parts.append(dom(138.0 + gap + 20.0*k + gap*k, 138.0 + gap + 20.0*(k+1) + gap*k))
    p = PHI*sum(parts); buf = np.empty(n+2); a0 = np.full(n, A)
    for _ in range(int(20.0/dt)): p = p + dt*force(p, buf, a0)
    return p

def com(p):
    w = p*p*WIN; return np.sum(w*x)/np.sum(w)

def run(p, v, afield, T):
    buf = np.empty(n+2); p = p.copy(); v = v.copy(); x0 = com(p)
    for _ in range(int(T/dt)):
        v = v + dt*force(p, buf, afield); p = p + dt*v
    return com(p) - x0

def m_eff(p0, eps=2e-4, T=10.0, bath=0.0, seed=0):
    rng = np.random.default_rng(seed)
    v0 = np.zeros(n)
    if bath > 0:   # boelger skapt av fjern aktivitet: tilfeldig hastighetsfelt utenfor proeven, glattet
        noise = rng.standard_normal(n)*(~WIN)
        k = np.exp(-0.5*((np.arange(-40, 41)*h)/1.5)**2); noise = np.convolve(noise, k/k.sum(), mode='same')
        v0 = bath*noise/np.std(noise[~WIN])
        # la boelgene naa proeven foerst (historie), uten kraft
        buf = np.empty(n+2); p = p0.copy(); a0 = np.full(n, A)
        for _ in range(int(60.0/dt)):
            v0 = v0 + dt*force(p, buf, a0); p = p + dt*v0
        p0 = p
    MR = h*np.sum(p0**2*WIN)
    dxp = run(p0, v0, np.where(WIN, A + eps*(x - XC), A), T)
    dxm = run(p0, v0, np.where(WIN, A - eps*(x - XC), A), T)
    acc = (dxp - dxm)/2.0*2.0/T**2
    F = eps*MR/2.0
    g = (np.roll(p0, -1) - np.roll(p0, 1))/(2*h); Mtr = h*np.sum(g**2*WIN)
    return {"F": F, "a": acc, "m_eff=F/a": F/acc, "M_trans": Mtr, "M_R": MR}

def main():
    out = {}
    for name, gap in (("isolert", None), ("gap8", 8.0), ("gap16", 16.0)):
        out[name] = m_eff(config(gap))
    p8 = config(8.0); g8 = (np.roll(p8, -1) - np.roll(p8, 1))/(2*h)
    a0 = np.full(n, A)
    out["gap8_R_T150"] = {str(U): (run(p8, -U*g8*WIN, a0, 150.0)/(U*150.0) if U else run(p8, 0*g8, a0, 150.0))
                          for U in (0.02, -0.02, 0.0)}
    iso = config(None)
    for b in (0.02, 0.05):
        ms = [m_eff(iso, bath=b, seed=s)["m_eff=F/a"] for s in range(4)]
        out[f"bath_{b}"] = {"m_eff_mean": float(np.mean(ms)), "m_eff_sd": float(np.std(ms))}
    json.dump(out, sys.stdout, indent=1, default=float); print()

if __name__ == "__main__":
    main()
