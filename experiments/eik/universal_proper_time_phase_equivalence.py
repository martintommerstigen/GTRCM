#!/usr/bin/env python3
r"""Eik R79 — universal proper-time phase response as an equivalence test.

Framework ASSUMED
-----------------
A relativistic regime has already generated:
- one physically normalized proper-time comparison Delta tau between two paths;
- several stable phase-rate sectors omega_i;
- phase accumulation
      Delta phi_i = omega_i * Delta tau.

Then universal geometric coupling predicts

      Delta phi_i / omega_i = Delta tau

for every sector i.

This is an operational equivalence-principle style statement:
different matter sectors can have different intrinsic phase rates/masses, but
after dividing out that intrinsic response scale they infer the same geometry.

Non-universal control
---------------------
Let sector-specific anomalous couplings beta_i modify the phase:

      Delta phi_i = omega_i * (1+beta_i) * Delta tau.

Then normalized inferred proper times disagree whenever beta_i differ.

This does NOT derive universal gravity. It gives a scale-free cross-sector
falsifier once proper time and phase sectors already exist.

Status: established relativistic-phase structure / exact DER / DEM / OPEN.
"""

from fractions import Fraction as F
import json

OMEGAS=(F(1,2),F(1),F(7,3),F(5),F(11,2))
DELTA_TAUS=(F(1,100),F(3,17),F(-2,9))
BETAS=(F(0),F(1,1000),F(-1,500),F(1,100),F(0))


def universal_phase(omega,dtau):
    return omega*dtau


def anomalous_phase(omega,dtau,beta):
    return omega*(1+beta)*dtau


def verify():
    universal_checks=0
    universal_rows=[]
    for dtau in DELTA_TAUS:
        inferred=[]
        for omega in OMEGAS:
            dphi=universal_phase(omega,dtau)
            tau_hat=dphi/omega
            assert tau_hat==dtau
            inferred.append(tau_hat)
            universal_checks+=1
        assert len(set(inferred))==1
        universal_rows.append({
            "Delta_tau":str(dtau),
            "inferred_by_all_sectors":str(inferred[0]),
        })

    anomalous_rows=[]
    violation_checks=0
    for dtau in DELTA_TAUS:
        inferred=[]
        for omega,beta in zip(OMEGAS,BETAS):
            dphi=anomalous_phase(omega,dtau,beta)
            tau_hat=dphi/omega
            assert tau_hat==(1+beta)*dtau
            inferred.append(tau_hat)
            violation_checks+=1
        assert len(set(inferred))>1
        anomalous_rows.append({
            "Delta_tau":str(dtau),
            "sector_betas":list(map(str,BETAS)),
            "inferred_times":list(map(str,inferred)),
            "universal_geometry_test_passes":False,
        })

    # Mass/rate scale cancels completely in normalized geometry response.
    for i,w1 in enumerate(OMEGAS):
        for w2 in OMEGAS[i+1:]:
            for dtau in DELTA_TAUS:
                assert universal_phase(w1,dtau)/w1 == universal_phase(w2,dtau)/w2

    result={
        "status":"PASS",
        "phase_rates":list(map(str,OMEGAS)),
        "universal_response_checks":universal_checks,
        "anomalous_response_checks":violation_checks,
        "universal_examples":universal_rows,
        "nonuniversal_control":anomalous_rows,
        "operational_equivalence_test":
            "Delta_phi_i / omega_i is sector-independent",
        "claim":(
            "Once a common physically normalized proper-time relation and "
            "phase-rate sectors exist, universal metric coupling has a direct "
            "cross-sector signature: normalized phase shifts agree independently "
            "of the sector's intrinsic rate. Sector-specific couplings violate "
            "this equality."
        ),
        "gtrcm_consequence":(
            "The equivalence principle need not be implemented by defining two "
            "masses equal. GTRCM can instead demand/test that diverse stable "
            "individuations couple to one generated clock/causal geometry. "
            "The difficult GEN problem is producing that common geometry and "
            "universal coupling, not the algebraic phase comparison."
        ),
        "not_claimed":[
            "proper time or metric is derived here",
            "the equivalence principle follows from P0-P11",
            "phase tests exhaust all possible equivalence-principle violations",
            "Einstein equations or Newton's constant are derived",
        ],
    }
    print(json.dumps(result,indent=2,sort_keys=True))
    return result


if __name__=="__main__":
    verify()
