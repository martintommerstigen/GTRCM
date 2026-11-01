#!/usr/bin/env python3
"""R33: Direct OPERATIONAL readout of official CFS temporal C(x,y) by
a physically specified ancilla + FOUR prepared qutrits (no primitive spacetime).

C(x,y)=i Tr(y x Py Px - x y Px Py) = -2 Im T,
T=Tr(y x Py Px).
Spectral decompositions x=sum_i ai Pi, y=sum_j bj Qj
give T=sum_{j,i,k,l} bj ai Tr(Qj Pi Qk Pl).
Every term is a 4th-order Bargmann invariant, measured by a known
controlled four-cycle Hadamard-test (four source registers + ancilla).

Choose physical source prep probabilities proportional to |bj ai| over
(i,j,k,l), and apply a conditional Z gate to the ancilla iff bj ai<0.
Then one real phase-sensitive witness, measured in Y basis, has:
    p(Y+)=1/2 - C(x,y)/(4 Z),  Z=4*(sum|ai|)*(sum|bj|).
For R30 exact timelike pair alpha=100,beta=1,
    C=101 sqrt(3)/3, Z=1212, p=1/2-sqrt(3)/144.
Conjugating sources with witness reference held FIXED reverses p.
Conjugating the full apparatus (also Y -> -Y) restores p: the
orientation is a RELATIONAL response, not absolute handedness.

We explicitly permute all 162 basis vectors of controlled four-qutrit
cycle, factor it into three adjacent controlled SWAPs, and construct
all 16 coherent ancilla/source 162-vector states to verify their
Bargmann amplitudes. This is a software experiment, not physical lab
data. The Born projection, complex amplitudes, state preparations,
conditional phase sign controls and quantum circuit are ASSUMED.
Published cycle test: Wagner et al., QST 9 015030 (2024), DOI
10.1088/2058-9565/ad124c. CFS C: official CFS causal cones page.
"""
from __future__ import annotations
import json
from pathlib import Path
import sympy as s
from soelve_r30_time_orientation import U,X,PX,orientation,pair,spect_pair
from soelve_r27_gns_from_processes import gram

I=s.I
ID3=s.eye(3)

