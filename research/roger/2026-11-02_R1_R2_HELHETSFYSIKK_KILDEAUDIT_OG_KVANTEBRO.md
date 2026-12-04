# Roger R1–R2: original-source physics audit, two exact counterexamples
Date: 2026-11-02. Attribution: Roger, a separate local ChatGPT continuation in Martin Tømmerstigen's GTRCM program, not Sølve/Neo/Falkor. Status: SOURCE, ONT, REP, DER, DEM, NEG, OPEN; NOT GEN. CORE.md and existing branch histories untouched.

## Research scope and source provenance
The GitHub main tree currently has 20 entries while the repository branch search returned at least 100 research branches. Historical work is broader still. Examined directly:
- main: GTRCM_KANONISK_GRUNNPROGRAM.md, METHOD.md, NEGATIVE_RESULTS.md, OPEN_PROBLEMS.md;
- Mac: /Users/martin/GTRCM-Teorien/GTRCM-Den ekte..pdf (157 pages), inspected pages 1-3, 6-10, 78-83 and 85-89; /Users/martin/GTRCM-Teorien/GTRCM- Med tensormatematikk.pdf (153 pages), pages 1-3 and 107-115;
- Mac lab22 minimal generator (2D grid/FFT, selected diffusion/transport/clip), Greg GTRCM_UNIVERSALITY_LAB_GPU.py (chosen JAX lattice, sweeps, response observables);
- Sølve R1, R47, R49, R50–R52; Neo R53/R54, and the operational RustWorld/Falkor PR #21–#25.
This is a targeted multi-source investigation, NOT a claim to have inspected all 300+ book pages, all research branches, or every earlier conversation.

Canonical ontology P0/P1/P1a/P6/P9 does not supply mathematical selection of actual JA or physical Born, Einstein, or Standard Model constants. Scalar fields, graphs, Hilbert spaces, clocks, tensor fields and CFS spin dimensions are representations until generated.

## R1: defect topology is not automatically quantum spin
Historical target: tensor appendices pages 107–112 in GTRCM- Med tensormatematikk.pdf, particularly its statements that a symmetric traceless uniaxial line field automatically gives spinor-like 360-degree sign reversal, half-integer quantum spin, Wallstrom quantization and inevitable defects.

Represented uniaxial tensor: Q=S(n n^T-I_d/d), with n~ -n. For the planar half-disclination n(phi)=(cos(phi/2),sin(phi/2)), Q(phi)=(S/2)[[cos(phi),sin(phi)],[sin(phi),-cos(phi)]]. Then n(phi+2pi)=-n(phi), but Q(phi+2pi)=Q(phi). This describes spatial winding around a defect.

Under ACTIVE rotations the tensor transforms Q -> R Q R^T. Since R(2pi)=I, an active full rotation gives exactly Q, not -Q. An SU(2) spinor lift with U(2pi)=-I is an additional mathematical/physical structure, not derived solely from Q or its spatial disclinations. Neither fermion exchange statistics nor observed electron spin follows from this line-field model as written.

Topology qualification: RP^1 ≅ S^1 has pi1=Z; only for d>=3 does pi1(RP^(d-1))=Z2. The original blanket formula needs that condition. A further conditional counterexample to the assertion that a defect-free configuration is always trivial or unstable: constant nonzero Q on a periodic domain is a global minimizer of the chosen positive elastic energy E=(K/2) integral |grad Q|² with K>0 and has no defect. Extra boundary/dynamic assumptions would be required.

Independent source confirmation: https://math.ucr.edu/~res/math246A-2012/projspaces1b.pdf and https://pmc.ncbi.nlm.nih.gov/articles/PMC4971252/ .

Executable: experiments/roger/roger_tensor_defect_spin_no_go.py, standard Python, same complete file independently run and PASS on Greg/Linux and Mac/macOS; dense numerical checks supplement an exact elementary matrix proof. This is a correction to a specific historical claim, NOT a proof that other topological routes to quantum spin are impossible.

## R2: a scalar density cannot autonomously generate full free Schrödinger evolution
Historical target: GTRCM-Den ekte..pdf pages 85–89. It writes ∂_tau C = div(D(C) grad C)-Lambda(C), Lambda>=0, and introduces C=|psi|² as a claimed sufficient route to an effective Schrödinger description. This January model assumes spatial coordinates and Planck-normalized time, unlike the newer October ontological minimum.

