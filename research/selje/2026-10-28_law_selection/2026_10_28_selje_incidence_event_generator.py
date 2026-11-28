#!/usr/bin/env python3
"""Selje Rolf 2026-10-28 GTRCM minimal, actual-contact-conditioned microevent.
Status REP/DER/DEM/NEG/OPEN, NEVER GEN of actual universe laws.
Physical graph is cycle C_n. State: active oriented contact (prev,cur),
source differences b_i GF2 at ALL vertices, observer/recorder bits m_i GF2
at ALL vertices. Everyone is part of one physical state, no external meter.

Because degree=2, the unique nonbacktracking next neighbor is nxt. Local
microevent on actual oriented contact (cur,nxt):
  if m_cur == 1, SWAP(b_cur,b_nxt).  (observer affects source)
  mode A: m_cur ^= b_cur after controlled swap.
  mode B: m_cur ^= b_nxt after controlled swap. (source affects observer)
  active contact advances (prev,cur)->(cur,nxt).
All elementary gates invertible; the causal active port is a physical
current distinction, not a free random edge choice. Source Hamming count
conserved. Both modes respect ring automorphisms and local capacity, yet
are distinct physical future laws. One cannot derive which chosen
control-target map is actual without another physically necessary rule.
This is a genuine local permutation of finite whole-world states.
"""
import itertools,json,collections
from pathlib import Path
def neighbors(n,v):return ((v-1)%n,(v+1)%n)
def arc_forward(n,prev,cur):
  ns=neighbors(n,cur)
  assert prev in ns and ns[0]!=ns[1]
  return ns[1] if ns[0]==prev else ns[0]
def step(n,mode,s):
  prev,cur,b,m=s
  nxt=arc_forward(n,prev,cur)
  bb=list(b);mm=list(m)
  # physical observer bit at current contact affects real source dynamics
  if mm[cur]:bb[cur],bb[nxt]=bb[nxt],bb[cur]
  # source at physically available endpoint affects the actual witness
  mm[cur]^=bb[cur] if mode=="A" else bb[nxt]
  return (cur,nxt,tuple(bb),tuple(mm))
def inverse(n,mode,s):
  cur,nxt,b,m=s
  prev=arc_forward(n,nxt,cur)
  bb=list(b);mm=list(m)
  mm[cur]^=bb[cur] if mode=="A" else bb[nxt]
  if mm[cur]:bb[cur],bb[nxt]=bb[nxt],bb[cur]
  return prev,cur,tuple(bb),tuple(mm)
def transform(n,s,offset,reflect):
  prev,cur,b,m=s
  f=lambda v:(offset-v)%n if reflect else (offset+v)%n
  bnew=[0]*n;mnew=[0]*n
  for i in range(n):bnew[f(i)]=b[i];mnew[f(i)]=m[i]
  return f(prev),f(cur),tuple(bnew),tuple(mnew)
def all_states(n):
  for cur in range(n):
    for prev in neighbors(n,cur):
      for bs in itertools.product((0,1),repeat=n):
        for ms in itertools.product((0,1),repeat=n):
          yield (prev,cur,bs,ms)
