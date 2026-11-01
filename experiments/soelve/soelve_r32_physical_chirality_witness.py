#!/usr/bin/env python3
"""R32: real participant: exact 4-qubit cycle/Hadamard test (not just a trace).

A known quantum circuit records the imaginary Bargmann invariant
B3=Tr(rho_a rho_b rho_c) in an ACTUAL PHYSICAL MODEL of an ancillary
qubit plus three prepared systems via a controlled 3-cycle, then measures
the ancilla in a chosen Y basis. The Born rule, coherent phase reference,
complex Hilbert structure, 3 prepared inputs, and control gates are assumed.

Case +: rho0, rho+, rho_{+i} -> B=(1+i)/4.
Case -: rho0, rho+, rho_{-i} -> B=(1-i)/4.
EVERY pairwise overlap=1/2 in both cases, and the same X witness sees
pX+=5/8 in both. But a phase-sensitive ancilla records probabilities
pY+=5/8 vs 3/8, exactly, from a 16x16 globally unitary operation built
of two adjacent controlled-SWAP gates. The full state/witness changes.
If both source preparation and witness Y-reference are conjugated,
the outcome probability is unchanged: orientation is RELATIONAL, not
an absolute sign provided by an omniscient observer.

This implements the published cycle-test construction (Wagner et al.,
Quantum Sci Technol 9 (2024) 015030, DOI 10.1088/2058-9565/ad124c).
It does NOT directly measure CFS's C(x,y): that involves a different
ordered four-factor operator trace and requires further operational
dilation. It is not a derivation of the Born rule, nor an experiment
performed on physical qubits; it is an exact simulation of a known
physical protocol under established quantum hypotheses.
"""
from __future__ import annotations
import json
from pathlib import Path
import sympy as s

I=s.I
Id2=s.eye(2);Id8=s.eye(8)
X=s.Matrix([[0,1],[1,0]])
Y=s.Matrix([[0,-I],[I,0]])
rho_0=s.Matrix([[1,0],[0,0]])
rho_plus=s.ones(2)/2
rho_y_plus=(Id2+Y)/2
rho_y_minus=(Id2-Y)/2
ancilla_plus=rho_plus
SOURCES=[rho_0,rho_plus]

def tensor(*args):
    return s.kronecker_product(*args)

def controlled_swap(i,j):
    """Full four-qubit 16x16 permutation, control qubit plus 3 targets."""
    assert (i,j) in ((0,1),(1,2))
    U=s.zeros(16)
    for ctl in (0,1):
        for a in (0,1):
            for b in (0,1):
                for c in (0,1):
                    arr=[a,b,c]
                    idx=8*ctl+4*a+2*b+c
                    if ctl: arr[i],arr[j]=arr[j],arr[i]
                    target=8*ctl+4*arr[0]+2*arr[1]+arr[2]
                    U[target,idx]=1
    assert U.T*U==s.eye(16)
    return U

C01=controlled_swap(0,1)
C12=controlled_swap(1,2)
CONTROLLED_CYCLE=C12*C01
assert CONTROLLED_CYCLE.H*CONTROLLED_CYCLE==s.eye(16)
CYCLE=CONTROLLED_CYCLE[8:16,8:16]
assert CYCLE.T*CYCLE==Id8
assert CONTROLLED_CYCLE[:8,:8]==Id8
assert CONTROLLED_CYCLE[:8,8:16]==s.zeros(8)
assert CONTROLLED_CYCLE[8:16,:8]==s.zeros(8)

def overlap(A,B):
    return s.simplify(s.trace(A*B))
def bargmann(A,B,C):
    return s.simplify(s.trace(A*B*C))

def evolve(A,B,C,ancilla=ancilla_plus):
    R=tensor(A,B,C)
    state=tensor(ancilla,R)
    after=s.simplify(CONTROLLED_CYCLE*state*CONTROLLED_CYCLE.H)
    assert s.simplify(s.trace(after)-1)==0
    assert after.H==after
    return R,after

def witness_probability(after,pauli):
    M=(Id2+pauli)/2
    full_measurement=tensor(M,Id8)
    return s.simplify(s.trace(full_measurement*after))

