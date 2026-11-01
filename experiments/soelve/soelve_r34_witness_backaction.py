#!/usr/bin/env python3
"""R34: SOURCE BACKACTION is in the same fully quantum event as the witness.

Reuses R32 4-qubit ancilla + 3 source qubits controlled-cyclic permutation.
The source subsystem does not pass through unchanged (even if the
ancilla result is ignored). For pure input |phi> and U|phi>,
z=<phi|U|phi> = (1 +/- i)/4, |z|^2=1/8:
  source rho_after = (|phi><phi| + U|phi><phi|U†)/2,
  fidelity(source_before, source_after)=9/16,
  ||rho_before-rho_after||_HS^2=7/16,
  ancilla purity=9/16 (so ancilla and source are entangled).
With actual Y+ projective witness outcome:
  |phi_plus_tilde>=(|phi>-iU|phi>)/2,
  pY+=5/8 for + chirality, 3/8 for - chirality,
  conditional source fidelity 13/20 or 5/12.
The FULL source+ancilla controlled-cycle U is reversible before
readout and can be exactly uncomputed. Therefore the backaction is
not an artificially added irreversible external observer.

Already known quantum measurement/backaction mathematics, not novel
fundamental physical law; all Born, phases, complex vectors and
preparations are assumed. Source channels are REP, not ontic things.
"""
from pathlib import Path
import json
import sympy as s
from soelve_r32_physical_chirality_witness import (
  CYCLE,CONTROLLED_CYCLE,rho_0,rho_plus,rho_y_plus,rho_y_minus,
  witness_probability,evolve,Y)
I=s.I

def basis_vectors(chirality):
    z=s.Matrix([1,0])
    p=s.Matrix([1,1])/s.sqrt(2)
    yc=s.Matrix([1,chirality*I])/s.sqrt(2)
    return s.kronecker_product(z,p,yc)

def trace(M):
    return s.simplify(s.trace(M))

def evaluate(chirality):
    assert chirality in (-1,1)
    phi=basis_vectors(chirality)
    psi=CYCLE*phi
    z=s.simplify((phi.H*psi)[0])
    assert z==(1+I*chirality)/4
    assert s.simplify((phi.H*phi)[0]-1)==0
    assert s.simplify((psi.H*psi)[0]-1)==0
    rho=phi*phi.H
    changed=(rho+psi*psi.H)/2
    assert trace(changed)==1
    fidelity=trace(rho*changed)
    hs_distance=s.simplify(trace((rho-changed)*(rho-changed)))
    assert fidelity==s.Rational(9,16)
    assert hs_distance==s.Rational(7,16)
    # The actual changed global state (16 complex amplitudes) includes
    # a physical ancillary witness, not a passive response label.
    plus=s.Matrix([1,1])/s.sqrt(2)
    initial=s.kronecker_product(plus,phi)
    evolved=CONTROLLED_CYCLE*initial
    assert s.simplify((evolved.H*evolved)[0]-1)==0
    recovered=CONTROLLED_CYCLE.H*evolved
    assert recovered==initial
    ancilla_rho=s.Matrix([[s.Rational(1,2),s.conjugate(z)/2],
                          [z/2,s.Rational(1,2)]])
    ancilla_purity=trace(ancilla_rho*ancilla_rho)
    assert ancilla_purity==s.Rational(9,16)
    # Postselect Y+ on ANCILLA. The source remains part of same
    # entangled joint event. No separate magical wavefunction reset.
    projected=(phi-I*psi)/2
    pY=s.simplify((projected.H*projected)[0])
    assert pY==s.Rational(1,2)+s.im(z)/2
    post_fidelity=s.simplify((projected.H*rho*projected)[0]/pY)
    assert post_fidelity==(
      s.Rational(13,20) if chirality==1 else s.Rational(5,12))
    _,full_density=evolve(rho_0,rho_plus,
       rho_y_plus if chirality==1 else rho_y_minus)
    assert witness_probability(full_density,Y)==pY
    return {"chirality":chirality,
       "cyclic_overlap":str(z),
       "unconditioned_source_fidelity":str(fidelity),
       "unconditioned_source_HS_change_squared":str(hs_distance),
       "ancilla_reduced_purity":str(ancilla_purity),
       "witness_Y_plus_probability":str(pY),
       "conditional_source_fidelity_after_Y_plus":str(post_fidelity),
       "full_unitary_inverse_restores_initial_joint_amplitude":True}

def run(out="r34_witness_source_backaction.json"):
    a=evaluate(1);b=evaluate(-1)
    assert a["unconditioned_source_HS_change_squared"]==b[
      "unconditioned_source_HS_change_squared"]=="7/16"
    assert a["ancilla_reduced_purity"]==b["ancilla_reduced_purity"]=="9/16"
    assert a["witness_Y_plus_probability"]=="5/8"
    assert b["witness_Y_plus_probability"]=="3/8"
    result={"status":"R34 exact conditional quantum-instrument DER/DEM; not fundamental physics GEN",
      "source":"R32 known 4-qubit controlled cycle and physically involved ancillary phase-sensitive witness",
      "backaction_identity":"rho'_S=(rho_S+U rho_S U†)/2; fidelity=(1+|<phi|U|phi>|²)/2",
      "coherent_full_inverse_without_readout":True,
      "two_chirality_cases":[a,b],
      "conclusion":"The phase-sensitive witness acts on and entangles with the actual source; source backaction is calculable and finite, satisfying GTRCM's demand against a disembodied mathematical spectator WITHIN this quantum model.",
      "limitations":[
        "Quantum source, ancilla preparation, complex phase reference and Born readout are assumed.",
        "No physical quantum hardware run; results are exact software matrix calculations.",
        "The final Y readout remains a selected quantum instrument; no Born-rule emergence, no energy/thermodynamic irreversible measurement theorem.",
        "No CFS full-universal-measure self-consistent backreaction was derived; this uses a published cycle test protocol, not yet coupled CFS field equations.",
        "One model demonstrating mutual response is not a unique GTRCM universal microevent law."]}
    Path(out).write_text(json.dumps(result,indent=2,ensure_ascii=False)+"\n")
    print("PASS R34: changed source fidelity 9/16, squared HS change 7/16; ancilla purity 9/16.")
    print("PASS R34: registered Y+ changes conditional source fidelity 13/20 vs 5/12.")
    print("PASS R34: full source+ancilla evolution exactly reverses before readout.")
    return result
if __name__=="__main__":run()
