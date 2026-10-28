#!/usr/bin/env python3
"""Exact conditional theorem on observer-individuation of temperature:
one common reversible 2-occupation-bit physical source, two physically
different comparator channels x and parity x XOR y. Same source energy,
same beta=1/(k_B*T) and canonical family, but different locally
accessible thermometric Fisher information.

General finite canonical microspace omega, energy E, observability map f:
P_beta(z)=sum_(w:f(w)=z) exp(-beta E(w))/Z.
score_z=-E[E|f=z]+E[E],
I_f(beta)=Var_beta(E[E|f]), and
I_full - I_f=E_beta Var(E|f)>=0.
For nested access f from g, I_f<=I_g (law of total variance).
NO observer is outside: physical map implemented as reversible source
controlled XOR onto actual prepared registers; mathematical Fisher score
is ONLY a diagnostic of repeated internal physical records, not a direct
free readout performed by one world.
"""
import sympy as S,json
from pathlib import Path
from itertools import product
b,eps=S.symbols('beta eps',real=True,nonzero=True)
r,p=S.symbols('r p',positive=True)
pA=p
qB=2*p*(1-p)
# dp/d(beta) = -eps p(1-p)
dp=-eps*p*(1-p)
dq=S.expand(2*(1-2*p)*dp)
IA=S.factor((dp**2)/(pA*(1-pA)))
IB=S.factor((dq**2)/(qB*(1-qB)))
IF=S.factor(2*eps**2*p*(1-p))
assert S.simplify(IA-eps**2*p*(1-p))==0
assert S.simplify(IB-2*eps**2*p*(1-p)*(1-2*p)**2/(1-2*p*(1-p)))==0
assert S.factor(IF-IA)==IA
print('EXACT_FISHER_A(beta)',IA)
print('EXACT_FISHER_B(beta)',IB)
print('EXACT_FISHER_AB(beta)=FULL',IF)
print('EXACT_FISHER_DATA_PROCESSING_IF_MINUS_IA',S.factor(IF-IA))
print('EXACT_FISHER_DATA_PROCESSING_IF_MINUS_IB',S.factor(IF-IB))
print('EXACT_FISHER_IA_MINUS_IB',S.factor(IA-IB))
for pp in (S.Rational(1,10),S.Rational(1,3),S.Rational(1,2),S.Rational(2,3),S.Rational(9,10)):
  v={p:pp,eps:1}
  ia=S.factor(IA.subs(v));ib=S.factor(IB.subs(v));it=S.factor(IF.subs(v))
  assert 0<=ib<=it and 0<ia<=it
  if pp==S.Rational(1,2):assert ib==0 and ia==S.Rational(1,4)
  if pp==S.Rational(1,3):assert (ia,ib,it)==(S.Rational(2,9),S.Rational(4,45),S.Rational(4,9))
  print('p=',pp,'I_A/eps²=',ia,'I_B/eps²=',ib,'I_AB/eps²=',it)

# General finite canonical ensemble theorem: partition (coarse-graining) f
# can be ANY observable names, including differently labeled processes.
# Verify exactly over families of integer energy microstates and maps.
from fractions import Fraction as F
levels=[0,1,1,2]
for rr in (F(1,4),F(1,2),F(1),F(2),F(4)):
  weights=[rr**e for e in levels]
  Z=sum(weights)
  P=[w/Z for w in weights]
  mu=sum(P[i]*levels[i] for i in range(4))
  totalvar=sum(P[i]*(levels[i]-mu)**2 for i in range(4))
  for mapping in product(range(3),repeat=4):
    # Even non-symmetric arbitrary individuations of same 4 microstates
    support=set(mapping)
    marg={z:sum(P[i] for i in range(4) if mapping[i]==z) for z in support}
    means={z:sum(P[i]*levels[i] for i in range(4) if mapping[i]==z)/marg[z] for z in support}
    var_f=sum(marg[z]*(means[z]-mu)**2 for z in support)
    hidden=sum(P[i]*(levels[i]-means[mapping[i]])**2 for i in range(4))
    assert var_f>=0 and hidden>=0 and totalvar==var_f+hidden
# A versus B has NO fixed informativeness ordering: crossover is
# p=(3 +/- sqrt(3))/6, |beta*eps|=log(2+sqrt(3)).
cross=[r for r in S.solve(S.factor(IA-IB)/eps**2,p) if r.is_real and 0<r<1]
assert cross==[S.Rational(1,2)-S.sqrt(3)/6,S.Rational(1,2)+S.sqrt(3)/6]
cross_beta=S.simplify(S.log((1-cross[0])/cross[0]))
assert S.simplify(S.exp(cross_beta)-(2+S.sqrt(3)))==0
print('THERMOMETRIC_OBSERVER_CROSSOVER_P',cross)
print('CROSSOVER_ABS_BETA_EPS',cross_beta,'~',cross_beta.evalf(12))
print('FISHER_B_EXCEEDS_A in outer P regions despite sign ambiguity; A exceeds B near P=.5')
print('PASS 5 canonical physical energy ensembles times all 3^4 deterministic individuation maps: exact conditional Fisher data processing')
# Fully invertible single common world and two physically different
# measuring bits: a'=a XOR x, b'=b XOR x XOR y.
allout={(x,y,a^x,b^x^y) for x,y,a,b in product(range(2),repeat=4)}
assert len(allout)==16
# SI k_B isn't a selectable source energy, but an exactly fixed
# conversion of chosen temp and energy units. Temperature Fisher:
# I_f(T) = I_f(beta)/(k_B^2*T^4) for beta=1/(k_B T).
res={'status':'REP/DER/DEM/NEG, not GEN or empirically proven physics',
    'canonical_assumptions':'two independent physical binary source differences, E=eps(x+y), defined canonical distributions exp(-beta E), prepared physical comparator bits',
    'I_A_beta':str(IA),'I_B_beta':str(IB),'I_A_and_B_beta':str(IF),
    'exact_p_1_3':{'I_A_over_eps2':'2/9','I_B_over_eps2':'4/45','I_AB_over_eps2':'4/9'},
    'at_beta0':{'I_parity':'0','I_one_occupation':'eps^2/4'},
    'general_data_processing':'Var(E)=Var(E[E|Z])+E[Var(E|Z)]',
    'microstates_and_all_physical_meter_states':16,
    'bruteforce_finite_tests':405,
    'observer_fisher_efficiency_crossover_p': [str(z) for z in cross],
    'observer_fisher_efficiency_crossover_abs_beta_epsilon':str(cross_beta),
    'temperature_fisher':'I_f(T)=I_f(beta)/(k_B^2 T^4) under beta=1/(k_B T)',
    'interpretation':'distinct physically implemented individuation maps of SAME canonical process; k_B common calibration not privileged observer nor autonomous physical actor'}
Path(__file__).with_name('gtrcm_boltzmann_thermometric_fisher_individuations_results.json').write_text(json.dumps(res,indent=2))
