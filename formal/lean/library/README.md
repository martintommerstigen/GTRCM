# GTRCM Lean research library — 2026-12-01
Status: conditional mathematical research (REP/DER/DEM/NEG); not empirical validation, a canonical change, or a derivation of all physics. The earlier standalone Recurrence exercise remains untouched.
72 modules, 1146 named theorem declarations (including the original 12 Recurrence theorems), Lean 4.19.0 and Mathlib v4.19.0, manifest pinned. Theorem count is not physical evidence.
## Reproduce
From this directory with elan installed:
```sh
sha256sum -c SHA256SUMS
lake exe cache get
lake build
lake env lean -DwarningAsError=true AuditAll.lean
```
AuditAll.lean lists the 1146 named theorems. ALL_AXIOMS.log is the complete audit on Greg. Only propext, Classical.choice, Quot.sound or no axioms. All current source modules compile; failed intermediate versions under research are preserved evidence, not imported by the library.
The existing GitHub workflow checks the standalone Recurrence exercise; it is not a remote build of the full Mathlib library. Local whole-library checks and source digests are recorded here. No new paid runners or CI workflows requested.
## Research material
research/2026-12-01 contains reports, protocols, numerical checks, selected reproduced source programs, and archived attempts. The local corpus clone and bulk search indexes (including extracted corpus text) are deliberately not published; scan scripts depend on that separate corpus and cannot be run using this snapshot alone. Read foundational-reread/REPORT.md and whole-gap-audit/REPORT.md before interpreting the individual reports. No unqualified GEN, no new empirical tests; do not confuse an algebraic proof with natural-law selection. No changes to main, CORE, or canon.
The latest modules PhysicalTranslation, ReciprocalTranslation, HistoryGeneralization and ConsequenceLearning connect signed-contrast cancellation, accessible distinction, finite retention and two-action utility. Their physical representations and limitations are explicit in the respective reports.

RegenerativeAccess (follow-up): exact conditional-survival TV bounds and conditional failure budgets; see research/2026-12-01/regenerative-access/REPORT.md.

Follow-up through ScaleMemory: 76 additional named theorems, local contact renewal and transport, competing attempts, relative-rate path bounds, collective locking, spectral inertia, and exact additive multiscale projection memory. See corresponding dated reports. Earlier reports retain publication status at the time of writing.

MemoryInertia: exact harmonic-bath history integral and its positive Laplace transform from the same stable linear Hamiltonian as the spectral inertial response; 16 further theorems, 246 full-system checkpoints. Conditional result, not a general thermodynamic or gravitational law.

DissipationScale (2026-12-02): 18 further theorems on finite versus continuum oscillator response, controlled quadrature, opposite resolution limits, and divergent static inertial weight; see research/2026-12-02/dissipation-scale/REPORT.md.

InertialBudget (2026-12-02): 14 additional theorems, sharp spectral response bounds, uniform finite-inertia obstruction and exact positive spectral controls; see research/2026-12-02/inertial-budget/REPORT.md.

FiniteEnergy (2026-12-02): 13 additional theorems, exact finite-interval internal energy and velocity/acceleration budgets; autonomous same-S,W controls; see research/2026-12-02/finite-energy/REPORT.md.

ContactEnergy (2026-12-02): 23 additional theorems; exact contact-relative energy partition and dynamically dark common-frequency sector. Current full audit: 559 named theorems in 41 modules. See research/2026-12-02/contact-energy/REPORT.md.

AdaptiveContact (2026-12-02): 18 additional theorems; autonomous two-port energy balance, reconfigured coupling and exact history quadratures. Current full audit: 577 named theorems in 42 modules. See research/2026-12-02/adaptive-contact/REPORT.md.

RetainedContact (2026-12-02): 33 additional theorems; autonomous reconfigured contact, exact differential response, robust separation and finite-time retention bound from chain energy flux. Current full audit: 610 named theorems in 43 modules. See research/2026-12-02/retained-contact/REPORT.md.

