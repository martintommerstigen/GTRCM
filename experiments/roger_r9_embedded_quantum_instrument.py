#!/usr/bin/env python3
"""Roger R9 — physically embedded quantum instrument and observer-relative access.

Exact SymPy matrices, not numerical approximations. Quantum Hilbert/Born/unitary
rules are explicit REP inputs, NOT generated from GTRCM P0-P11.
GTRCM status REP/DER/DEM/NEG/OPEN.
"""
import json
import sympy as sp
I=sp.I
Q=sp.Rational
E=lambda i,n: sp.eye(n)[:,i]

def same(a,b):
    diff=a-b
    return all(sp.simplify(e)==0 for e in diff)

def expectation(rho,vector):
    return sp.simplify((vector.conjugate().T*rho*vector)[0])

def ptr_prob(joint,j):
    return sp.simplify(sp.trace(joint*sp.kronecker_product(sp.eye(3),E(j,3)*E(j,3).T)))

def partial_trace_source(joint):
    # state ordering: source index a, pointer index k
    return sp.Matrix(3,3,lambda a,b:sp.simplify(
        sum(joint[3*a+k,3*b+k] for k in range(3))))

def partial_trace_pointer(joint):
    return sp.Matrix(3,3,lambda a,b:sp.simplify(
        sum(joint[3*k+a,3*k+b] for k in range(3))))

def main():
    t=Q(1,6)
    r=Q(1,12)
    rho=lambda t, r=r: sp.Matrix([[Q(1,3),I*t,r],[-I*t,Q(1,3),0],[r,0,Q(1,3)]])
    rp,rm,r0=rho(t),rho(-t),rho(0)
    for r in (rp,rm,r0):
        assert same(r,r.conjugate().T)
        assert sp.trace(r)==1
        assert all(e>0 for e in r.eigenvals())
    # Every coarse-graining of the computational ('position') basis is identical.
    for mask in range(8):
        P=sum((E(j,3)*E(j,3).T for j in range(3) if (mask>>j)&1),sp.zeros(3,3))
        p=sp.trace(P*rp)
        assert p==sp.trace(P*rm)==sp.trace(P*r0)==Q(mask.bit_count(),3)
    # A physically different, phase-sensitive context distinguishes the sources.
    v0=sp.Matrix([1,I,0])/sp.sqrt(2)
    v1=sp.Matrix([1,-I,0])/sp.sqrt(2)
    v2=sp.Matrix([0,0,1])
    vs=(v0,v1,v2)
    projectors=tuple(v*v.conjugate().T for v in vs)
    assert same(sum(projectors,sp.zeros(3,3)),sp.eye(3))
    assert all(same(P*P,P) for P in projectors)
    assert all(same(projectors[i]*projectors[j],sp.zeros(3,3))
               for i in range(3) for j in range(3) if i!=j)
    phase_plus=[expectation(rp,v) for v in vs]
    phase_minus=[expectation(rm,v) for v in vs]
    phase_zero=[expectation(r0,v) for v in vs]
    assert phase_plus==[Q(1,6),Q(1,2),Q(1,3)]
    assert phase_minus==[Q(1,2),Q(1,6),Q(1,3)]
    assert phase_zero==[Q(1,3)]*3
    tv=sp.simplify(sum(abs(a-b) for a,b in zip(phase_plus,phase_minus))/2)
    assert tv==Q(1,3)

    # Same physical unitary operator, two differently prepared pointer states.
    shift=sp.Matrix(3,3,lambda a,b: int(a==(b+1)%3))
    assert same(shift*shift.conjugate().T,sp.eye(3))
    U=sum((sp.kronecker_product(projectors[j],shift**j) for j in range(3)),
          sp.zeros(9,9))
    assert same(U*U.conjugate().T,sp.eye(9))
    assert same(U.conjugate().T*U,sp.eye(9))

    pointer_ready=E(0,3)
    pointer_immune=sp.ones(3,1)/sp.sqrt(3)
    assert same(shift*pointer_immune,pointer_immune)
    before_ready=sp.kronecker_product(rp,pointer_ready*pointer_ready.conjugate().T)
    after_ready=sp.simplify(U*before_ready*U.conjugate().T)
    after_source=partial_trace_source(after_ready)
    after_pointer=partial_trace_pointer(after_ready)
    assert same(after_source,sum((P*rp*P for P in projectors),sp.zeros(3,3)))
    assert [ptr_prob(after_ready,j) for j in range(3)]==phase_plus
    assert [after_pointer[j,j] for j in range(3)]==phase_plus
    assert all(after_pointer[a,b]==0 for a in range(3) for b in range(3) if a!=b)
    assert not same(after_source,rp)
    # NEG correction: if r=0, source is already diagonal in instrument
    # basis; coupling records a distinction but does not disturb source.
    aligned=rho(t,Q(0))
    assert same(sum((P*aligned*P for P in projectors),sp.zeros(3,3)),aligned)
    assert sorted(before_ready.eigenvals().keys(),key=lambda x:float(x)) == sorted(
        after_ready.eigenvals().keys(),key=lambda x:float(x))

    before_immune=sp.kronecker_product(rp,pointer_immune*pointer_immune.conjugate().T)
    after_immune=sp.simplify(U*before_immune*U.conjugate().T)
    assert same(after_immune,before_immune)
    assert same(partial_trace_source(after_immune),rp)
    assert [ptr_prob(after_immune,j) for j in range(3)] == [Q(1,3)]*3

    # The same unitarily invariant total physics yields different local
    # observer records depending on physical readiness of the instrument.
    result={
        "status":"REP/DER/DEM/NEG; pre-assumed Hilbert and Born",
        "two_distinct_source_spectra": [str(k) for k in rp.eigenvals().keys()],
        "computational_basis_all_8_coarse_grainings_equal":True,
        "phase_sensitive_record_plus":[str(x) for x in phase_plus],
        "phase_sensitive_record_minus":[str(x) for x in phase_minus],
        "phase_sensitive_total_variation":str(tv),
        "global_unitary_dim":9,
        "unitary_reversible":True,
        "pointer_ready_yields_information_and_backreaction":True,
        "aligned_eigenbasis_counterexample_no_source_backreaction":True,
        "pointer_immune_same_unitary_yields_no_record_or_source_change":True,
        "global_nonzero_spectrum_preserved":True,
        "physical_claim":"Same quantum source can be individuated differently by physically prepared, source-coupled instruments",
        "not_generated":"quantum amplitudes, complex Hilbert space, Born, physical instrument types and source-selection"
    }
    print(json.dumps(result,indent=2,ensure_ascii=False))
    print("R9 EXACT PASS")
if __name__=="__main__":
    main()