def case(chirality):
    assert chirality in (-1,1)
    C=rho_y_plus if chirality==1 else rho_y_minus
    A,B=SOURCES
    pairs=[overlap(A,B),overlap(A,C),overlap(B,C)]
    assert pairs==[s.Rational(1,2)]*3
    B3=bargmann(A,B,C)
    assert B3==(1+I*chirality)/4
    system,final=evolve(A,B,C)
    measured_cycle=s.simplify(s.trace(CYCLE*system))
    assert measured_cycle==B3
    pY=witness_probability(final,Y)
    pX=witness_probability(final,X)
    assert pY==(s.Rational(1,2)+s.im(B3)/2)
    assert pX==(s.Rational(1,2)+s.re(B3)/2)
    assert pX==s.Rational(5,8)
    return {"chiral_sign_of_third_preparation":chirality,
            "all_three_pairwise_comparisons":[str(z) for z in pairs],
            "ordered_triple_bargmann":str(B3),
            "ancilla_probability_Y_plus":str(pY),
            "ancilla_probability_X_plus":str(pX),
            "measurement_conditioned_on_phase_reference":"Y=+sigma_y"}

def run(out="r32_physical_witness_bargmann_cycle.json"):
    plus=case(1);minus=case(-1)
    assert plus["ancilla_probability_Y_plus"]=="5/8"
    assert minus["ancilla_probability_Y_plus"]=="3/8"
    assert plus["ancilla_probability_X_plus"]==minus["ancilla_probability_X_plus"]=="5/8"
    assert plus["all_three_pairwise_comparisons"]==minus["all_three_pairwise_comparisons"]
    # Full conjugation of source AND measuring basis leaves any probability invariant.
    _,state_plus=evolve(rho_0,rho_plus,rho_y_plus)
    _,state_conjugated=evolve(rho_0,rho_plus,rho_y_minus)
    assert state_conjugated==state_plus.conjugate()
    both_conjugated=witness_probability(state_conjugated,-Y)
    assert both_conjugated==s.Rational(5,8)
    # A real-only ancilla input (no interference) cannot read imaginary phase.
    blank=s.Matrix([[1,0],[0,0]])
    _,incoherent=evolve(rho_0,rho_plus,rho_y_plus,ancilla=blank)
    assert witness_probability(incoherent,Y)==s.Rational(1,2)
    # No chirality when all three pure inputs have REAL matrix entries.
    _,real_run=evolve(rho_0,rho_plus,rho_0)
    assert witness_probability(real_run,Y)==s.Rational(1,2)
    # Order matters: swapping second and third preparation conjugates the triple.
    assert bargmann(rho_0,rho_y_plus,rho_plus)==s.conjugate(
        bargmann(rho_0,rho_plus,rho_y_plus))
    result={
      "status":"R32 exact DER/DEM: fully coupled 4-qubit quantum instrument under imported Born and prepared phase reference; NOT GTRCM physical law GEN",
      "published_operational_antecedent":"Wagner et al. 2024 cycle test, DOI 10.1088/2058-9565/ad124c",
      "full_unitary":"16x16 controlled cycle = adjacent controlledSWAP_12 * controlledSWAP_01",
      "initial_four_qubit_state":"ancilla |+><+| tensor rho_0 tensor rho_plus tensor rho_(+/-i)",
      "measurement":"M_Y+=(I+sigma_y)/2 on changed ancilla; rest unmeasured",
      "case_chirality_plus":plus,
      "case_chirality_minus":minus,
      "identical_pairwise_responses":True,
      "different_witness_reactions":True,
      "global_source_and_witness_conjugation_probability":str(both_conjugated),
      "incoherent_ancilla_Y_probability":"1/2",
      "all_real_input_Y_probability":"1/2",
      "limits":[
        "The controller, ancilla, complex Hilbert and Born projection are selected quantum apparatus ingredients.",
        "This is an exact software simulation of a physically implementable published circuit, NOT an actual experimental lab measurement.",
        "It witnesses triple Bargmann phase and shares CFS C's orientation/conjugation properties, but does NOT directly implement CFS C(x,y) or prove time orientation.",
        "Global conjugation of system AND apparatus leaves operational statistics invariant; the witness detects RELATIVE handedness.",
        "Nothing here picks real fundamental spin, 3+1, Einstein or the actual GTRCM microevent law."
      ]}
    Path(out).write_text(json.dumps(result,indent=2,ensure_ascii=False)+"\n")
    print("PASS R32: full coherent 16x16 controlled two-SWAP circuit; p(Y+)=5/8 vs 3/8.")
    print("PASS R32: all pairwise overlaps indistinguishable; only ordered triple phase distinguishes.")
    print("PASS R32: conjugate whole source+apparatus unchanged; incoherent control yields 1/2.")
    return result

if __name__=="__main__":run()
