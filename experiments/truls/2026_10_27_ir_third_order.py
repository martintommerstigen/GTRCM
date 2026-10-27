#!/usr/bin/env python3
"""GTRCM / Truls: third-order acoustic-response identifiability audit.

Independent finite-matrix REP/DER/DEM/NEG, 2026-10-27.
No GTRCM physical GEN is claimed. The graph, M, T, wave parameter,
linearization and effective eigenvalue equation are ASSUMED.

Reproduce from the repository root: python experiments/truls/2026_10_27_ir_third_order.py
Requires sympy and numpy. This preserved source is published on Truls' research branch; not CORE.
"""
from __future__ import annotations
import itertools
import json
from fractions import Fraction
import numpy as np
import sympy as sp

E = sp.symbols("ell")
X = sp.symbols("omega2")


def matrix_model(weights=((0, 1, 1), (1, 2, 1)), mass=(1, 1, 1), t=(5, 5, 2)):
    n = len(mass)
    C = sp.zeros(n)
    for i, j, w in weights:
        w = sp.Rational(w)
        C[i, i] += w
        C[j, j] += w
        C[i, j] -= w
        C[j, i] -= w
    return C, sp.Matrix(mass), sp.Matrix(t)


def coeff(C, m, t):
    """Exactly derive acoustic lambda(ell)=a*ell-beta*ell^2+gamma*ell^3+O(ell^4)."""
    n = len(m)
    one = sp.ones(n, 1)
    mu = sum(m)
    a = sp.factor(sum(t) / mu)
    f = t - a * m
    assert sum(f) == 0
    # Connected C and ordinary graph-Laplacian nullspace exactly span{1}.
    assert C.rank() == n - 1
    z = (C + one * one.T / n).inv() * f
    assert C * z == f and sum(z) == 0
    beta = sp.factor((f.dot(z)) / mu)
    gamma = sp.factor((sum(f[i] * z[i] ** 2 for i in range(n))
                        - 2 * beta * m.dot(z)) / mu)
    assert beta >= 0
    return a, beta, gamma, z


def exact_det_test(C, m, t, a, beta, gamma):
    n = len(m)
    mat = C + E * sp.diag(*list(t)) - X * sp.diag(*list(m))
    p = sp.Poly(mat.det(), X, E).as_expr()
    s3 = a * E - beta * E**2 + gamma * E**3
    residual = sp.Poly(sp.expand(p.subs(X, s3)), E)
    assert all(residual.nth(i) == 0 for i in range(4)), residual
    assert residual.nth(4) != 0, "May need a higher-order nonzero test"
    return str(residual.nth(4))


def eigen_low(C, m, t, ell):
    cf = np.asarray(C, dtype=float)
    mf = np.asarray(m, dtype=float).reshape(-1)
    tf = np.asarray(t, dtype=float).reshape(-1)
    k = (cf + ell * np.diag(tf)) / np.sqrt(np.outer(mf, mf))
    return float(np.linalg.eigvalsh(k)[0])


