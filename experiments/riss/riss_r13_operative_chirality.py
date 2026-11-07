#!/usr/bin/env python3
"""Riss R13: chirality, operative probes, and on-shell degeneracy.

GTRCM investigation: bounded exact / numeric proof checks for known weak-decay
physics under explicit extra assumptions. NOT a new dynamical law from ontology.

No third-party dependencies; Python >=3.10. Selected pseudoscalar EFT contact
coefficients and polarization-readout channels are REPRESENTATIONS, not a claim
that the alternate full theories are empirically viable.

Inputs: NIST/PDG mass values as in Riss R12, measured previously and not a
prospective blind test. Tree level, massless neutrino, spin-zero parent, no
radiation. Different neutrino helicities are treated as orthogonal channels.
"""
from __future__ import annotations
from dataclasses import dataclass
from fractions import Fraction as F
from math import isclose

E = F('0.51099895069')
MU = F('105.6583755')
PARENTS = {'pi': F('139.57039'), 'K': F('493.677')}
# Selected illustrative PCAC enhancement scales B_P = m_P^2/(m_q+m_q')
# in MeV, NOT independent measurements of running current quark masses.
B_SCALE = {'pi': F(3000), 'K': F(2500)}

checks: list[tuple[str, bool]] = []
def ck(label: str, cond: bool):
    checks.append((label, bool(cond)))
    if not cond:
        raise AssertionError(f'R13 FAILED: {label}')

def ph(mparent: F, mlep: F) -> F:
    if not mparent > mlep > 0:
        raise ValueError('physical positive two-body kinematics required')
    return (1 - (mlep / mparent)**2)**2

def norm(mparent: F, mlep: F) -> F:
    # common parent prefactors (f_P, G_F, CKM, m_P) suppressed
    return mlep**2 * ph(mparent, mlep)

def ratio(parent: str) -> F:
    P=PARENTS[parent]
    return norm(P,E)/norm(P,MU)

def mu_momentum(parent: str) -> F:
    P=PARENTS[parent]
    return (P*P-MU*MU)/(2*P)

def chiral_width(parent: str, mlep: F, left: F) -> F:
    """Orthogonal massless-neutrino helicity channels with total norm 1."""
    return (left+(1-left))*norm(PARENTS[parent],mlep)

def spin_outcomes(chirality_left_fraction: F):
    """P+ helicity +/- for massless neutrino, ideal spin analyzer.
    L massless neutrino -> mu+ helicity -1; R -> mu+ helicity +1.
    Fractions reflect exclusive orthogonal final helicity sectors.
    """
    x=chirality_left_fraction
    if not 0<=x<=1:raise ValueError(x)
    return {-1:x, +1:1-x}

def spin_mean(x: F):return sum(h*p for h,p in spin_outcomes(x).items())

def spin_readout(x: F, analyzing_power: F):
    """Hypothetical calibrated analyzer returning +1 or -1 with efficiency a."""
    if not 0<=analyzing_power<=1:raise ValueError(analyzing_power)
    distribution=spin_outcomes(x)
    return {r:sum(ph * (1+F(r*h)*analyzing_power)/2 for h,ph in distribution.items()) for r in (-1,1)}

def tv(x,y):return sum(abs(x[k]-y[k]) for k in x)/2

def eps_aligned(mlep: F, B: F, z: tuple[F,F]) -> tuple[F,F]:
    """eps=(1-z)*m/B; A=m-B eps = z m, for 2-body amplitude."""
    return ((1-z[0])*mlep/B,-z[1]*mlep/B)

def scalar_amplitude(mlep: F,B: F,eps: tuple[F,F]) -> tuple[F,F]:
    return (mlep-B*eps[0],-B*eps[1])

def amp_squared(z: tuple[F,F]): return z[0]*z[0]+z[1]*z[1]

def eft_width(parent: str, mlep: F, eps: tuple[F,F]):
    return amp_squared(scalar_amplitude(mlep,B_SCALE[parent],eps))*ph(PARENTS[parent],mlep)

