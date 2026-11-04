#!/usr/bin/env python3
r"""Eik R72 — record redundancy and operational arrow are exactly reversible.

Framework ASSUMED
-----------------
Standard unitary quantum information.

System S begins in |+>. M record qubits R1...RM begin in |0>.
Sequential CNOTs S->R1, S->R2, ... generate increasingly large GHZ records.

After k copies:
    |Psi_k> =
      ( |0>_S |0...0>_{1..k} |0...0>_{rest}
      + |1>_S |1...1>_{1..k} |0...0>_{rest} ) / sqrt(2).

Operational quantities:
- readable_record_fragments = k;
- each copied fragment perfectly distinguishes the pointer bit;
- uncopied fragments carry no pointer information;
- minimum support of the simple phase witness is k+1 carriers:
      X_S X_R1 ... X_Rk.

Because each CNOT is its own inverse, applying the same record couplings again
in reverse order removes records one by one:
    k=M -> ... -> 0.

Thus redundancy and access-cost arrow grow and shrink under one reversible
fine law.

Status: standard unitary algebra / exact structural DER / DEM / NEG against a
fundamental arrow from record proliferation alone.
"""

import json

MAX_RECORDS=12


def forward_state_signature(M:int,k:int):
    """Two branch bitstrings describing exact pure superposition support."""
    branch0=(0,)+tuple(0 for _ in range(M))
    branch1=(1,)+tuple(1 if i<k else 0 for i in range(M))
    return branch0,branch1


def copied_fragment_info(M:int,k:int,j:int)->int:
    """1 bit if fragment j differs between the two branches, else 0."""
    b0,b1=forward_state_signature(M,k)
    # j=0..M-1 record corresponds tuple index j+1
    return int(b0[j+1] != b1[j+1])


def phase_witness_support(k:int)->int:
    return k+1  # S + every copied record


def cnot_toggle_signature(sig,record_index:int):
    """Apply exact classical action of CNOT S->R_j on both support branches."""
    out=[]
    for branch in sig:
        bits=list(branch)
        s=bits[0]
        bits[record_index+1] ^= s
        out.append(tuple(bits))
    return tuple(out)


def verify():
    M=MAX_RECORDS
    initial=forward_state_signature(M,0)

    # Forward construction.
    sig=initial
    forward=[]
    for k in range(0,M+1):
        expected=forward_state_signature(M,k)
        assert sig==expected

        infos=[copied_fragment_info(M,k,j) for j in range(M)]
        assert sum(infos)==k

        forward.append({
            "records_k":k,
            "readable_fragments":sum(infos),
            "global_pointer_information_bits":"1",
            "minimum_phase_witness_support":phase_witness_support(k),
            "record_information_pattern":infos,
        })

        if k<M:
            sig=cnot_toggle_signature(sig,k)

    # Reverse erasure using same physical CNOTs in reverse order.
    reverse=[]
    for k in range(M,0,-1):
        assert sig==forward_state_signature(M,k)
        sig=cnot_toggle_signature(sig,k-1)
        assert sig==forward_state_signature(M,k-1)
        infos=[copied_fragment_info(M,k-1,j) for j in range(M)]
        reverse.append({
            "after_erasing_record":k,
            "records_remaining":k-1,
            "readable_fragments":sum(infos),
            "minimum_phase_witness_support":phase_witness_support(k-1),
        })

    assert sig==initial

    # Fixed observer budget B gives an operational arrow during forward spread,
    # but the same threshold is crossed backwards during erasure.
    budgets=[]
    for B in (1,2,4,8):
        first_forward_inaccessible=B  # k+1 > B iff k>=B
        # At k=B, phase witness support B+1 exceeds budget.
        assert phase_witness_support(first_forward_inaccessible)>B
        # At k=B-1 it fits.
        assert phase_witness_support(B-1)<=B
        budgets.append({
            "access_budget":B,
            "first_forward_record_count_with_phase_outside_budget":B,
            "reverse_record_count_where_phase_reenters_budget":B-1,
        })

    result={
        "status":"PASS",
        "records":M,
        "forward":forward,
        "reverse":reverse,
        "returned_exactly_to_initial_support_state":sig==initial,
        "same_CNOT_couplings_build_and_erase_records":True,
        "fixed_budget_thresholds":budgets,
        "claim":(
            "Record redundancy and the support-cost of recovering global phase "
            "can grow monotonically along one chosen interaction sequence and "
            "shrink exactly under the reversed sequence. Record proliferation "
            "therefore creates an operational arrow for bounded observers but "
            "does not by itself generate a fundamental time arrow."
        ),
        "gtrcm_consequence":(
            "Irreversibility-for-S requires more than reversible record copying: "
            "it also requires an asymmetric physical condition such as initially "
            "ready record capacity, unavailable inverse controls, ongoing "
            "environmental spread, or another boundary/history asymmetry. "
            "Fine reversibility and local practical irreversibility can coexist."
        ),
        "not_claimed":[
            "real environments permit global CNOT reversal",
            "thermodynamic entropy is only record count",
            "the low-record initial condition is derived",
            "single outcomes are selected by redundancy",
        ],
    }
    print(json.dumps(result,indent=2,sort_keys=True))
    return result


if __name__=="__main__":
    verify()
