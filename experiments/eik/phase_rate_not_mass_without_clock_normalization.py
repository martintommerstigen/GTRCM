#!/usr/bin/env python3
r"""Eik R78 — phase rate is not mass before clock normalization.

Observable phase relation
-------------------------
Suppose a sector accumulates phase

    phi = omega * tau.

Before tau has a physically fixed normalization, perform a positive clock
reparametrization

    tau' = a * tau.

The same phase history is written

    phi = omega' * tau'
with
    omega' = omega / a.

All dimensionless phase differences are unchanged.

Therefore omega by itself is not an invariant physical mass-like number until
the clock variable is physically normalized (for example as proper time of an
emergent metric, or by another regime-defined standard).

Exact rational audit
--------------------
For many rational omega, tau and scale factors a, verify:
    omega*tau = (omega/a)*(a*tau).

Also compare two sectors:
    omega1/omega2
is invariant under a COMMON clock rescaling, but individual omega values are
not. Relative mass ratios can therefore become meaningful before one absolute
unit is fixed, provided both sectors use the same physical clock relation.

Status: elementary reparametrization DER / exact DEM / NEG.
"""

from fractions import Fraction as F
import json

OMEGAS=(F(1,3),F(2),F(7,5),F(-4,3))
TAUS=(F(0),F(1,7),F(3,2),F(11,5))
SCALES=(F(1,5),F(1,2),F(2),F(7,3))


def verify():
    checks=0
    examples=[]
    for omega in OMEGAS:
        for tau in TAUS:
            for a in SCALES:
                tau2=a*tau
                omega2=omega/a
                assert omega*tau == omega2*tau2
                checks+=1
                if len(examples)<8:
                    examples.append({
                        "omega":str(omega),
                        "tau":str(tau),
                        "clock_scale_a":str(a),
                        "omega_prime":str(omega2),
                        "tau_prime":str(tau2),
                        "phase":str(omega*tau),
                    })

    ratio_checks=0
    for w1 in OMEGAS:
        for w2 in OMEGAS:
            if w2==0:
                continue
            for a in SCALES:
                assert (w1/a)/(w2/a)==w1/w2
                ratio_checks+=1

    # Explicit gauge witness: many omega values represent same phase law after
    # compensating clock scale.
    omega=F(6)
    tau=F(1,4)
    equivalent=[]
    for a in SCALES:
        equivalent.append((omega/a,a*tau))
        assert (omega/a)*(a*tau)==omega*tau
    assert len({w for w,_ in equivalent})==len(SCALES)

    result={
        "status":"PASS",
        "phase_invariance_checks":checks,
        "relative_rate_ratio_checks":ratio_checks,
        "examples":examples,
        "explicit_same_phase_different_rates":[
            {"omega_prime":str(w),"tau_prime":str(t)}
            for w,t in equivalent
        ],
        "claim":(
            "A phase-accumulation rate is clock-gauge dependent before the clock "
            "normalization is physically fixed. Only the phase omega*tau and "
            "common-clock rate ratios are invariant under a shared rescaling."
        ),
        "gtrcm_consequence":(
            "R77 supplies a mass-LIKE invariant sector label only after GTRCM "
            "has generated a common physically normalized time comparison. "
            "Identifying omega with rest mass requires the later Lorentz/proper-"
            "time regime; doing it earlier would reify a coordinate choice."
        ),
        "not_claimed":[
            "proper time is pure gauge",
            "mass ratios are always directly observable",
            "general coordinate invariance alone derives mass",
            "the metric/proper-time normalization has been generated",
        ],
    }
    print(json.dumps(result,indent=2,sort_keys=True))
    return result


if __name__=="__main__":
    verify()