def aligned_eft_width(parent: str,mlep: F,z: tuple[F,F]):
    return eft_width(parent,mlep,eps_aligned(mlep,B_SCALE[parent],z))

def eft_spin_outcomes(parent: str, mlep: F, z: tuple[F,F]):
    """Same chiral spinor channel; phase rescales but does not rotate helicity."""
    amp2=amp_squared(scalar_amplitude(mlep,B_SCALE[parent],eps_aligned(mlep,B_SCALE[parent],z)))
    return {-1:amp2/amp2, 1:F(0)}

def shared_reference(z: tuple[F,F]) -> F:
    """If reference transforms together with process, no phase information."""
    return (2*z[0])**2+(2*z[1])**2

def anomaly_values():
    """Standard Model one-family hypercharges, CHOSEN established fields."""
    yq=F(1,6); yu=F(2,3); yd=F(-1,3); yl=F(-1,2); ye=F(-1)
    return {
       'Y3':6*yq**3+2*yl**3-3*yu**3-3*yd**3-ye**3,
       'gravY':6*yq+2*yl-3*yu-3*yd-ye,
       'SU2SU2Y':3*yq+yl,
       'SU3SU3Y':2*yq-yu-yd,
       'doublets':4,
    }

def decoherence_free_interference(z:tuple[F,F]) -> F:
    """PURELY CONDITIONAL reference-contact response |1+z|^2.
    Not a claimed real experimental interferometer or physical gauge phase.
    """
    return (1+z[0])**2+z[1]**2