RenewedProtection (2026-12-02): 19 additional theorems; split flux envelope, continuous interval certificates with endpoint errors, and renewable reserve limits. Current full audit: 629 named theorems in 44 modules. See research/2026-12-02/renewed-protection/REPORT.md.

CorrelationGeometry and StochasticScale (2026-12-02): 18+11 new named theorems, conditional Tsirelson geometry and exact/approximate stochastic scale closure. Full audit 658 named theorems, 46 modules; whole-gap update in stochastic-scale/REPORT.md.

MutualCalibration (2026-12-02): 15 additional named theorems, reciprocal mechanical response, calibration up to scale, energy and momentum of both participants. Full audit 673 named theorems, 47 modules. See research/2026-12-02/mutual-calibration/REPORT.md for the physical measurement correction.

PhysicalContrast (2026-12-02): 24 additional named theorems, reciprocal contact contrast transfer and cancellation, continuous compression trajectory and relative comparison. Full audit 697 named theorems, 48 modules. See research/2026-12-02/physical-contrast/REPORT.md.

ContrastIndividuation (2026-12-02): 26 additional named theorems; contrast profiles, absence versus identity, context provenance and unlabeled polarity. Full audit 723 named theorems, 49 modules. See research/2026-12-02/contrast-individuation/REPORT.md.

NegativeBoundary (2026-12-02): 22 additional named theorems, all axiom-free; negative-first criterion for admissible cuts, continuation invariance and formal cuts versus available witnesses. Full audit 745 named theorems, 50 modules. See research/2026-12-02/negative-boundary/REPORT.md.

NegativeSelection (2026-12-02): 15 additional named theorems, all axiom-free; symmetry constraints on relational continuations and the distinction between possible, necessary and available consequences. Full audit 760 named theorems, 51 modules. See research/2026-12-02/negative-selection/REPORT.md.

IndifferenceCalculus (2026-12-02): 23 additional named theorems, 19 axiom-free; greatest heterogeneous bisimulation, modal invariance, deterministic recovery and arbitrary-conjunction expressivity. Full audit 783 named theorems, 52 modules. See research/2026-12-02/indifference-calculus/REPORT.md.

ConsequenceExclusion (2026-12-02): 16 additional named theorems, all without axiom dependencies; sound joint exclusions, relational image/preimage duality, hidden constraints independent of readout. Full audit 799 named theorems, 53 modules. See research/2026-12-02/consequence-exclusion/REPORT.md.

ShearExclusion (2026-12-02): 12 additional named theorems; conditional isotropic-versus-elastic shear incompatibility, zero-strain alias and deformation/stress exclusion by energy budget. Full audit 811 named theorems, 54 modules. See research/2026-12-02/shear-exclusion/REPORT.md.

ContactScope (2026-12-02): 19 additional named theorems, 18 without axiom dependencies; exact contact-bound adjunction, coverage-dependent exclusion, mediation and local entry without first predecessor. Full audit 830 named theorems, 55 modules. See research/2026-12-02/contact-scope/REPORT.md.

JointExclusion (2026-12-02): 22 additional named theorems, 18 without axiom dependencies; greatest local support for heterogeneous constraints, joint exclusion, infinite branching obstruction to finite pruning. Full audit 852 named theorems, 56 modules. See research/2026-12-02/joint-exclusion/REPORT.md.

OriginOrder and RealizedHistory (2026-12-02): 30 additional named theorems; prerequisite vs coentry, conditional thin-wall threshold, actual-event-conditioned histories and preserved constraints. 882 named theorems across 58 modules; full 870-report audit plus 12-report incremental audit, whole library rebuilt. See the two research reports.

CosmicExclusion (2026-12-02): 15 additional named theorems; positive mixture log-convexity, interval exclusion, extra density and stiff ratio bounds, source-free contrast and two-cut ambiguity. 897 named theorems, 59 modules. Combined full and incremental audit verified, whole library rebuilt. See research/2026-12-02/cosmic-exclusion/REPORT.md.

PerturbationExclusion (2026-12-02): 18 additional named theorems; covariance determinant transport, calibrated shared background and perturbation exclusion, unbounded source alias when residual transfer vanishes. 915 named theorems, 60 modules. Combined audit and whole library rebuilt. See research/2026-12-02/perturbation-exclusion/REPORT.md.

