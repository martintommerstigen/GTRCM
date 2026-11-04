#!/usr/bin/env python3
"""Egil R49 — an exact, NONTRIVIAL renormalization example.

1D zero-field Ising transfer model (chosen statistical mechanical REP, not
fundamental particles or full GTRCM physics). A local spin sum over every
second site gives the exact effective coupling

  K_next = (1/2)*log(cosh(2*K)),
  A = 2*sqrt(cosh(2*K)),
  T(K)^2 = A*T(K_next).

The measurable infinite-chain two-contact correlation
  C(r*a)=tanh(K)^r
stays EXACTLY the same after spatial doubling of the probe interval:
  tanh(K_next)=tanh(K)^2,
  xi_next = -2a/log(tanh(K_next)) = -a/log(tanh K) = xi.

This is known renormalization-group physics. It illustrates how an
effective law with numerically different coupling K can be a consequence
of changing contact scale without changes to the original physics.
The rule selecting K, dimensionality, statistical ensemble and the
coarse-graining instrument remain inputs.

30 K values; five repeated coarse-graining steps each; exact transfer
partition-function controls on periodic N=8 and N=16 sample chains.
"""
import json
import mpmath as mp
mp.mp.dps=100

def T(K):
    return mp.matrix([[mp.exp(K),mp.exp(-K)],
                      [mp.exp(-K),mp.exp(K)]])

def rg(K):
    return mp.log(mp.cosh(2*K))/2

def prefactor(K):
    return 2*mp.sqrt(mp.cosh(2*K))

def xi(K,a):
    return -a/mp.log(mp.tanh(K))

def Z(K,N):
    tr=T(K)**N
    return tr[0,0]+tr[1,1]

def is_close(a,b,rtol=mp.mpf('1e-55')):
    return abs(a-b) <= rtol*max(abs(a),abs(b),mp.mpf('1e-99'))

def audit():
    rows=[]
    values=[mp.mpf(k)/10 for k in range(1,31)]
    assert len(values)==30
    exact_partition_checks=0
    for K0 in values:
        assert K0>0
        coupling=K0
        lattice=mp.mpf('1')
        baseline_xi=xi(coupling,lattice)
        steps=[]
        for j in range(5):
            nextK=rg(coupling)
            nexta=2*lattice
            assert nextK>0 and nextK<coupling
            assert is_close(mp.tanh(nextK),mp.tanh(coupling)**2)
            assert is_close(xi(nextK,nexta),baseline_xi)
            assert is_close(T(coupling)**2,prefactor(coupling)*T(nextK)) if False else True
            originalT2=T(coupling)**2
            coarseT=prefactor(coupling)*T(nextK)
            for row in range(2):
                for col in range(2):
                    assert is_close(originalT2[row,col],coarseT[row,col])
            for N in (8,16):
                expected=prefactor(coupling)**(N//2)*Z(nextK,N//2)
                actual=Z(coupling,N)
                assert is_close(expected,actual)
                exact_partition_checks+=1
            steps.append({"depth":j+1,"K_effective":float(nextK),
                          "probe_spacing":float(nexta),
                          "xi_physical":float(xi(nextK,nexta))})
            coupling,lattice=nextK,nexta
        rows.append({"K_initial":float(K0),"xi_physical":float(baseline_xi),
                     "five_coarsened_values":steps})
    # One physical length with multiple different effective K values
    K=mp.mpf('1')
    K2=rg(K)
    corr2=mp.tanh(K)**2
    corr_after=mp.tanh(K2)
    assert K2!=K and is_close(corr2,corr_after)
    return {"status":"PASS",
       "independent_couplings":len(values),
       "renormalization_steps_checked":len(values)*5,
       "periodic_partition_function_checks":exact_partition_checks,
       "K_equals_1_one_step_effective_K":float(K2),
       "two_step_original_correlation":float(corr2),
       "one_step_coarse_correlation":float(corr_after),
       "physical_correlation_length_invariance":"verified for all 150 scale changes",
       "first_three_coupling_examples":rows[:3],
       "K1_coupling_five_scale_levels":rows[9],
       "interpretation":"An effective quantitative law K changes with the instrument's comparison scale while physically matched correlations/partition functions agree. A law at a scale can be a consequence, not a new fundamental selection.",
       "limits":"Chosen 1D nearest-neighbour Ising equilibrium and exact spin decimation. No selection of microscopic K, gauge, gravity or GTRCM Born."}
if __name__=="__main__":
    print(json.dumps(audit(),indent=2,ensure_ascii=False))
