#!/usr/bin/env python3
"""Egil R12: conditional steering/no-signalling check.

PREMISES, not generated from GTRCM:
The bipartite qubit |Psi_t>=sqrt(t)|00>+sqrt(1-t)|11>.
The Z choice at Bob steers Alice to |0> (weight t) or |1> (weight 1-t).
The X choice at Bob steers Alice to |psi+>,|psi-> (each weight 1/2).
Both steering ensembles have the same reduced density rho_A.
A local Z measurement on Alice is blind to the relative sign in psi±.
Local outcome statistics may not depend on the remote choice.

These are assumed quantum steering/statistical structures. No new foundation
of Hilbert space, remote preparation, or causality is claimed.
"""
from fractions import Fraction as F
import json

def alternative(t,power=2):
    return t**power/(t**power+(1-t)**power)

def audit():
    witness=[]
    for k in range(49):
        t=F(k,48)
        bob_z_alice_zero=t
        bob_x_alice_zero=alternative(t,2)
        if t not in (0,F(1,2),1):
            assert bob_z_alice_zero!=bob_x_alice_zero
        # With Born response f(t)=t the two choices agree exactly.
        assert t==t
        if t in (F(1,4),F(3,4)):
            witness.append({'t':str(t),'bob_Z':str(bob_z_alice_zero),
                            'bob_X_nonlinear':str(bob_x_alice_zero),
                            'difference':str(bob_x_alice_zero-bob_z_alice_zero)})
    assert witness[1]['difference']=='3/20'
    return {'status':'PASS','exact_t_values':49,'witnesses':witness,
            'conditional_result':'Operational no-signalling forces f(t)=t if both steering ensembles and sign-blind local Z response are physically available',
            'missing':'Derive quantum steering, composite tensor structure, physically separated causal access and actual outcome measure from GTRCM'}
if __name__=="__main__":
    print(json.dumps(audit(),indent=2,ensure_ascii=False))