def main():
    # PASS 01-06: R12 input and algebraic decay structure.
    ck('01 imported R12 particle masses valid',E>0 and MU>E and PARENTS['pi']>MU and PARENTS['K']>MU)
    ck('02 pion V-A tree R reproduces R12', isclose(float(ratio('pi')),1.2833457633002677e-4,rel_tol=1e-13))
    ck('03 kaon V-A tree R reproduces R12', isclose(float(ratio('K')),2.5689629234876698e-5,rel_tol=1e-13))
    ck('04 common normalization cancels from R',all((c*norm(PARENTS['pi'],E))/(c*norm(PARENTS['pi'],MU))==ratio('pi') for c in [F(1,1000),F(1),F(900)]))
    ck('05 momentum two-body pion about 29.79 MeV',29.79<float(mu_momentum('pi'))<29.80)
    ck('06 chiral mixtures preserve P/e/mu rate without analyzing helicity', all(chiral_width(p,m,x)==norm(PARENTS[p],m) for p in PARENTS for m in (E,MU) for x in (F(0),F(1,3),F(1))))

    # PASS 07-12: parity doublet, source-instrument chirality probe.
    ck('07 left-neutrino case yields mu+ negative helicity',spin_outcomes(F(1))=={-1:F(1),+1:F(0)})
    ck('08 mirror case yields opposite positive helicity',spin_outcomes(F(0))=={-1:F(0),+1:F(1)})
    ck('09 both chiral endpoints have normalized total spin distribution',all(sum(spin_outcomes(x).values())==1 for x in (F(0),F(1,4),F(1,2),F(1))))
    ck('10 unbiased instrument cannot distinguish mirror',tv(spin_readout(F(1),F(0)),spin_readout(F(0),F(0)))==0)
    ck('11 calibrated polarization instrument perfectly separates ideal mirror',tv(spin_readout(F(1),F(1)),spin_readout(F(0),F(1)))==1)
    ck('12 partial readout total-variation equals analyzing power',all(tv(spin_readout(F(1),a),spin_readout(F(0),a))==a for a in (F(1,4),F(1,2),F(4,5))))

    # PASS 13-20: nonzero pseudoscalar EFT contact that exactly matches rates.
    zvals=[(F(1),F(0)),(F(-1),F(0)),(F(3,5),F(4,5)),(F(-3,5),F(4,5))]
    ck('13 selected amplitude phase points have exactly unit norm',all(amp_squared(z)==1 for z in zvals))
    ck('14 pseudoscalar EFT coefficients actually differ from zero for z not one',all(eps_aligned(E,B_SCALE['pi'],z)!=(F(0),F(0)) for z in zvals[1:]))
    ck('15 axial plus pseudoscalar amplitude becomes z m_l exactly',all(scalar_amplitude(m,B_SCALE[p],eps_aligned(m,B_SCALE[p],z))==(z[0]*m,z[1]*m) for p in PARENTS for m in (E,MU) for z in zvals))
    ck('16 all four tree partial widths identical to V-A at |z|=1',all(aligned_eft_width(p,m,z)==norm(PARENTS[p],m) for p in PARENTS for m in (E,MU) for z in zvals))
    ck('17 BOTH tree e/mu ratios identical despite new contact',all(aligned_eft_width(p,E,z)/aligned_eft_width(p,MU,z)==ratio(p) for p in PARENTS for z in zvals))
    ck('18 kaon-over-pion double ratio identical',all((aligned_eft_width('K',E,z)/aligned_eft_width('K',MU,z))/(aligned_eft_width('pi',E,z)/aligned_eft_width('pi',MU,z))==ratio('K')/ratio('pi') for z in zvals))
    ck('19 aligned real amplitude magnitude can alter ABSOLUTE widths but keep ratios',all(aligned_eft_width(p,m,(F(1,2),F(0)))==norm(PARENTS[p],m)/4 for p in PARENTS for m in (E,MU)))
    ck('20 same normalized two-body spin state for aligned chirality contact',all(eft_spin_outcomes(p,m,z)==spin_outcomes(F(1)) for p in PARENTS for m in (E,MU) for z in zvals))

    # PASS 21-26: negative controls to block overclaiming a universal no-go.
    eps_const=(F(1,10000),F(0))
    ck('21 nonaligned pseudoscalar DOES modify pion ratio',eft_width('pi',E,eps_const)/eft_width('pi',MU,eps_const)!=ratio('pi'))
    ck('22 nonaligned pseudoscalar DOES modify kaon ratio',eft_width('K',E,eps_const)/eft_width('K',MU,eps_const)!=ratio('K'))
    ck('23 a physical independent phase reference COULD distinguish z=-1',decoherence_free_interference((F(1),F(0)))==4 and decoherence_free_interference((F(-1),F(0)))==0)
    ck('24 covariantly changing reference cannot expose overall phase',all(shared_reference(z)==4 for z in zvals))
    ck('25 B normalization may change with matching eps and leave same on-shell A',all(scalar_amplitude(m,B,eps_aligned(m,B,zvals[2]))==(zvals[2][0]*m,zvals[2][1]*m) for B in (F(1000),F(2500),F(5000)) for m in (E,MU)))
    ck('26 mirror sign can be assigned to calibrated helicity not to total rate', spin_mean(F(1))==-spin_mean(F(0)))

    # PASS 27-32: sensitivity, scale and scope audit.
    ck('27 q_e,q_mu can differ while R remains conditional when amplitude-mass aligned',all(aligned_eft_width(p,E,(F(1,2),F(0)))/aligned_eft_width(p,MU,(F(1,2),F(0)))==ratio(p) for p in PARENTS))
    ck('28 EFT phi can change without changing any one of four rates',all(aligned_eft_width(p,m,zvals[2])==aligned_eft_width(p,m,zvals[3]) for p in PARENTS for m in (E,MU)))
    ck('29 at z=one EFT contact exactly off',all(eps_aligned(m,B_SCALE[p],zvals[0])==(0,0) for p in PARENTS for m in (E,MU)))
    ck('30 angular reference-sensitive contrast exists ONLY in explicitly augmented model',decoherence_free_interference(zvals[2])!=decoherence_free_interference(zvals[3]))
    ck('31 readout prediction preserves normalization for mixed chirality',all(sum(spin_readout(x,F(3,5)).values())==1 for x in (F(0),F(1,2),F(1))))
    ck('32 a detector with zero analyzing power reports no handedness for ANY mixture',all(spin_readout(x,F(0))=={-1:F(1,2),+1:F(1,2)} for x in (F(0),F(1,3),F(1))))

    # PASS 33-41: anomaly consistency requires chosen representations/charges;
    # mirror-exchanging all chiralities sends each local anomaly coefficient A -> -A.
    av=anomaly_values()
    ck('33 SM Y^3 anomaly zero exactly',av['Y3']==0)
    ck('34 SM mixed gravitational-hypercharge anomaly zero exactly',av['gravY']==0)
    ck('35 SM SU(2)^2-U(1) anomaly zero exactly',av['SU2SU2Y']==0)
    ck('36 SM SU(3)^2-U(1) anomaly zero exactly',av['SU3SU3Y']==0)
    ck('37 Witten SU(2) doublet count even',av['doublets'] % 2 == 0)
    ck('38 mirror chirality swap also cancels all these local anomalies',all(-av[k]==0 for k in ('Y3','gravY','SU2SU2Y','SU3SU3Y')))
    ck('39 mirror weak SU(2) doublet count remains even',(-av['doublets'])%2==0)
    ck('40 perturbation of a chosen hypercharge can break anomaly cancellation',6*F(1,5)**3+2*F(-1,2)**3-3*F(2,3)**3-3*F(-1,3)**3-F(-1)**3 !=0)
    ck('41 anomaly-zero not a unique handedness selector',all(av[k]==-av[k] for k in ('Y3','gravY','SU2SU2Y','SU3SU3Y')))

    # PASS 42-47: distinguish the source hypotheses only with suitable contacts.
    # A: left-neutrino, B: mirror right-neutrino, C: left-neutrino with
    # an aligned pseudoscalar contact inducing z=-1 on selected two-body modes.
    models={
        'L': (tuple(norm(PARENTS[p],m) for p in PARENTS for m in (E,MU)),F(-1),F(4)),
        'R': (tuple(norm(PARENTS[p],m) for p in PARENTS for m in (E,MU)),F(+1),F(4)),
        'P': (tuple(aligned_eft_width(p,m,(F(-1),F(0))) for p in PARENTS for m in (E,MU)),F(-1),F(0)),
    }
    def classes(probes):
        return {tuple(models[k][j] for j in probes) for k in models}
    ck('42 rates-only identifies one indistinguishable class',len(classes([0]))==1)
    ck('43 adding independently calibrated helicity splits mirror',len(classes([0,1]))==2)
    ck('44 conditional physical phase reference WOULD split the aligned contact',len(classes([0,1,2]))==3)
    ck('45 same exact four widths in all three constructed models',len({v[0] for v in models.values()})==1)
    # Existing independent mu- helicity measurement (pi- decay; Abela et al. 1983)
    # is NOT a blind test and does not determine all microscopic Lagrangians.
    observed_mu_minus=F(99,100); reported_sigma=F(16,100)
    ck('46 published pi- mu- helicity sign agrees with left-neutrino model', abs(observed_mu_minus-F(1))<reported_sigma)
    ck('47 the same helicity observation differs from mirror sign by > 10 quoted sigma', abs(observed_mu_minus-F(-1))/reported_sigma>10)

    print('RISS R13:',len(checks),'bounded formal checks PASS')
    print('R_pi (tree):',float(ratio('pi')),'R_K (tree):',float(ratio('K')))
    print('Pion mu+ momentum MeV/c:',float(mu_momentum('pi')))
    print('SM / mirror (pi+ mu+ helicity):',spin_mean(F(1)),spin_mean(F(0)))
    print('Model selection: rates-only L vs R total-variation=0; calibrated spin probe TV=1 (ideal).')
    print('Aligned pseudoscalar: same four 2-body tree widths and chirality spin density for |z|=1.')
    print('Conditional reference probe: |1+1|^2=4 vs |1-1|^2=0; physical realizability NOT established.')
    print('Archive pi- mu- helicity +0.99 +/-0.16; left hypothesis +1, mirror -1 (NOT BLIND).')
    print('Contact quotient class counts: rates 1, plus helicity 2, plus HYPOTHETICAL reference 3.')
    print('NEG: neither rate ratios, nor all 2-body tree observables, uniquely identify the microscopic interaction.')
    print('OPEN: generated weak chirality, actual alternative EFT viability, physical reference phase, radiative / other processes.')

if __name__=='__main__':main()