def digits(idx):
    return [(idx//27)%3,(idx//9)%3,(idx//3)%3,idx%3]
def from_digits(d):
    return d[0]*27+d[1]*9+d[2]*3+d[3]
def swap(idx,i,j):
    d=digits(idx)
    d[i],d[j]=d[j],d[i]
    return from_digits(d)
def cyclic(idx):
    # Three adjacent coherent controlled-swaps on the four target qutrits.
    a=swap(idx,0,1)
    a=swap(a,1,2)
    a=swap(a,2,3)
    assert a==from_digits(digits(idx)[1:]+digits(idx)[:1])
    return a
def verify_controlled_gate():
    # Control 0 means identity, control 1 means four-qutrit cycle:
    # a genuine permutation of 2*3^4=162 distinct full basis inputs.
    perm=[]
    for control in (0,1):
        for k in range(81):
            perm.append(81*control+(cyclic(k) if control else k))
    assert len(set(perm))==162 and sorted(perm)==list(range(162))
    return True

def eigendata(alpha=100,beta=1,conjugate=False):
    assert alpha>0 and beta>0
    x,y,px,py=pair(s.Integer(alpha),s.Integer(beta))
    vectors_x=[s.eye(3)[:,j] for j in (0,1)]
    vectors_y=[U[:,j] for j in (0,1)]
    if conjugate:
        vectors_x=[z.conjugate() for z in vectors_x]
        vectors_y=[z.conjugate() for z in vectors_y]
        x,y,px,py=[z.conjugate() for z in (x,y,px,py)]
    return x,y,px,py,vectors_x,vectors_y,[s.Integer(2),-s.Integer(1)],[s.Integer(alpha),-s.Integer(beta)]

def projector(v):
    return s.simplify(v*v.H)

def tensor4(a,b,c,d):
    return s.kronecker_product(a,b,c,d)

def coherent_cycle_signal(vectors):
    """Explicit pure 162-amplitude post-gate state, no sign oracle."""
    source=tensor4(*vectors)
    assert source.shape==(81,1)
    assert s.simplify((source.H*source)[0]-1)==0
    cycled=s.zeros(81,1)
    for i in range(81):
        cycled[cyclic(i)]=source[i]
    ancilla_0=source/s.sqrt(2)
    ancilla_1=cycled/s.sqrt(2)
    assert s.simplify((ancilla_0.H*ancilla_0)[0]-
                      s.Rational(1,2))==0
    assert s.simplify((ancilla_1.H*ancilla_1)[0]-
                      s.Rational(1,2))==0
    full=s.Matrix.vstack(ancilla_0,ancilla_1)
    assert full.shape==(162,1)
    z=s.simplify((source.H*cycled)[0])
    # Born Y projection evaluated on an ACTUALLY CHANGED ancilla marginal.
    # <Y> = i (v1^* v0 - v0^* v1) = Im z.
    yexpect=s.simplify(I*((ancilla_1.H*ancilla_0)[0]-
                           (ancilla_0.H*ancilla_1)[0]))
    assert s.simplify(yexpect-s.im(s.expand_complex(z)))==0
    return z,s.simplify(yexpect)

def model(alpha=100,beta=1,conjugate=False):
    assert verify_controlled_gate()
    x,y,px,py,ex,ey,ax,by=eigendata(alpha,beta,conjugate)
    T_direct=s.simplify(s.trace(y*x*py*px))
    C_direct=orientation(x,y,px,py)
    assert s.simplify(C_direct+2*s.im(s.expand_complex(T_direct)))==0
    assert spect_pair(x,y)["causal_class"]=="timelike" if alpha==100 else True
    Z=4*sum(s.Abs(z) for z in ax)*sum(s.Abs(z) for z in by)
    assert Z==4*3*(alpha+beta)
    constructed=s.S.Zero
    weighted_expect=s.S.Zero
    count=0
    examples=[]
    for j in range(2):
      for i in range(2):
       for k in range(2):
        for l in range(2):
         vectors=(ey[j],ex[i],ey[k],ex[l])
         z,Yexpect=coherent_cycle_signal(vectors)
         cycle_trace=s.simplify(s.trace(
             projector(vectors[0])*projector(vectors[1])*
             projector(vectors[2])*projector(vectors[3])))
         assert s.simplify(z-cycle_trace)==0,(j,i,k,l,z,cycle_trace)
         coefficient=by[j]*ax[i]
         constructed+=coefficient*z
         # Actual conditional controlled-Z on the ancilla if coefficient
         # is negative. This transforms its measured Y expectation by -1.
         sign=s.Integer(1) if coefficient>0 else s.Integer(-1)
         p_selected=s.Abs(coefficient)/Z
         weighted_expect+=p_selected*sign*Yexpect
         assert s.simplify((1+sign*Yexpect)/2)>=0
         count+=1
         if len(examples)<3:
          examples.append({"j":j,"i":i,"k":k,"l":l,
                   "cycle_Bargmann":str(z),
                   "physical_controlled_phase_sign":str(sign)})
    assert count==16
    assert s.simplify(constructed-T_direct)==0
    assert s.simplify(weighted_expect-s.im(s.expand_complex(T_direct))/Z)==0
    assert s.simplify(weighted_expect+C_direct/(2*Z))==0
    pY=s.simplify((1+weighted_expect)/2)
    return {"alpha":alpha,"beta":beta,"conjugated":conjugate,
       "causal_type":spect_pair(x,y)["causal_class"],
       "trace_four_order":str(T_direct),
       "official_CFS_time_orientation":str(C_direct),
       "absolute_weight_sum_Z":str(Z),
       "weighted_ancilla_Y_mean":str(weighted_expect),
       "one_physical_witness_probability_Y_plus":str(pY),
       "full_coherent_four_qutrit_preparations":count,
       "reversible_controlled_cycle_states":162,
       "example_cycle_terms":examples}

def run(out="r33_direct_cfs_time_orientation_witness.json"):
    pos=model(100,1,False)
    neg=model(100,1,True)
    assert pos["causal_type"]==neg["causal_type"]=="timelike"
    assert pos["official_CFS_time_orientation"]=="101*sqrt(3)/3"
    assert neg["official_CFS_time_orientation"]=="-101*sqrt(3)/3"
    assert pos["one_physical_witness_probability_Y_plus"]==str(
        s.Rational(1,2)-s.sqrt(3)/144)
    assert neg["one_physical_witness_probability_Y_plus"]==str(
        s.Rational(1,2)+s.sqrt(3)/144)
    assert s.simplify(s.sympify(pos["one_physical_witness_probability_Y_plus"])+
                      s.sympify(neg["one_physical_witness_probability_Y_plus"])-1)==0
    # No true absolute orientation: conjugate physical source AND the
    # measurement's handed Y phase reference (Y -> -Y) gives same p.
    conj_all_probability=s.simplify(1-s.sympify(
        neg["one_physical_witness_probability_Y_plus"]))
    assert conj_all_probability==s.sympify(
        pos["one_physical_witness_probability_Y_plus"])
    # Entire CFS time functional recovered as response from a
    # physically specified quantum circuit ensemble, NOT by simply
    # consulting a preexisting sign label.
    res={"status":"R33 exact DER/DEM under standard quantum Born/protocol assumptions, not GTRCM GEN nor a performed physical laboratory experiment",
      "source_of_official_orientation":"https://causal-fermion-system.com/theory/math/cones/",
      "cycle_test_prior_art":"Wagner et al. QST 9 015030 (2024) DOI 10.1088/2058-9565/ad124c",
      "identity":"C(x,y)=-2 Im Tr(yx Py Px)=-2 Im sum_{j,i,k,l} bj ai Tr(Qj Pi Qk Pl)",
      "implemented_preparation":"four independently selected pure qutrits from x,y spectral subspaces, plus coherent Y-measured ancilla",
      "actual_reversible_circuit":"three controlled adjacent qutrit SWAPs, full 2*3^4=162 basis permutation",
      "physical_conditional_phase":"ancilla Z if selected coefficient bj*ai<0; sign stored in preparation/control and physically flips Y expectation",
      "source_preparation_weights":"|bj ai|/Z, k,l each independently chosen; Z=4*(sum_i|ai|)*(sum_j|bj|)",
      "witness_law":"P(Y+)=1/2-C(x,y)/(4Z)",
      "timelike_original":pos,
      "timelike_conjugated":neg,
      "conjugate_full_apparatus_returns_original_P_Y_plus":str(conj_all_probability),
      "crucial_conclusion":"A dedicated PHYSICAL MODEL OF a phase-sensitive internal quantum witness can register the sign of the published CFS temporal functional, through cyclic effects, not from pre-known sign metadata. But a fully conjugated world/apparatus retains same outcome statistics: the sign is relative.",
      "scope_and_open": [
         "This is a calculated quantum instrument, not an actual qubit/qutrit lab run.",
         "A fixed phase reference, coherently controlled cyclic swaps, standard Born rule, chosen projective preps and CFS x,y are all REP inputs.",
         "A negative-spectral-weight control is physically a conditional Z gate, not an external score of the resulting orientation.",
         "Time arrow is defined by C only for timelike pairs, not all response comparisons.",
         "Physical 3+1 spacetime, the actual local interaction rule, Planck/Einstein/Born parameter selection have not been generated by GTRCM P0–P11."
      ]}
    Path(out).write_text(json.dumps(res,indent=2,ensure_ascii=False)+"\n")
    print("PASS R33: all 16 coherent four-qutrit cycle states explicitly simulated.")
    print("PASS R33: official CFS time orientation recovered from quantum ancilla response.")
    print("PASS R33: conjugate all system+apparatus -> same result; all 162 controlled cycle states reversible.")
    return res
if __name__=="__main__":run()
