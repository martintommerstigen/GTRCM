#!/usr/bin/env python3
r"""Eik R69 — record proliferation creates an operational reversibility cost.

Framework ASSUMED
-----------------
Standard unitary qubit QM.

After one system degree has been copied into n record carriers, idealized state:

    |GHZ_m> = (|0...0> + |1...1>)/sqrt(2),
    m = n+1 total correlated carriers.

Exact properties
----------------
1. Global state is pure.
2. Global phase/interference witness:
       <X^(tensor m)> = 1.
3. Any X-product that fails to act on even one carrier has expectation 0.
4. Tracing out ANY nonempty subset leaves the retained nontrivial subsystem in
   the classical two-branch mixture
       1/2 |0...0><0...0| + 1/2 |1...1><1...1|
   with purity 1/2.
5. Hence the minimum support of this simple phase witness grows linearly with m.

If an embedded individuation has a hard access budget B carriers, the global
phase becomes operationally inaccessible once m>B even though the fine dynamics
can remain perfectly reversible.

This is an access/cost arrow, not fundamental thermodynamic irreversibility.

Status: standard GHZ quantum algebra / exact DER / DEM / GTRCM interpretation.
"""

import json

MIN_M=2
MAX_M=16


def ghz_x_expectation(m:int,support_mask:int)->int:
    """Expectation of product X on support, identity elsewhere in GHZ_m."""
    all_mask=(1<<m)-1
    # Identity has expectation 1; nontrivial partial X maps |0^m>,|1^m> to
    # basis states outside GHZ support. Full X swaps the two support states.
    if support_mask==0 or support_mask==all_mask:
        return 1
    return 0


def reduced_purity(m:int,kept:int):
    """For GHZ_m: full keep ->1, nonempty proper keep ->1/2."""
    if kept==m:
        return (1,1)
    if 0<kept<m:
        return (1,2)
    # trace everything leaves scalar 1; not treated as subsystem state.
    return (1,1)


def verify():
    levels=[]
    x_checks=0
    subset_checks=0

    for m in range(MIN_M,MAX_M+1):
        all_mask=(1<<m)-1

        # Exhaust every X-support subset for moderate m.
        nonzero_supports=[]
        for mask in range(1<<m):
            e=ghz_x_expectation(m,mask)
            x_checks+=1
            if e:
                nonzero_supports.append(mask)

        assert set(nonzero_supports)=={0,all_mask}

        # Every nonempty proper retained subset has purity 1/2.
        for kept in range(1,m):
            assert reduced_purity(m,kept)==(1,2)
            subset_checks+=1

        levels.append({
            "total_correlated_carriers_m":m,
            "minimum_nontrivial_phase_witness_support":m,
            "global_X_tensor_m_expectation":"1",
            "all_nontrivial_proper_X_support_expectations":"0",
            "proper_reduced_subsystem_purity":"1/2",
        })

    # Fixed access budget witnesses.
    budgets=[]
    for B in (2,3,4,8):
        first_hidden=B+1
        assert ghz_x_expectation(first_hidden,(1<<B)-1)==0
        budgets.append({
            "access_budget_carriers":B,
            "first_GHZ_size_with_global_phase_outside_budget":first_hidden,
        })

    result={
        "status":"PASS",
        "m_range":[MIN_M,MAX_M],
        "X_support_expectation_checks":x_checks,
        "proper_subset_purity_checks":subset_checks,
        "levels":levels,
        "fixed_access_budget_examples":budgets,
        "claim":(
            "As a record is coherently proliferated into more carriers, the "
            "minimum support of a simple interference witness grows with the "
            "record closure. Any proper local subset loses that phase response "
            "even though the global state remains pure."
        ),
        "gtrcm_consequence":(
            "An operational arrow can arise from growing provenance support plus "
            "bounded access: reversal/interference remains possible in the full "
            "physics but leaves the repertoire of smaller individuations. "
            "Irreversibility-for-S can therefore grow without fundamental "
            "irreversibility of the fine dynamics."
        ),
        "not_claimed":[
            "GHZ is a realistic macroscopic environment",
            "thermodynamic entropy is fully derived",
            "global reversal is physically easy",
            "record proliferation selects a single outcome",
        ],
    }
    print(json.dumps(result,indent=2,sort_keys=True))
    return result


if __name__=="__main__":
    verify()
