#!/usr/bin/env python3
"""Selje Rolf: exact no-spontaneous-individuation for equivariant microevents.
Theorem: any G-equivariant map F on full physical states obeys
Stab_G(s) subset Stab_G(F(s)); if F bijective, equality holds.
No new finer distinction breaking an EXACT automorphism of the FULL
present state can occur under deterministic physically equivariant F.
If it appears, the full initial state, actual environment/bath/port
or rules already broke it, stochastic innovation is a separate law,
or irreversible observables lost earlier distinctions.

Demonstrate on dihedral acting on C_n with 2 physical register bits/site:
F_A=(b,m XOR b), F_B=(b XOR m,m), two equally allowed involutive
equivariant laws. Noninvertible erasure E=(b,zeros) can increase symmetry,
never decrease. Fully automorphism-invariant input cannot 'choose' a leaf.
All are selected finite-state models (REP), not P0-GEN or empirical physics.
"""
from itertools import product
from pathlib import Path
import json
def dihedral(n,s,k,ref):
  b,m=s; bb=[0]*n;mm=[0]*n
  for i in range(n):
    j=(k-i)%n if ref else (k+i)%n
    bb[j]=b[i];mm[j]=m[i]
  return tuple(bb),tuple(mm)
def stab(n,s):
  return tuple((k,r) for k in range(n) for r in (0,1) if dihedral(n,s,k,r)==s)
def f(s,mode):
  b,m=s
  if mode=="A":return b,tuple(x^y for x,y in zip(b,m))
  if mode=="B":return tuple(x^y for x,y in zip(b,m)),m
  if mode=="E":return b,(0,)*len(b)
  raise Exception(mode)
def main():
  count=0;increased=0;examples=[];states_by_n={}
  for n in range(3,7):
    cnt=0;inc=0;fulldom=0
    for b in product((0,1),repeat=n):
      for m in product((0,1),repeat=n):
        s=(b,m); ss=stab(n,s)
        for mode in ("A","B"):
          t=f(s,mode)
          assert f(t,mode)==s
          assert stab(n,t)==ss
          for k in range(n):
            for r in (0,1):
              assert dihedral(n,t,k,r)==f(dihedral(n,s,k,r),mode)
        er=f(s,"E");ee=stab(n,er)
        assert set(ss)<=set(ee)
        if len(ee)>len(ss):
          inc+=1
          if len(examples)<4:examples.append({"n":n,"before":[list(b),list(m)],"after":[list(er[0]),list(er[1])],"symmetry_before":len(ss),"symmetry_after":len(ee)})
        if len(ss)==2*n:fulldom+=1
        cnt+=1
    assert cnt==4**n
    states_by_n[str(n)]={"states_checked":cnt,"erasure_increases_stabilizer_count":inc,"fully_dihedral_symmetric_worlds":fulldom}
    count+=cnt;increased+=inc
    print("PASS n",n,"full worlds",cnt,"erasure increases symmetry",inc,"fully symmetric",fulldom,flush=True)
  out={"status":["REP","DER","DEM","NEG","OPEN"],
     "theorem":"If F is G-equivariant on full actual physical states, Stab_G(s) ⊆ Stab_G(F(s)); if F is bijective and G-equivariant, Stab_G(s)=Stab_G(F(s)). Therefore no exactly symmetric full configuration can deterministically evolve into a configuration breaking that same exact symmetry under an equivariant reversible microevent law.",
     "proof":"If gs=s, then gF(s)=F(gs)=F(s); for bijective F use equivariance of inverse to obtain reverse inclusion.",
     "individuation_implication":"Every spontaneous localized physical distinguishing mark under an equivariant deterministic global evolution must already be grounded in a physical difference outside a TOO COARSE initial description (including initial directional contact/bath/environment), or one must posit a different physical microevent principle (genuine stochasticity, external symmetry-breaking boundary, etc.).",
     "connected_to":"Martins no-ontic-nothing, physically real difference distinct from participant accessible distinction, and Truls' deterministic microport bath. Does NOT assert any ontological first event.",
     "registered_actual_models":"Two involutive reversible local CNOT directions on source+physical witness at each graph site; one irreversible erasure map",
     "finite_checks":states_by_n,"total_full_world_states_checked":count,"total_erasure_symmetry_increases":increased,
     "example_symmetry_increase":examples,
     "negative_result":"Equivariance and reversibility prohibit spontaneous asymmetry from exact full-state symmetry, yet both reversible CNOT directions meet them; these constraints do NOT uniquely select physical interaction law.",
     "limits":["Fixed finite C_n physical graph and D_n symmetry; for varying graphs choose a common permutation group acting on a specified full state-space with equivalent equivariance/invertibility hypotheses.",
       "A probability distribution or individual microstate may break symmetry even when a coarse observed average is symmetric; do not call a coarse average full initial world.",
       "A stochastic law can yield symmetry-breaking trajectories from an invariant distribution, but that law and its physical random resource require independent generation.",
       "Genuine quantum indeterminacy, infinite thermodynamic spontaneous symmetry breaking, and causal relativistic symmetry are not resolved.",
       "A chosen binary CNOT local rule is an existence witness, not derived nature physics; no law selection or fundamental time generated."]}
  fpath=Path(__file__).with_name("2026_10_28_selje_symmetry_individuation_obstruction_results.json")
  fpath.write_text(json.dumps(out,indent=2,ensure_ascii=False))
  print("PASS exact stabilizer invariant for",count,"worlds, two competing local reversible event laws")
  print("SAVED",fpath)
if __name__=="__main__":main()
