# Source audit pass 7 — scale, infinity, causality and relativity

Date 2026-11-10. Eight original code bodies read. This pass emphasizes **direct reuse versus independent test**. Not executed.

## Confirmed same-model continuations

**DUP-MODEL-01: Eik R45 → R104**
- `experiments/eik/no_finest_scale_projective_dynamics.py` R45, blob `b65ed0ffefd112903ae9b7c817737ece219902d1`
- `experiments/eik/actualization_without_finest_scale.py` R104, blob `62d476499d874368dc313950542bb84db4b56a47`
- Same explicit system: `X_n=Z/2^n Z`, `F_n(x)=x+1 mod 2^n`, projection modulo `2^n`, commuting dynamics. R45: no final finite scale and recurrence aliasing. R104: deterministic actualization on inverse-limit-compatible present without minimal atom. **Same mathematical witness, new interpretive question; do not count as independent replication.**

**DUP-MODEL-02: Eik R78 → R80**
- `experiments/eik/phase_rate_not_mass_without_clock_normalization.py` R78, blob `dcf1a57d86931471ba98b5843f49f1458a90de6e`
- `experiments/eik/matter_metric_common_scale_degeneracy.py` R80, blob `06833457d364d704eb7ef197f1b7e879c9757f8b`
- Same `tau'=a tau, omega'=omega/a` and invariant `phi=omega tau`; R80 extends to many sectors and metric/matter co-normalization. **Direct algebraic reuse with a meaningful extension; not independent law selection.**

## Other newly read sources

| Cluster | File | Source result | Boundary |
|---|---|---|---|
| INFINITY | Kime R105 `infinite_consistency_compact_vs_noncompact.py` | Compact bi-infinite binary alternating constraints admit global solutions; noncompact natural-number conditions `m>n` are finitely satisfiable but jointly impossible | Mathematical compactness hypotheses; does not prove infinite physical universes |
| CAUSAL | Kime R100 `continuous_unbounded_levels_no_exact_cone.py` | Smooth bounded-rate heterogeneous infinite linear chain has factorially suppressed but nonzero influence at any positive time | Distinct from discrete-time finite-cone model Egil R74; no observed superluminal signalling |
| CAUSAL | Kime R102 `continuous_wave_vs_heat_causal_access.py` | Hyperbolic wave has exact finite cone; parabolic heat equation has nonzero tails for all t>0 | Both PDEs, metric and time imported; heat equation is not relativistic microcausal |
| GEOMETRY | Kime R72 `contact_geometry_homogeneous_dimension.py` | Heisenberg contact geometry has topological dimension 3 and homogeneous dimension Q=4 | Builds on assumed R71 contact flows; not derived 3+1 spacetime |
| RELATIVITY | Egil R10 `egil_r10_relativity_parameter.py` | Ignatowsky-type inertial-frame group allows kappa=0 and kappa>0; group axioms do not choose measured c | Inertial frames, isotropy, homogeneity, rods/clocks assumed |

## Repetition map extensions
- **Finite-scale underdetermination:** Eik R45/R104 + Eik R46 + Kime R84/R97. Distinguish exact same-model reuse (R45/R104) from new counterexamples (R46, R84, R97).
- **Clock/metric normalization:** Eik R78/R80 + Egil R29 + Knut R17. Same scaling symmetry versus independent rate-family underdetermination.
- **Propagation speed:** Egil R10 leaves kappa free; Kime R100 and R102 demonstrate different causal-access laws under different evolution classes. Cannot claim one GTRCM propagation cone from generic locality.
- **Dimension and Newton:** Kime R72 Q=4 contact geometry feeds Kime R80 Newton R^-1 failure. Same assumed Heisenberg geometry, different consequence.
- **Actual infinity:** Eik R45/R104 provide an infinite inverse-limit representation; Kime R105 shows finite satisfiability need not imply global realization without compactness. Both are mathematical, not empirical cosmology.

## Source blob identifiers
R45 `b65ed0ffefd112903ae9b7c817737ece219902d1`; R104 `62d476499d874368dc313950542bb84db4b56a47`; R105 `dadd749e29c965cec430c512cd43baa4cbc35218`; R100 `4428db0f47f5d52395a91e21585013bd5ec9f828`; R102 `93d7511c90362a9bbea26453bdd003d63cd835c4`; R72 `f79d388efbd1a3dfe1189004f1dc377be87ecb7d`; Eik R80 `06833457d364d704eb7ef197f1b7e879c9757f8b`; Egil R10 `83b640ad4f3fb0169f529ee94beb3490cfdd79ea`.

## Audit status
Eight original source bodies read, with two direct model-reuse relationships established by inspection. No tests executed, no full 278-branch tree scan, no exact global duplicate count. More than one file examining same question does not automatically equal independent confirmation.