def main():
  result=[];grand=0
  for n in range(3,7):
    observed={}
    for mode in ("A","B"):
      seen=set();tested=0
      different_from_step0=0
      for s in all_states(n):
        before=sum(s[2])
        t=step(n,mode,s)
        assert before==sum(t[2])
        assert inverse(n,mode,t)==s
        assert t not in seen
        seen.add(t);tested+=1
      assert len(seen)==2*n*(4**n)
      observed[mode]={"states":tested,"bijective":True,"conserves_source_count":True}
      grand+=tested
    # no source or witness privilege: dihedral-equivariance
    equivar=0
    if n<=5:
      for s in all_states(n):
        for off in range(n):
          for refl in (False,True):
            ts=transform(n,s,off,refl)
            for mode in ("A","B"):
              assert transform(n,step(n,mode,s),off,refl)==step(n,mode,ts)
              equivar+=1
    # Dynamic law differences after the source+meter have had time to interact
    init=((n-1)%n,0,tuple([1]+[0]*(n-1)),tuple([0]*n))
    trajectory={}
    for mode in ("A","B"):
      s=init;trace=[]
      for _ in range(2*n+2):
        s=step(n,mode,s)
        trace.append({"physical_arc":[s[0],s[1]],"source":list(s[2]),"witness":list(s[3])})
      trajectory[mode]=trace
    assert trajectory["A"][0]!=trajectory["B"][0]
    # Both modes are nontrivial actual microstate changes
    assert any(a["source"]!=b["source"] for a,b in zip(trajectory["A"],trajectory["B"]))
    result.append({"n":n,"modes":observed,"dihedral_exact_equivariance_checks":equivar,
        "physical_trajectory_initial":{"prev":init[0],"cur":0,"source":list(init[2]),"witness":list(init[3])},
        "trajectory_A":trajectory["A"],"trajectory_B":trajectory["B"]})
    print("PASS ring",n,"fully bijective states each mode",observed["A"]["states"],
          "dihedral checks",equivar,flush=True)
  # existence/uniqueness on an actual local contact
  # N-preserving permutation of 2 bits, equivariant under endpoint
  # exchange: 00 and 11 fixed, {01,10} may be id or swap. NONIDENTITY
  # on unequal pair leaves only SWAP. This does not constrain witness
  # coupling (two modes were constructed above).
  # automorphism obstruction on a star: if central node with d>=2
  # physically unmarked leaf ports, any S_d-invariant singleton choice
  # impossible. With a known incoming neighbor and d>=3, stabilizer
  # S_(d-1) still transitive on >=2 eligible next neighbors.
  star=[]
  for degree in range(2,9):
    choices=list(range(degree))
    invariant=[v for v in choices if all(p[v]==v for p in itertools.permutations(choices))]
    assert not invariant
    remaining=list(range(1,degree))
    invariant_with_incoming=[v for v in remaining
      if all(p[v-1]==v-1 for p in itertools.permutations(range(degree-1)))]
    assert (len(invariant_with_incoming)==1)==(degree==2)
    star.append({"degree":degree,
      "canonical_unmarked_next_neighbor":False,
      "canonical_nonbacktracking_successor_given_incoming":degree==2})
  out={"status":["SRC","REP","DER","DEM","NEG","OPEN"],
    "principle_candidate":"Actual-contact-conditioned reversible relational exchange with a physical moving oriented incidence, observer backreaction in same local law",
    "microevent":"on physical directed C_n incidence (prev,cur), next is cur's unique neighbor other than prev; controlled source SWAP at (cur,next) if physical m_cur=1; physical m_cur XOR=post-swap b_cur [A] or b_next [B]; advance actual active contact",
    "conditions":["finite selected cycle graph C_n","one physically distinguished oriented active incidence","source and observer bits at each site","conserve source population","local interaction","invertibility","dihedral symmetry of unlabeled cycle"],
    "proof":"For a 2-regular undirected graph with incoming incidence, nonbacktracking successor is unique. SWAP of unequal endpoint bits is unique nontrivial excitation-conserving two-bit permutation equivariant under endpoint exchange, but local witness bit update has at least two equally permitted reversible, equivariant modes A/B. Inverse reverses the witness XOR, undoes physically controlled swap, and reconstructs incoming incidence.",
    "symmetry_no_go":"For degree d>=3, unmarked local incident edges excluding incoming are permuted transitively by S_(d-1), so no equivariant deterministic choice of exactly one next port. An actual distinguishing port/rotor, additional physical relation, concurrent multiport update or a real sampling mechanism is necessary.",
    "exact_exhaustive":result,"total_bijective_checks":grand,"star_symmetry_cases":star,
    "negative_result":"Even with a physically active distinguished contact, a locally reversible excitation-conserving source–observer two-way coupled microevent, no global time or random channel choice, and graph-symmetry equivariance, A and B are distinct allowed micro-laws on exactly the same state space. Mere differentiation/observer inclusion/locality/invertibility/conservation do not uniquely generate laws.",
    "limitations":["The graph, active port, two binary registers, excitation notion, XOR, source-swap obligation, and event succession were CHOSEN; not obtained from P0–P11.",
      "The event count is a model calculation index, not a primitive ontic time; physical inter-event duration and selection in higher degree are not generated.",
      "Both modes are finite permutations with uniform invariant microstate measure; initial/prepared distribution and relative frequencies remain physically underdetermined.",
      "No proof that any quantum field, Lorentz law, Born, gravity, or actual particle dynamics follows.",
      "Not a definition of subjective experience or a criterion privileging human participants over atoms or galaxies."]}
  path=Path(__file__).with_name("2026_10_28_selje_incidence_event_generator_results.json")
  path.write_text(json.dumps(out,ensure_ascii=False,indent=2))
  print("PASS total exact complete-state inverse tests",grand,
      "symmetry obstruction degree2..8; nonuniqueness two actual laws")
  print("SAVED",path)
if __name__=="__main__":main()