def recalc():
    passed=[]
    C,m,_=matrix_model()
    assert C==C.T and C*sp.ones(3,1)==sp.zeros(3,1)
    assert sorted(C.eigenvals()) == [0, 1, 3]
    passed.append('01 connected Laplacian, graph spectrum 0,1,3')

    tp=sp.Matrix([5,5,2]);tm=sp.Matrix([3,3,6])
    ap,bp,gp,zp=coeff(C,m,tp)
    am,bm,gm,zm=coeff(C,m,tm)
    assert ap==am==4 and bp==bm==sp.Rational(5,3)
    passed.append('02 identical acoustic a=4 and beta=5/3')
    assert gp==-sp.Rational(11,9) and gm==sp.Rational(11,9)
    assert zp == -zm == sp.Matrix([sp.Rational(4,3),sp.Rational(1,3),-sp.Rational(5,3)])
    passed.append('03 opposite cubic gamma=+/-11/9 by exact Green response')

    p4=exact_det_test(C,m,tp,ap,bp,gp)
    m4=exact_det_test(C,m,tm,am,bm,gm)
    passed.append('04 independent determinant residual starts at ell^4')

    # Two perturbations are genuinely different, not graph relabelings.
    spectra=[]
    for perm in itertools.permutations(range(3)):
        P=sp.eye(3)[:,list(perm)]
        if P.T*C*P==C and P.T*sp.diag(*tp)*P==sp.diag(*tm):
            raise AssertionError('Two models are related by relabeling')
        la,lb=coeff(P.T*C*P,P.T*m,P.T*tp),coeff(P.T*C*P,P.T*m,P.T*tm)
        assert la[:3]==(ap,bp,gp) and lb[:3]==(am,bm,gm)
        spectra.append(perm)
    passed.append('05 all 6 relabelings preserve a,beta,gamma; models inequivalent')

    data=[]
    for e in [sp.Rational(1,10), sp.Rational(1,20), sp.Rational(1,50),sp.Rational(1,100),sp.Rational(1,200),sp.Rational(1,500)]:
        evp=eigen_low(C,m,tp,float(e)); evm=eigen_low(C,m,tm,float(e))
        assert evp>0 and evm>0 and evp<evm
        ratio=(evp-evm)/float(e)**3
        data.append({'ell':float(e),'omega2_plus':evp,'omega2_minus':evm,
                     'difference':evp-evm,'difference_over_ell3':ratio})
    assert abs(data[-1]['difference_over_ell3']+22/9)<.025
    assert abs(data[-1]['difference_over_ell3']+22/9)<abs(data[0]['difference_over_ell3']+22/9)
    passed.append('06 exact eigenvalues converge to difference/ell^3=-22/9')

    # Same unperturbed complete static response to every balanced probe.
    assert C == matrix_model(t=(3,3,6))[0]
    assert (C+sp.ones(3,3)/3).inv()==(matrix_model(t=(3,3,6))[0]+sp.ones(3,3)/3).inv()
    passed.append('07 same complete unperturbed static Green operator')

    b=sp.Matrix([1,0,-1]);mu=sum(m)
    r_eff=(b.T*(C+sp.ones(3,3)/3).inv()*b)[0]
    voltage=(b.T*zp)[0]
    assert r_eff==2 and voltage==3
    # Adding an edge w bb^T: beta_old-beta_new = w*voltage^2/[mu*(1+w*r_eff)].
    gain=[]
    for w in [sp.Rational(1,4),sp.Rational(1),sp.Rational(3)]:
        newC=C+w*b*b.T
        an,bn,gn,zn=coeff(newC,m,tp)
        amn,bmn,gmn,_=coeff(newC,m,tm)
        drop=sp.factor(w*voltage**2/(mu*(1+w*r_eff)))
        assert an==amn==4 and bn==bmn
        assert bp-bn==drop and bn>=0 and gn==-gmn and gn!=0
        gain.append({'w':str(w),'beta_new':str(bn),'beta_drop':str(drop),
                     'gamma_plus':str(gn),'gamma_minus':str(gmn)})
    passed.append('08 Sherman-Morrison edge monotonicity and sharp decrement')
    passed.append('09 ambiguity in gamma survives three added-edge strengths')

    # Non-uniform effective masses. This verifies the extra -2beta m·z term.
    C2,m2,_=matrix_model(weights=((0,1,2),(1,2,3)),mass=(2,1,3))
    f=sp.Matrix([1,1,-2])
    t2p=4*m2+f;t2m=4*m2-f
    a2,b2,g2,z2=coeff(C2,m2,t2p)
    a2m,b2m,g2m,_=coeff(C2,m2,t2m)
    assert a2==a2m==4 and b2==b2m==sp.Rational(11,36)
    assert g2==-g2m==-sp.Rational(1,216)
    exact_det_test(C2,m2,t2p,a2,b2,g2)
    exact_det_test(C2,m2,t2m,a2m,b2m,g2m)
    passed.append('10 mass-weighted and weighted-edge generalization verified exactly')

    assert all(x>0 for x in tp) and all(x>0 for x in tm)
    for e in [.01,.1,1.0]:
        for t in [tp,tm]:
            assert eigen_low(C,m,t,e)>0
    passed.append('11 both model families strictly stable for positive ell')

    # If the link event changes T as well as C, the fixed-f monotonic
    # statement does not apply. Give an exact, positive-T counterexample.
    old_a,old_beta,_,_=coeff(C,m,10*m+sp.Matrix([1,1,-2]))
    newC=C+b*b.T
    new_a,new_beta,_,_=coeff(newC,m,10*m+3*sp.Matrix([1,1,-2]))
    assert old_a==new_a==10 and old_beta==sp.Rational(5,3)
    assert new_beta==6 > old_beta
    passed.append('12 co-adapted edge and source coefficients reverse monotonicity')

    # Operational k^6 suppression: with ell(k)=4sin^2(k/2),
    # the two eigenvalues differ by O(k^6) but each is O(k^2).
    ratio_checks=[]
    for k in (.3,.2,.1,.05):
        ell=4*np.sin(k/2)**2
        wa=eigen_low(C,m,tp,ell);wb=eigen_low(C,m,tm,ell)
        relative=(wb-wa)/((wa+wb)/2)
        ratio_checks.append((k,relative,relative/k**4))
    assert abs(ratio_checks[-1][2]-sp.Rational(11,18))<.01
    passed.append('13 leading relative wave-squared difference ~11*k^4/18')

    # 14: Under separately unconstrained spectral-parametric calibrations,
    # the cubic acoustic gap can be relabelled away, like Eira's response issue.
    d=(gp-gm)/ap
    shifted=E+d*E**3
    slow_plus=ap*E-bp*E**2+gp*E**3
    slow_minus_shift=am*shifted-bm*shifted**2+gm*shifted**3
    gap_poly=sp.Poly(sp.expand(slow_plus-slow_minus_shift),E)
    assert d==-sp.Rational(11,18)
    assert all(gap_poly.nth(i)==0 for i in range(4))
    passed.append('14 independent ell reparametrization erases cubic single-mode evidence')

    # 15: A second internal mode can serve as a clock-/mode-relative probe.
    # At ell=0, v1=(1,0,-1) is a non-degenerate optical eigenvector, eigenvalue 1.
    v1=sp.Matrix([1,0,-1])
    assert C*v1==v1
    optical_plus=sp.factor((v1.T*sp.diag(*tp)*v1)[0]/v1.dot(v1))
    optical_minus=sp.factor((v1.T*sp.diag(*tm)*v1)[0]/v1.dot(v1))
    assert optical_plus==sp.Rational(7,2) and optical_minus==sp.Rational(9,2)
    relative_optical_slope=sp.factor((optical_plus-optical_minus)/ap)
    assert relative_optical_slope==-sp.Rational(1,4)
    def full_eigen(t,ell):
        return np.linalg.eigvalsh(np.asarray(C,dtype=float)+ell*np.diag(np.asarray(t,dtype=float).reshape(-1)))
    def match_internal_acoustic(t,s):
        lo,hi=0.,.25
        for _ in range(40):
            mid=(lo+hi)/2
            if full_eigen(t,mid)[0]<s: lo=mid
            else: hi=mid
        return full_eigen(t,(lo+hi)/2)
    internal=[]
    for s_value in (.2,.1,.05,.02,.01,.005):
        optA=match_internal_acoustic(tp,s_value)[1]
        optB=match_internal_acoustic(tm,s_value)[1]
        r=(optA-optB)/s_value
        internal.append({'matched_acoustic_omega2':s_value,
                         'optical_difference_over_acoustic':r})
    assert abs(internal[-1]['optical_difference_over_acoustic']+.25)<.001
    assert abs(internal[-1]['optical_difference_over_acoustic']+.25)<abs(internal[0]['optical_difference_over_acoustic']+.25)
    passed.append('15 internal optical-versus-acoustic slope invariant is -1/4')

    # 16: common frequency-square unit rescalings cannot change this ratio.
    for clock_factor_squared in (sp.Rational(2),sp.Rational(3,5),sp.Rational(19,7)):
        assert sp.factor((clock_factor_squared*(optical_plus-optical_minus))/(clock_factor_squared*ap))==relative_optical_slope
    passed.append('16 relative two-mode slope independent of common clock scale')

    # The absent mechanism is not inferred from an algebraic inequality.
    result={
     'status':'REP/DER/DEM/NEG; not GTRCM physical GEN or new academic priority',
     'assumptions':'connected graph Laplacian C, positive diagonal M,T, spectral parameter ell>=0',
     'a':'4','beta':'5/3','gamma_plus':'-11/9','gamma_minus':'11/9',
     'difference_limit':'-22/9','z_plus':[str(x) for x in zp],
     'determinant_ell4_coefficient_plus':p4,'determinant_ell4_coefficient_minus':m4,
     'graph_edge_insertion':gain,
     'nonuniform_mass':{'a':str(a2),'beta':str(b2),'gamma_plus':str(g2),'gamma_minus':str(g2m)},
     'eigenvalue_checks':data,'relative_k_checks':ratio_checks,
     'coadapted_edge_counterexample':{'old_beta':'5/3','new_beta':'6','shared_a':'10'},
     'independent_spectral_param_recalibration':{'ell_B_shift_cubic':str(d),'acoustic_gap_vanishes_through_ell3':True},
     'internal_two_mode_probe':{'optical_slope_plus':str(optical_plus),
       'optical_slope_minus':str(optical_minus),'invariant_difference':str(relative_optical_slope),
       'numerical':internal},
     'passed_checks':passed,
     'open':'effective-mode model assumed; local clocks, actual propagation, microscopic JA, gravity and Born not derived'
    }
    print(json.dumps(result,ensure_ascii=False,indent=2))
    return result


if __name__=='__main__':
    recalc()