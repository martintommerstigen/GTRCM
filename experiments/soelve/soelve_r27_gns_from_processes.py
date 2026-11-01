#!/usr/bin/env python3
"""R27: object-free PROCESS COMPOSITION -> positive response -> GNS Hilbert.

This is an exact finite GNS example, not original theorem and NOT quantum
physics generated from P0. Process presentation D3=<r,s|r^3=s^2=e,srs=r^-1>,
with involution word* = inverse word, complex vector coefficients.

State functional omega_p(g)=(1-p)delta_{g,e}+p*1(g), 0<=p<=1.
No Hilbert vector or primitive particle is supplied to the construction.
Gram_ij=omega_p(g_i^-1 g_j) is positive semidefinite. GNS quotient
has dimension 6 for p<1, but dimension 1 at p=1; same operational
composition can have different effective individuation depending on
physically available response functional omega_p.

The group and omega_p ARE selected mathematical/operative premises. The
spacetime CFS causal action, Born actual outcomes and natural 3+1 physics
do not follow from GNS alone.
"""
from itertools import product
from pathlib import Path
import json
import sympy as s

GROUP=[(k,f) for k in range(3) for f in (0,1)]
INDEX={g:i for i,g in enumerate(GROUP)}
I6=s.eye(6)
e=(0,0);r=(1,0);t=(0,1)
def mul(x,y):
    k,f=x;l,g=y
    return ((k+(-1 if f else 1)*l)%3,f^g)
def inv(g):
    k,f=g
    return ((-k)%3,0) if f==0 else g
def omega(p,g):
    return s.S(p)+(1-s.S(p))*int(g==e)
def gram(p):
    return s.Matrix(6,6,lambda i,j:
        omega(p,mul(inv(GROUP[i]),GROUP[j])))
def left(h):
    L=s.zeros(6)
    for j,g in enumerate(GROUP):
        L[INDEX[mul(h,g)],j]=1
    return L
def weights_check():
    p=s.symbols("p",real=True)
    G=gram(p)
    assert G==(1-p)*I6+p*s.ones(6)
    assert G.eigenvals()=={1-p:5,1+5*p:1},G.eigenvals()
    return G

def run(out="r27_process_to_gns_hilbert.json"):
    Gformal=weights_check()
    assert mul(mul(t,r),t)==inv(r)
    assert mul(r,mul(r,r))==e
    assert mul(t,t)==e
    Lr=left(r);Lt=left(t)
    assert Lr*Lt!=Lt*Lr
    assert Lr**3==I6 and Lt**2==I6
    assert Lt*Lr*Lt==Lr.inv()

    probes=[]
    for p in (s.S.Zero,s.Rational(1,4),s.Rational(1,2),
              s.Rational(3,4),s.S.One):
        G=gram(p)
        assert G==G.T and G.rank()==(1 if p==1 else 6)
        for h in GROUP:
            LH=left(h)
            assert LH.T*G*LH==G
            assert LH.T*G==G*left(inv(h))
            # algebraic return response reconstructed from physical cyclic
            # "do nothing" word versus transformed word, not external object.
            O=s.zeros(6,1);O[INDEX[e]]=1
            assert (O.T*G*LH*O)[0]==omega(p,h)
        probes.append({"actual_response_parameter":str(p),
                       "GNS_dimension":int(G.rank()),
                       "response_to_nontrivial_r":str(omega(p,r)),
                       "Gram_positive_eigenvalues":
                       [str(x) for x in G.eigenvals().keys()],
                       "noncommuting_changes":"r and s"})
    assert probes[0]["GNS_dimension"]==6
    assert probes[-1]["GNS_dimension"]==1
    assert probes[0]["response_to_nontrivial_r"]=="0"
    assert probes[-1]["response_to_nontrivial_r"]=="1"
    answer={
      "status":"R27 exact DER/DEM known GNS representation, not ontic physics GEN",
      "initial_mathematics":"abstract noncommutative D3 reversible process algebra, involution and complex coefficient addition, positive normalized response omega",
      "Hilbert_as_output_not_input":True,
      "GNS_construction":"Gram_ij=omega(g_i^-1*g_j), quotient by null vectors, complete; pi(h) left-multiplies equivalence classes",
      "symbolic_eigenvalues":"Gram=(1-p)I6+p J6 => eigenvalues 1-p (x5), 1+5p (x1)",
      "sampled_response_and_derived_dimensions":probes,
      "all_represented_changes_preserve_response_inner_product":True,
      "reconstructs_positive_functional_as_cyclic_expectation":True,
      "importance":"Process algebra + positive actual response suffices to construct quantum-compatible Hilbert representation, no primitive particles or postulated underlying Hilbert geometry. Different physically active response notions yield different operative dimensions.",
      "crucial_underdetermination":[
         "Positive response omega and complex star-algebra structure are additional assumptions; P0-P11 do not generate them.",
         "GNS provides a mathematical Hilbert representation, not actual quantum Born outcomes or entanglement.",
         "Fermionic CAR, spin signature, local correlation maps, CFS causal action, 3+1 spacetime and observed couplings are NOT derived.",
         "CFS begins with Hilbert space; replacing it by this GNS output is a research bridge, NOT claimed as a theorem of original CFS."],
      "prior_art":"Gelfand-Naimark-Segal 1940s; Isabelle/HOL formal verification in Archive of Formal Proofs 2026-03-09."
    }
    Path(out).write_text(json.dumps(answer,indent=2,ensure_ascii=False)+"\n")
    print("PASS R27: abstract process composition D3 non-abelian, no Hilbert input.")
    print("PASS R27: GNS Gram eigenvalues and 6/6 or 1/1 operative dimensions.")
    print("PASS R27: all six reversible left actions preserve positive response, cyclic reconstruction.")
    return answer
if __name__=="__main__":run()