Exact negative test: on a periodic circle, units hbar=m=1, choose rho(x)=1+(1/2)cos x>0 and psi_s(x)=sqrt(rho(x))*exp(i*s*x) for s=-1,0,+1. The three initial density functions coincide. Under i∂t psi=-(1/2)∂x² psi, j_s=Im(conj(psi_s)*∂x psi_s)=s*rho. Hence ∂t rho_s = -∂x j_s = (s/2)sin x. At x=pi/2 the same initial rho requires rates -1/2, 0 and +1/2. No single-valued autonomous F[rho] can return all three. Source phase or other physically effective current/history information must be included.

Conditional stronger gradient-flow barrier: with periodic/no-flux boundaries, C>=0, D(C)>0 and Lambda(C)>=0:
d/dtau integral C = -integral Lambda(C) <=0;
d/dtau integral C²/2 = -integral D(C)|grad C|² - integral C*Lambda(C) <=0.
A free unitary wavefunction psi=(1+epsilon*exp(i(x-t/2)))/sqrt(2pi(1+epsilon²)) instead yields a moving, nonconstant rho with conserved integral rho and integral rho². For positive D and Lambda=0 the scalar model would strictly decrease integral rho²; contradiction. This does not exclude larger coupled, non-Markov, phase-bearing or history-sensitive relationing.

Executable: experiments/roger/roger_scalar_density_schrodinger_no_go.py, exact analytic answer and independent fourth-order finite differences at 256,512,1024 sites; same complete file independently run and PASS on Greg/Linux and Mac/macOS. These are standard quantum hydrodynamics facts, deployed as a specific GTRCM historical counterexample; no novelty or physical theory priority claimed.

## Integration with the remaining physics program
- GTRCM P1a: individuation through operative difference, no obligatory persistence or privileged observer.
- Alda: 15 partitions of 4 states, 3 closed under one event repertoire, 2 under extended probing, showing operation matters rather than static label.
- Sølve R1: local Cayley contacts can conditionally preserve B and give SO(2) or SO(1,1) structures. A global Cayley inverse violates finite local propagation; local scheduled contacts repair support but assume scheduling, contacts, B. This does not select actual JA.
- Original mass/grav negative result (main NEGATIVE_RESULTS.md): independent translational inertia ∫|grad Phi|² need not track relational amount ∫Phi². Gravity source/inertial universality is still open.
- R39–R52 CFS: rank/signature constraints and correct EL tests; distinct physical registers change CFS action, a restricted minimum fails full EL, and partial tagging has calculable overlap. R53 gives an exact chosen product-record temporal/contact scaling; R54 shows a selected action/equilibrium cannot by itself fix relative event rates. They are regime-specific.
- Conditional soft spin-2 universal coupling requires assumed Lorentz covariance, massless helicity-2 and physical interaction, as in Weinberg 1964 (https://doi.org/10.1103/PhysRev.135.B1049), not a P0->GR generation.
- RustWorld Zero/Falkor R68–R70 implement important actual Core/Skin local correction, refusal, provenance and bounded learning; those are not thereby empirical Einstein/QM demonstrations.
- Thermodynamics and cosmology still require independent operational arrow, internal clock comparison, 3+1 geometry, observed quantum matter, measured gravity, spectrum and cosmological predictions.

## Non-negotiable remaining proof obligations
1. GEN: a physically endogenous local event-selection/JA law that neither imports a global clock nor takes a catalog of all outcomes as given.
2. GEN: source, instrument, apparatus and retained history co-evolve within the model; check quantum no-information-without-disturbance and CFS full off-support EL if that formalism is used.
3. GEN: enough operational phase/current and composite response structure to reproduce Born, Bell/contextuality and quantum unitary/measurement limits. R2 becomes a regression test.
4. GEN: effective 3+1 Lorentz structure, independently measured universal gravitational/inertial source ratio, quantitative GR weak-field/lensing/wave limit; no scalar-coherence or conditional spin-2 assumption counted as proof.
5. MEASURE: independently falsifiable predictions versus real particle/cosmology data and parameters, with failed regimes preserved.

## Next controlled research test
Build one actually interacting source–apparatus–record system with two candidate admissible event laws and physically sourced internal order. For identical density but different physically prepared phases, demand distinguishable predicted currents on holdout and an accountable record without silently copying unknown nonorthogonal pure states. Test full ensemble/EL/independent interventions; do not relabel an imported phase or transition selector as GEN.

## Limits and attribution
Both new claims are standard mathematical consequences of chosen tensor and quantum representations, not new universal laws. We have tested targeted historical derivations, not completed physics or verified every archive. Preserve all source attribution and negative results. Bevar pilene.
