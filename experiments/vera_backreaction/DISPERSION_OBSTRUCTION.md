# Sigrid — locality, conserved load and wave response, 2026-10-15

## Historical position

Vera's latest source: commit 6b069122382c75a1f7247232858122e9aec59d20,
notes/2026-10-15_vera_lokal_bevaring_kollektiv_motrespons_og_skjerming.md.
Whole-theory anchor reread: GTRCM_HELHET/00_GTRCM_SOM_HELHET.md at
f8b32322024b14f9485b6fe688031a5c3bbc73f4.

Vera derives collective compensation from conserved local evolution, but her canonical Hamiltonian H=p^T Lp/2+E(q) has omega proportional to wave number squared in the homogeneous unsourced sector. This note asks whether merely changing the local kinetic polynomial fixes that obstacle.

Status: conditional finite-graph/spectral DER and numerical checks. Not GTRCM GEN. Relationing is not derived from a graph; the graph, variables, canonical structure, and polynomial class are assumed.

## Precise restricted result

Assume a connected periodic homogeneous lattice with symmetric Laplacian L, lambda(k)~|k|^2. In its linear unsourced bulk let
H(q,p)=p^T f(L)p/2 + kappa q^T Lq/2, kappa>0.

The spatial Hessian kappa L is the stipulated unscreened static susceptibility: q=(kappa L)^+s for compatible balanced sources, with the uniform mode treated separately. In three normally transporting spatial dimensions this is the candidate 1/r Green behavior. The ring computation below checks dispersion, not a 3D inverse-square law.

Assume exact preservation of sum(q) for arbitrary p. Since q_dot=f(L)p, this requires f(0)=0.
Assume further f is a nonzero finite-degree polynomial in L, of degree and coefficients independent of system size, and is positive on nonzero small eigenvalues. This implies finite-range couplings on the chosen graph. Let its first nonzero term be c lambda^r, r>=1, c>0.

Hamilton's equations give q_ddot=-kappa f(L)Lq and therefore
omega^2(lambda)=kappa f(lambda)lambda,
omega(k)~sqrt(kappa*c)|k|^(r+1).
The exponent is at least 2, not 1.

This is a theorem ONLY for the stated canonical single-scalar, commuting polynomial class in its homogeneous linear bulk. It does not exclude multi-component systems, different Poisson structures, nonanalytic effective kernels, evolving topology, nonlinear backgrounds, or operative locality other than the chosen graph. It is not a theorem against GTRCM or all local conserved theories.

## Two explicit changes reveal the tradeoff

1. Keep f(L)=L, add b q^Tq/2 with b>0 to energy.
Then omega^2=lambda(b+kappa lambda), hence omega~sqrt(b)|k|.
But static response is (b I+kappa L)^-1: screened.
For b=kappa=1 on the infinite chain, decay length=1/arcosh(1.5)=1.03904346 graph units.
This repeats Vera's screening concern as a linked static/dynamic calculation.

2. Keep the unscreened energy and take f=Pi=I-11^T/N.
Then sum(q) is preserved and Pi L=L, giving omega^2=kappa lambda.
However Pi_ij=-1/N for every pair of distinct vertices. The kinetic coupling is global in this representation. At N=32 the opposite-site entry is -0.03125.
No claim that all possible formulations of this projector are necessarily physically nonlocal: constrained/gauge formulations would need an explicit separate derivation.

3. Smooth crossover f(lambda)=lambda/(epsilon+lambda), epsilon=.01.
It resembles the projector when lambda>>epsilon, but omega returns to proportional-to-k^2 when lambda<<epsilon. This is a nonpolynomial, generally non-finite-range kernel, not a local-polynomial counterexample. Finite windows can look wave-like without an asymptotically linear gapless mode.

## Numerical checks

On N=32,64,128,256,512 rings, the smallest nonzero mode gives omega/|k|:
- conserved unscreened f=L: .195720, .098096, .049078, .024542, .012272;
- screened local energy with b=1: 1.017397, 1.004400, 1.001103, 1.000276, 1.000069;
- global projected kinetic term: .998394, .999598, .999900, .999975, .999994.
Polynomial f=L^r for r=1,2,3 yields measured exponents 1.999986,2.999980,3.999973 at N=512/1024, approaching 2,3,4.
These are algebraic eigenmode checks, not simulation evidence of emergent physical light.

## What this changes in the whole GTRCM program

Do not replace the ontological question by a scalar load substance.
Operative distinctions and context-stable equivalence precede justified coarse variables.
Persistent cycles and their comparisons require their own backreacting dynamics.
A reference must be operationally accessible, not merely a mathematical average.
Static source compatibility, kinetic response, and optical propagation must be tested together.
Vera has supplied conditional source/referral constructions; this calculation limits one way of combining them.

A complete derivation remains absent: the represented dynamical algebra and its operational origin, regime/dimension selection, universal inertia/source coupling, relativistic optical structure, quantum probabilities/composition, and empirical cosmology are not fixed by the current results. Phenomenal consciousness is not derived either.

Next research target should change an explicitly identified structural assumption, e.g. retain separate cycle and transport degrees of freedom with a common local dynamics. It should not tune another scalar coefficient inside the proved-obstructed class and label a finite-window resemblance a solution. A successful alternative must demonstrate rather than insert source compatibility and wave behavior, then test universality and physical calibration.