ExchangeConstraint (2026-12-02): 15 additional named theorems; common exchange conservation, relative transfer, cumulative bounds, pressure obstruction. 930 named theorems, 61 modules. Combined audit and whole library rebuilt. See research/2026-12-02/exchange-constraint/REPORT.md.

AdaptiveExchange (2026-12-02): 13 additional named theorems; adaptive partition derivative, arbitrary differential gain despite bounded exchange, and unequal dilution response. 943 named theorems, 62 modules. Combined audit and whole library rebuilt. See research/2026-12-02/adaptive-exchange/REPORT.md.

GainCapacity (2026-12-02): 12 additional named theorems; passive joint gain-frequency bound, static alias and clamped finite-duration response budget. 955 named theorems, 63 modules. Combined audit and whole library rebuilt. See research/2026-12-02/gain-capacity/REPORT.md.

SituatedConstraint (2026-12-02): 18 additional named theorems (17 axiom-free); nonrectangular joint support, reciprocal logical conditioning, history-specific exclusions with full pairwise margins. 973 named theorems, 64 modules. Combined audit and whole library rebuilt. See research/2026-12-02/situated-constraint/REPORT.md for Martin's exact corrections and scope.

JointChange (2026-12-02): 17 additional named theorems (15 axiom-free); constraints on co-change, all finite separate trace support identical despite opposed joint constraints. 990 named theorems, 65 modules. Combined audit and whole library rebuilt. See research/2026-12-02/joint-change/REPORT.md.

ConstraintCochange (2026-12-02): 19 additional named theorems (17 without axiom dependencies); exact two-comparison criterion for distinguishing profile updates, all-depth separate trace alias with opposed joint two-step histories. 1009 named theorems, 66 modules; 990 prior full fresh audit plus 19 incremental, whole library built. See research/2026-12-02/constraint-cochange/REPORT.md.

OperativeMathematics (2026-12-02): 22 additional named theorems (21 without axiom dependencies); semantic identity versus operative composition, expression realization, closure and exact transport. 1031 named theorems, 67 modules; 1009 prior audit entries plus 22 incremental, whole library built. See research/2026-12-02/operative-mathematics/REPORT.md.

OperativeEquivalence (2026-12-02): 14 additional named theorems (13 without axiom dependencies); exact projected binary operation iff all finite expression supports agree, cross-regime relational matching and substitution obstruction. 1045 named theorems, 68 modules; 1031 prior audit entries plus 14 incremental, whole library built. See research/2026-12-02/operative-equivalence/REPORT.md.

SharedOperation (2026-12-02): 20 additional named theorems (13 without axiom dependencies); common condition threaded through expression evaluation, matched condition/output theorem, exact depletion criterion and feedback order obstruction. 1065 named theorems, 69 modules; 1045 prior audit entries plus 20 incremental, whole library built. See research/2026-12-02/shared-operation/REPORT.md.

RetainedOperation (2026-12-02): 27 additional named theorems (13 without axiom dependencies); whole-stack correspondence iff all finite words, context-relative transport, exact structural error and dormant-prefix formula. 1092 named theorems, 70 modules; 1065 prior audit entries plus 27 incremental, whole library built. See research/2026-12-02/retained-operation/REPORT.md.

MutualDrag (2026-12-02): 30 additional named theorems (standard Lean axioms only), reciprocal linear drag, exact flow and energy accounting, relative position and forced slip. 1122 named theorems, 71 modules; 1092 prior audit entries plus 30 incremental, whole library built. See research/2026-12-02/mutual-drag/REPORT.md.

DragTransfer (2026-12-02): 24 additional named theorems (standard Lean axioms only); reversible normalized transfer, fresh-channel norm budget, reused-channel return and history-sensitive inverse response. 1146 named theorems, 72 modules; 1122 prior audit entries plus 24 incremental, whole library built. See research/2026-12-02/drag-transfer/REPORT.md.
