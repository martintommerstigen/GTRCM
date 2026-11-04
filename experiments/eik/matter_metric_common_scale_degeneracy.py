#!/usr/bin/env python3
r"""Eik R80 — common metric-scale / matter-rate degeneracy.

Purpose
-------
Expose a normalization circularity between the conditional mass bridge (R77)
and proper-time geometry (R79).

Observable phase:
    phi_i = omega_i * tau.

Apply a COMMON positive scale transformation:
    tau'     = a * tau
    omega_i' = omega_i / a
for every matter sector i.

Then:
    phi_i' = omega_i' tau' = omega_i tau
exactly.

Also:
    omega_i'/omega_j' = omega_i/omega_j.

Therefore all phase observables and mass/frequency ratios are unchanged by one
common global rescaling. Matter phases alone cannot fix an absolute metric/time
unit if all intrinsic rates are allowed to co-rescale.

This is primarily a units/conformal-normalization warning, not a claim of full
local Weyl gauge symmetry. A spacetime-dependent scale factor generally has
additional derivative/dynamical consequences unless the full theory is Weyl
invariant.

Status: elementary relational-scale DER / exact DEM / NEG against circular
absolute normalization.
"""

from fractions import Fraction as F
import json

OMEGAS=(F(1,3),F(2),F(7,5),F(11,2))
TAUS=(F(1,10),F(3,7),F(5,2))
SCALES=(F(1,7),F(1,2),F(3),F(11,4))


def verify():
    phase_checks=0
    ratio_checks=0
    rows=[]

    for a in SCALES:
        for tau in TAUS:
            original=[w*tau for w in OMEGAS]
            scaled=[(w/a)*(a*tau) for w in OMEGAS]
            assert scaled==original
            phase_checks+=len(OMEGAS)

            for i,w1 in enumerate(OMEGAS):
                for w2 in OMEGAS[i+1:]:
                    assert (w1/a)/(w2/a)==w1/w2
                    ratio_checks+=1

            rows.append({
                "common_scale_a":str(a),
                "tau":str(tau),
                "tau_prime":str(a*tau),
                "original_omegas":list(map(str,OMEGAS)),
                "scaled_omegas":list(map(str,(w/a for w in OMEGAS))),
                "phases":list(map(str,original)),
            })

    # Absolute rates differ under every nontrivial a.
    for a in SCALES:
        if a!=1:
            assert any(w/a!=w for w in OMEGAS)

    result={
        "status":"PASS",
        "phase_invariance_checks":phase_checks,
        "rate_ratio_invariance_checks":ratio_checks,
        "examples":rows,
        "claim":(
            "A common inverse rescaling of every intrinsic matter phase-rate "
            "and the proper-time unit leaves all phase observations and rate "
            "ratios unchanged. Matter clocks and metric time cannot mutually "
            "bootstrap an absolute common scale without an additional physical "
            "dimensionful reference or symmetry-breaking structure."
        ),
        "gtrcm_consequence":(
            "GTRCM should privilege dimensionless relational ratios and actual "
            "comparison outcomes. The absolute normalization of mass/time may be "
            "a regime convention or require a generated scale-setting mechanism; "
            "it cannot be derived by circularly defining mass from proper time "
            "and proper time from mass phase."
        ),
        "not_claimed":[
            "local Weyl transformations are gauge symmetries of nature",
            "all dimensionful constants are conventional",
            "metric conformal factor is unphysical in GR",
            "a scale-setting mechanism cannot emerge dynamically",
        ],
    }
    print(json.dumps(result,indent=2,sort_keys=True))
    return result


if __name__=="__main__":
    verify()
