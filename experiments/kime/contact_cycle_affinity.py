#!/usr/bin/env python3
"""Kime R31. In finite CTMC, biased edges need not imply a stationary
arrow. Closing a connection can create gauge-invariant cycle affinity.

A four-vertex graph, finite Markov rates, a common time parameter and
thermodynamic interpretation are all ASSUMED REPRESENTATIONS, not derived
ontology. We track one-to-one state relabeling and local time rescaling.
"""
from fractions import Fraction as F
from math import log,isclose
from itertools import product
N=4
FWD=[(0,1),(1,2),(2,3),(3,0)]
def gen(closed,speed=(1,1,1,1)):
    Q=[[F(0) for j in range(N)] for i in range(N)]
    for edge,(i,j) in enumerate(FWD):
        if edge==3 and not closed:continue
        Q[i][j]+=F(4)*speed[i]
        Q[j][i]+=F(1)*speed[j]
    for i in range(N):Q[i][i]=-sum(Q[i])
    return Q

def stat_ok(Q,pi):
    assert sum(pi)==1
    assert all(sum(pi[i]*Q[i][j] for i in range(N))==0 for j in range(N))
    assert all(sum(Q[i])==0 for i in range(N))

def current(Q,pi,i,j):
    return pi[i]*Q[i][j]-pi[j]*Q[j][i]

def trajectory_kernel(Q):
    return [
        [F(0) if i==j else Q[i][j]/(-Q[i][i]) for j in range(N)]
        for i in range(N)
    ]

def main():
    tree=gen(False)
    eq=tuple(F(4**i,85) for i in range(4))
    stat_ok(tree,eq)
    for i,j in FWD[:3]:
        assert current(tree,eq,i,j)==0
        assert tree[i][j]==4 and tree[j][i]==1
    print('tree biased edge rates 4:1 but stationary distribution',eq)
    print('tree all stationary edge currents 0; detailed balance PASS')

    cycle=gen(True)
    pi=tuple([F(1,4)]*4)
    stat_ok(cycle,pi)
    assert all(current(cycle,pi,i,j)==F(3,4) for i,j in FWD)
    affinity=sum(log(float(cycle[i][j]/cycle[j][i])) for i,j in FWD)
    assert isclose(affinity,4*log(4))
    sigma=sum(float(current(cycle,pi,i,j))*
              log(float((pi[i]*cycle[i][j])/(pi[j]*cycle[j][i])))
              for i,j in FWD)
    assert isclose(sigma,3*log(4))
    print('cycle affinity',affinity,'stationary edge current',F(3,4),
          'entropy production',sigma)

    speeds=tuple(map(F,(1,2,3,4)))
    speeded=gen(True,speeds)
    pi_new=tuple((F(1,1)/c)/sum(F(1,1)/d for d in speeds) for c in speeds)
    stat_ok(speeded,pi_new)
    assert trajectory_kernel(cycle)==trajectory_kernel(speeded)
    new_affinity=sum(log(float(speeded[i][j]/speeded[j][i])) for i,j in FWD)
    assert isclose(affinity,new_affinity)
    new_J=current(speeded,pi_new,0,1)
    assert all(current(speeded,pi_new,i,j)==new_J for i,j in FWD)
    assert new_J==F(36,25),(new_J,pi_new)
    new_sigma=float(new_J)*new_affinity
    assert isclose(new_sigma/sigma,F(48,25))
    print('local clock-rescale factors',speeds,
          'new stationary distribution',pi_new)
    print('cycle-affinity unchanged',new_affinity,
          'new edge current',new_J,
          'entropy production',new_sigma)
    print('all embedded event-order probabilities unchanged: PASS')
    # No global scalar potential on the driven cycle:
    phi=[0,1,2,3]   # log_4 ratio along all 3 tree links.
    assert all(phi[j]-phi[i]==1 for i,j in FWD[:3])
    assert phi[0]-phi[3]!=1 # closure contact wants +1, not -3
    print('tree edge log-rate potentials',phi,
          'closing-edge conflict 4 integer log4-units')
    print('PASS: local biased contact can be purely potential; new loop supports irreducible asymmetry.')
    print('LIMIT: closed finite CTMC and fixed calibrated edge orientation; not a universal natural arrow.')
if __name__=='__main__':main()
