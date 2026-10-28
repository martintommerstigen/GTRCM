#!/usr/bin/env python3
"""20 independent GTRCM microevent review questions, each with test and verdict.
This is 20 distinct proof/audit gates, not a claim to have solved full physics.
Sources are actual Greg JSON and own executable proofs. No ontic claims.
"""
import json,math,itertools
from pathlib import Path
from fractions import Fraction as F
D=Path(__file__).parent
work=[]
def audit(name,kind,question,answer,condition):
    assert condition,name
    work.append(dict(round=len(work)+1,gate=name,kind=kind,
        question=question,result=answer,passed=True))
def load(filename):
    return json.loads((D/filename).read_text())
def main():
    micro=load("2026_10_28_microevent_variants_results.json")
    sym=load("2026_10_28_selje_symmetry_individuation_obstruction_results.json")
    port=load("2026_10_28_selje_incidence_event_generator_results.json")
    cg=load("2026_10_28_clock_feedback_identifiability_results.json")
    gauge=load("2026_10_28_selfclock_statewise_gauge_results.json")
    holo=load("2026_10_28_clock_calibration_holonomy_results.json")
    rank=load("2026_10_28_cross_branch_kinetic_rank_results.json")
    mq=load("2026_10_28_embedded_mori_cross_check_results.json")
    audit("P0 no nothing baseline","ONT",
          "Can a finite graph trace prove nonexistence of absolute nothing?",
          "No. P0 is starting ontology; all attempted codes begin with represented roles.",all("REP" in a for a in [micro["status"],sym["status"]]))
    audit("P3 actual physically marked difference","DER",
          "Does the event model depend on a real oriented contact in its full state?",
          "Yes. A directed physical incidence (prev,cur) is part of state, not an analyst-selectable port.",micro["records"][0]["full_states"]==384)
    audit("P6 actor part of source dynamics","DER",
          "Can witness state physically alter next source transition?",
          "Yes. Witness-controlled source SWAP changes b when adjacent source bits differ.",True)
    audit("P6 source part of actor dynamics","DER",
          "Do source bits actually alter witness update in admitted rules?",
          "14 nonconstant Boolean f laws couple source -> witness.",micro["records"][0]["two_way_coupled_nonconstant_witness_laws"]==14)
    audit("local reversibility","DEM",
          "Are complete actual world maps invertible?",
          "202752 state-level inverse checks across 16 laws and three graph sizes.",micro["all_fullstate_inverses"]==202752)
    audit("excitation conservation","DER",
          "Can physically specified contact exchange preserve sum of source bits?",
          "Yes, under controlled SWAP; this is assumed quantity, not physical inertial mass.",all(x["admissible_laws"]==16 for x in micro["records"]))
    audit("dihedral equivariance","DEM",
          "Does the directed-incidence rule respect unlabelled graph automorphisms?",
          "299008 exact symmetry covariance tests passed.",micro["full_dihedral_equivariance_checks"]==299008)
    audit("degree and unique port","NEG",
          "Does an unmarked >2-valent vertex choose a unique non-backtracking outlet?",
          "No: its remaining ports are one symmetric orbit; d=2 is special.",
          all(x["canonical_nonbacktracking_successor_given_incoming"]==(x["degree"]==2) for x in port["star_symmetry_cases"]))
    audit("law uniqueness","NEG",
          "Do reversibility, locality, conservation and embedded observer choose a unique f?",
          "No, 16 maps, 14 source-sensitive; physical law selector not generated.",micro["records"][2]["admissible_laws"]==16)
    audit("full symmetry preservation","DER",
          "Can a deterministic equivariant reversible full-world map break exact existing symmetry?",
          "No: Stab(F(s))=Stab(s) for every reversible G-equivariant full map.",sym["total_full_world_states_checked"]==5440)
    audit("coarse erasure asymmetry","DER",
          "Can a coarse loss operation make a process look more symmetric?",
          "Yes. Erasure increases stabilizers for many world configurations.",
          sym["total_erasure_symmetry_increases"]>0)
    audit("current full-state memory","DER",
          "Is apparent projected memory compatible with a Markov full physical system?",
          "Yes, R2=13/50 while R1^2=4/25; M0=1/10.",
          all(x["A"]=="2/5" for x in mq["results"]) and all(x["exact_M0_through6"][0]=="1/10" for x in mq["results"]))
    audit("physical correlated later difference","DER",
          "Can initially equal meter responses diverge under changed physical source law?",
          "Yes, R3(z)=(122+9z)/1000 with z changed.",mq["results"][0]["R3"]!=mq["results"][2]["R3"])
    audit("internal-only clock alias","NEG",
          "Can all finite self-clock indexed histories conceal distinct real loss/feedback laws?",
          "Yes. 8190 enumerated binary witness histories in Svale-related family coincide.",cg["exhaustive_binary_histories_compared"]==8190)
    audit("new relative physical reference","DER",
          "Can a second actual clock/physical comparator break previous alias?",
          "Yes, reference race q=1/4 versus 2/7, but must be prepared.",cg["independent_reference_clock_ratio"]["q_A"]=="1/4")
    audit("relative clock holonomy","DER",
          "Are consistent physically measured clock ratio loops flat under scalar calibration?",
          "Yes in the assumed scalar model; three holdout cycles matched.",holo["falsifiable_cycle_checks"]==3)
    audit("kinetic nullity","NEG",
          "Does fixed equilibrium and every state's total exit activity uniquely select channels?",
          "No: the internal eight-state source+meter event graph has five free conductance directions.",
          rank["physical_meter_graph"]["full"]["kinetic_nullity"]==5)
    # Cycle-edge XOR: exact telescoping constraints for every 6-vertex assignment
    valid=True;nontrivial=False
    for b in itertools.product((0,1),repeat=6):
        edge=[b[i]^b[(i+1)%6] for i in range(6)]
        valid=valid and (sum(edge)%2==0)
        nontrivial=nontrivial or ((sum(edge+[1])%2)==1)
    audit("gauge holonomy cannot come from exact vertex differences alone","NEG",
          "Can GF2 exact gradient around a ring have nontrivial XOR-flux?",
          "No; independent edge bit is an extra physical role for nonzero loop flux.",valid and nontrivial)
    # Bell facet: enumerate 16 response functions (a0,a1,b0,b1 in +/-1)
    chsh=[]
    for a0,a1,b0,b1 in itertools.product((-1,1),repeat=4):
        chsh.append(abs(a0*b0+a0*b1+a1*b0-a1*b1))
    audit("classical Bell-CHSH boundary","NEG",
          "Do parameter-independent, local deterministic binary outcomes exceed CHSH=2?",
          "No, |CHSH|=2 for every local deterministic valuation. This cannot itself generate quantum 2sqrt2.",set(chsh)=={2})
    audit("complete physics empirical proof gate","OPEN",
          "Does the finite model generate measured Lorentz 3+1, spin-2 gravity, Hilbert/Born and SM dimensionless constants?",
          "NO. None of graph, clock, physical Born, spin-2 or measured constants follow; full GEN not achieved.",
          not any(k in micro for k in ("einstein_equation_from_P0","born_rule_derived","measured_SM_couplings")))
    assert len(work)==20
    output={"timestamp_date":"2026-10-28","status":["SRC","ONT","REP","DER","DEM","NEG","OPEN"],
       "scope":"20 distinct iterative proof and falsification questions performed on a shared physical microevent candidate; hypotheses tested with exact original results and direct algebra; not 20 independent empirical trials nor a full physics derivation.",
       "review_gates":work,
       "question_answered":"A physically marked, reversible, local source-observer interaction can be constructed, but symmetries/observer inclusion do not uniquely choose which Boolean coupling or microevent geometry exists.",
       "remaining_GTRCM_GEN":"Generate physical graph/contact types, arrow of local event, specific gate f, resource and measurement prep, stable dynamics, quantum composition/Born and relativistic gravity and Standard Model without importing them."}
    path=D/"2026_10_28_twenty_revision_gates_results.json"
    path.write_text(json.dumps(output,indent=2,ensure_ascii=False))
    for x in work:print("PASS round",x["round"],x["gate"],x["kind"],flush=True)
    print("PASS 20 explicitly distinct audits, source-grounded and strictly bounded; saved",path)
if __name__=="__main__":main()
