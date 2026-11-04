#!/usr/bin/env python3
"""Kime R51: classical finite-simplex pure composites have pure marginals,
quantum pure composites can have mixed marginals.

Assumed two classical bits: normalized p_AB on Cartesian alternatives;
extreme points of global simplex are the 4 delta distributions.
Their A-marginal always pure (delta). Mixed classical A-marginal (1/2,1/2)
requires mixed joint distribution, not a globally pure classical state.

Assumed quantum 2-qubit Hilbert space: Bell state is rank-1 joint density
with I/2 marginal on either qubit. Purification principle in Chiribella,
D'Ariano & Perinotti 2010/2011 requires this more general capability,
PLUS uniqueness up to reversible transformations on purifying system.
These examples do not prove all purification properties or derive QM.
"""
from itertools import product
from fractions import Fraction as F
import numpy as np

def classical_marginal(p):
    return (sum(p[2*a+b] for b in (0,1)) for a in (0,1))

def main():
    pure_classical=[]
    for i in range(4):
        p=tuple(F(int(i==j)) for j in range(4))
        marg=tuple(classical_marginal(p))
        assert marg in ((F(1),F(0)),(F(0),F(1)))
        pure_classical.append(marg)
    assert (F(1,2),F(1,2)) not in pure_classical

    # This mixed joint CAN reproduce the desired mixed local state.
    mixed_joint=(F(1,2),F(0),F(0),F(1,2))
    assert tuple(classical_marginal(mixed_joint))==(F(1,2),F(1,2))

    bell=np.zeros(4,complex)
    bell[0]=bell[3]=1/np.sqrt(2)
    rho=np.outer(bell,bell.conj())
    purity=float(np.real(np.trace(rho@rho)))
    reduced=np.einsum('abcb->ac',rho.reshape(2,2,2,2))
    assert np.isclose(purity,1)
    assert np.allclose(reduced,np.eye(2)/2)
    assert np.isclose(np.trace(reduced@reduced).real,.5)
    print('classical pure global joint states:',len(pure_classical),
          '; each A marginal pure; impossible to classically purify fair bit')
    print('classical mixed joint has fair local marginal, but is not a pure global state')
    print('Bell joint purity:',purity,'local purity:',np.trace(reduced@reduced).real)
    print('PASS: quantum joint pure, local mixed; classical simplex pure joint cannot')
    print('LIMIT: classicity, quantum Hilbert & tensor composition assumed; not proof that'
          ' all physically meaningful mixed states purify or uniqueness in GTRCM.')
if __name__=='__main__':main()
