#!/usr/bin/env python3
r"""Eik R76 — record negentropy is not thermodynamic free energy by itself.

R75 found an exact information identity in a reversible copy model:

    record capacity = 1 - H_binary(R).

Temptation:
    call this capacity "free energy" or "thermodynamic resource".

Counterexample
--------------
Keep the SAME record distribution
    P(R=0)=q, P(R=1)=1-q,
so Shannon entropy and record capacity are fixed.

Compare two physical Hamiltonians with the same gap Delta:

    H_A: E(0)=0,     E(1)=Delta
    H_B: E(0)=Delta, E(1)=0.

Expected energies:
    <E>_A = (1-q) Delta
    <E>_B = q Delta.

At temperature T, in units k_B T = 1, nonequilibrium free-energy-like quantity

    F = <E> - H_nats

therefore differs between A and B even though the record capacity
    1 - H_bits(q)
is identical.

At q=1, both media have maximal one-bit record capacity:
- under H_A the ready state is ground, E=0;
- under H_B the same logical ready state is excited, E=Delta.

So information asymmetry alone does not determine energetic/thermodynamic cost.

Status: elementary statistical mechanics/information NEG / exact algebra + DEM.
"""

from fractions import Fraction as F
from math import log, log2
import json

QS=(F(1,2),F(3,4),F(9,10),F(1))
DELTAS=(F(1),F(3),F(10))


def h_bits(q:F)->float:
    probs=(q,1-q)
    return -sum(float(p)*log2(float(p)) for p in probs if p>0)


def h_nats(q:F)->float:
    probs=(q,1-q)
    return -sum(float(p)*log(float(p)) for p in probs if p>0)


def verify():
    rows=[]
    for q in QS:
        capacity=1-h_bits(q)
        for D in DELTAS:
            EA=float((1-q)*D)
            EB=float(q*D)
            S=h_nats(q)
            FA=EA-S
            FB=EB-S

            # Same information structure by construction.
            capA=capacity
            capB=capacity
            assert abs(capA-capB)<1e-15

            rows.append({
                "q":str(q),
                "Delta":str(D),
                "record_capacity_bits":round(capacity,12),
                "entropy_nats":round(S,12),
                "mean_energy_HA":round(EA,12),
                "mean_energy_HB":round(EB,12),
                "free_energy_like_HA_kT1":round(FA,12),
                "free_energy_like_HB_kT1":round(FB,12),
                "same_record_capacity":True,
                "same_free_energy":abs(FA-FB)<1e-12,
            })

    # Strong endpoint witness.
    q=F(1)
    D=F(10)
    assert 1-h_bits(q)==1
    assert float((1-q)*D)==0
    assert float(q*D)==10

    # For q != 1/2 the two Hamiltonians generally differ energetically.
    assert any(
        not row["same_free_energy"]
        for row in rows
        if row["q"]!="1/2"
    )

    result={
        "status":"PASS",
        "rows":rows,
        "endpoint_witness":{
            "q":"1",
            "record_capacity_bits":"1",
            "same_logical_ready_state_energy_under_HA":"0",
            "same_logical_ready_state_energy_under_HB":"10",
        },
        "claim":(
            "The information-theoretic record capacity from R75 is not a "
            "thermodynamic free energy by itself. The same logical asymmetry and "
            "Shannon entropy can have different energies and free energies under "
            "different physical Hamiltonians."
        ),
        "gtrcm_consequence":(
            "A full thermodynamic bridge must generate or identify the physical "
            "energy/work/temperature structure of the record medium. GTRCM may "
            "use record capacity as an operational information resource, but "
            "cannot rename it energy, free energy, or entropy production without "
            "additional regime physics."
        ),
        "not_claimed":[
            "F=<E>-H_nats is the full thermodynamic free energy in all settings",
            "Landauer is false",
            "information has no thermodynamic consequences",
            "record capacity and work value are never related under specified Hamiltonians",
        ],
    }
    print(json.dumps(result,indent=2,sort_keys=True))
    return result


if __name__=="__main__":
    verify()
