#!/usr/bin/env python3
"""EGIL R77 — actual mathematical infinity, nonterminal differentiated laws.

SOURCE: Martin (GTRCM 2026-11-05):
  "Virkeligheten er endring i endring. Noe blir noe når det er noe for noe."
  No primordial matter, no finite last level, multiple incompatible-looking
  universe descriptions may be nested without one shared physics.
  -> canonical P0, P1a, P3, P4, P6, P7, P9, P10, P11
  -> Eik R103/R104/R106 -> Kime R37/R63 -> Egil R74/R75/R76
  -> this R77 finite-cone test of an ACTUAL infinite mathematical tree.

MATHEMATICAL NOT PHYSICAL result:
  Tree T={0,1}^<omega has countably infinite finite addresses and
  2^aleph_0 infinite branches; no leaf or last depth.
  Each s carries an optional *represented* triple (x_s,r_s,q_s) with
  x,r in Z/p_s, q in GF(2). Different s can have distinct p_s, gains,
  and dynamics. Each cell sees its two child interactions, and
  its local rate r_s changes *on every represented tick*. The separate
  shared q channel is one explicitly assumed physical-compatible port,
  NOT a universal law of all possible nested universes.

  q_s(t+1)=q_s(t) XOR q_{s0}(t)
  r_s(t+1)=(r_s(t)+1+q_s(t)) mod p_s
  x_s(t+1)=(x_s(t)+g_s*r_s(t)+h_s*x_{s1}(t)) mod p_s

Every finite local inquiry at t uses only finite depth <=t. A q pulse
at depth L down left-children is entirely invisible at root for t<L,
and first visible in q_root at t=L (binomial transport identity).

Each 'time step', 'world label', interface, group and law is a selected
REP syntax. Coinductive existence does NOT prove nested universes are
physically real or that physics itself has a global discrete clock.
The tags 'simulation', 'black-hole interior', 'quark in toaster', and
'soliton universes' are ONLY role names in disjoint infinite subtrees.
No actual GR, QFT, simulation or soliton mechanics is installed by a tag.

Standard Python, no third-party packages. Run: python3 this_file.py.
"""
from dataclasses import dataclass
from functools import lru_cache
from math import comb
from itertools import combinations

# Prefix-incomparable infinite subtrees: all can coexist in one model.
SCENARIOS={
    "simulation": ("1",3),
    "black_hole_interior": ("01",5),
    "quark_toaster": ("001",7),
    "soliton_universe_family": ("0001",11),
}

@dataclass(frozen=True)
class Cell:
    x: int
    rate: int
    q: int

ZERO=Cell(0,0,0)

@lru_cache(None)
def law(s):
    # An explicitly CHOSEN heterogeneous collection of local regimes.
    for role,(prefix,modulus) in SCENARIOS.items():
        if s.startswith(prefix):
            return (modulus,1+(len(s)+s.count("1"))%2,
                    1+(len(s)+2*s.count("1"))%3,role)
    # Ancestor channels also differ, with no shared minimum atom.
    p=(3,5,7)[(len(s)+s.count("1"))%3]
    return (p,1+len(s)%2,1+s.count("1")%3,"unlabelled")

def init(s,pulse=None):
    return Cell(0,0,int(s==pulse))

def calculator(pulse=None,cutoff=None):
    # Evaluates a FINITE causal cone in an already mathematically
    # infinite tree, not the creation of an extra physical layer.
    @lru_cache(None)
    def at(s,t):
        if cutoff is not None and len(s)>cutoff:
            return ZERO
        if t==0:
            return init(s,pulse)
        a=at(s,t-1)
        l=at(s+"0",t-1)
        r=at(s+"1",t-1)
        p,g,h,_=law(s)
        return Cell((a.x+g*a.rate+h*r.x)%p,
                    (a.rate+1+a.q)%p,
                    a.q^l.q)
    return at

def prefix_free(paths):
    return all(not a.startswith(b) and not b.startswith(a)
               for a,b in combinations(paths,2))

