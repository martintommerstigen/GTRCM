# GTRCM: reversible trajectory extensions do not select physical laws (2026-10-24)

Status REP/DER/NEG/OPEN.

For any stationary stochastic process on a finite alphabet Y with a consistent two-sided path measure mu on X=Y^Z, define bilateral shift T(x)_n=x_(n+1) and observation h(x)=x_0. Then T is invertible, mu is T-invariant, and h(T^n x)=x_n has exactly the original process law. Therefore invertible measure-preserving fine representations can generate any stationary observed statistics, including time-symmetric iid noise and time-asymmetric circulating currents. The path measure mu already encodes the target law: this is a REPRESENTATION, not an ontological physical generator.

Checked examples (stationary Markov chains): iid coin entropy rate 1 bit/step, path entropy production 0; symmetric persistent chain with p_flip=.1 entropy rate .468995594 bit/step and entropy production 0; three-state circulating chain P_ii=.5, clockwise=.4, counterclockwise=.1 has entropy rate 1.360964047 bits/step, J=.1, path entropy production .3 ln(4)=.415888308 nats/step; directed deterministic three-cycle has zero Shannon entropy rate and formally infinite reverse-path divergence. All tested in local trajectory_extension_audit.py.

NEG: reversibility alone does not select physical laws or a time arrow. Positive Shannon entropy rate is not thermodynamic entropy production. Finite-state reversible exact quotient theorem remains valid in its finite scope, but this infinite trajectory construction shows no general reversible-selection theorem.

OPEN: obtain restrictions on mu without encoding the answer, derive physically relevant conservation, Lorentz symmetry, 3D geometry, universal gravitation, Bell-compatible quantum probabilities, interactions and constants. No claim of full physics.

Local detailed note: 2026-10-24_trajectory_extension_law_selection.md.