def audit_nonterminal_heterogeneity():
    roots=[p for p,_ in SCENARIOS.values()]
    assert prefix_free(roots)
    assert len({law(s)[0] for s in roots})==4
    for s in roots:
        # No leaf / no last level. Each named subtree also has
        # infinite descendants and two distinct outgoing contacts.
        assert law(s+"0")[-1]==law(s)[-1]
        assert law(s+"1")[-1]==law(s)[-1]
        assert law(s+"0"*100)[-1]==law(s)[-1]
    f=calculator()
    for s in roots:
        p,_,_,role=law(s)
        # With no stimulus, a LOCAL (not global physical) rate
        # advances every model step; its period depends on p.
        for t in range(2*p+1):
            a=f(s,t)
            b=f(s,t+1)
            assert b.rate!=a.rate
            assert 0<=a.x<p and 0<=a.rate<p and a.q in (0,1)
        assert f(s,p).rate==0
        assert f(s,p+1).rate==1
    return [(role,root,law(root)[0]) for role,(root,p) in SCENARIOS.items()]

def audit_deep_witness():
    details=[]
    base=calculator()
    for L in range(1,13):
        pulse="0"*L
        perturb=calculator(pulse)
        # Full root triple cannot differ before L; at exactly L
        # q_root differs, even if other instrument responses do not.
        for t in range(L):
            assert base("",t)==perturb("",t),(L,t)
        before=base("",L)
        after=perturb("",L)
        assert before.q==0 and after.q==1,(L,before,after)
        assert after!=before
        # independent closed-form transport: coefficient of the
        # deep source q_{0^L}(0) in q_root(t) is binomial(t,L) mod 2
        for t in range(L,L+7):
            assert base("",t).q^perturb("",t).q == comb(t,L)%2,(L,t)
        details.append((L,L,before,after))
    return details

def audit_finite_cone():
    # For each finite time horizon, a finite truncated calculation
    # agrees with the full infinite mathematical response, provided
    # its boundary lies strictly OUTSIDE the causal cone. At depth>t,
    # the outside never contributes to root by time t.
    full=calculator()
    checks=0
    for t in range(0,10):
        for extra in (0,1,3):
            partial=calculator(cutoff=t+extra)
            assert partial("",t)==full("",t),(t,extra)
            checks+=1
    return checks

def audit_time_history_changes_rate():
    f=calculator("0"*3)
    # A deep source event changes the root q, which will subsequently
    # change the local hazard/rate variable, even while the underlying
    # fixed meta-rule was supplied by the modeller.
    plain=calculator()
    assert all(f("",t).rate==plain("",t).rate for t in range(4))
    assert f("",4).rate!=plain("",4).rate
    # All sites change current rate in every step for any q and
    # any modulus >=3: increment=1 or 2, never 0 mod p.
    for role,(s,p) in SCENARIOS.items():
        for q in (0,1):
            for r in range(p):
                assert (r+1+q)%p!=r
    return f("",3),f("",4),plain("",4)

def main():
    assert set("".join(p for p,_ in SCENARIOS.values()))<=set("01")
    heads=audit_nonterminal_heterogeneity()
    cone=audit_finite_cone()
    seen=audit_deep_witness()
    rate=audit_time_history_changes_rate()
    print("MATH: complete binary prefix tree T=2^{<omega}: "
          "no last depth, no leaf; continuum 2^{aleph_0} infinite rays.")
    print("Roles in pairwise incomparable infinite subtrees:")
    for role,s,p in heads:
        print(f"  {role:>26s}: prefix={s:<5s} local characteristic p={p}")
    print(f"FINITE-CONE: {cone} exact depth/horizon consistency tests PASS.")
    for L,first,before,after in seen:
        print(f"  source-depth={L:>2d}: identical root record for t<{L}, "
              f"first distinguishable at t={first}")
    print("RATE HISTORY: at root t=3",rate[0],"then t=4",rate[1],
          "versus no-pulse t=4",rate[2])
    print("NEG: scenario role names have NO physical interpretation proof.")
    print("NEG: mathematically actual infinity != empirically actual infinity.")
    print("NEG: the shared Boolean interface and discrete global index "
          "are chosen, not generated from the two GTRCM sentences.")
    print("NEG: no general probability/actuality selector or GR/QM/Born.")
    print("ALL R77 CHECKS PASS")

if __name__=="__main__":
    main()
