# GTRCM Lean exercise 1 — recurrence and finite growth

Status: candidate formalization (DER within explicit arithmetic assumptions); not GEN or physical validation. A green CI run and review of printed dependencies are required before calling it machine-checked.

Scope: the algebraic step from boundary edge counts to growth, a finite-horizon induction, two elementary spectral-bound counterexamples. The Rayleigh inequality, graph-to-count correspondence, rational spectral certificate (square-root comparison) and continuum-limit interpretation are not formalized by these arithmetic lemmas. In particular the certificate theorem checks only the integer arithmetic, not the graph spectrum.

Run with Lean 4.19.0: `lean -DwarningAsError=true formal/lean/Recurrence.lean`. No Mathlib dependency. `#print axioms` reports the dependencies of each result. The CI workflow runs on a free standard public runner and only for changes to this research branch. No changes to canon or main.

Next: independently formalize boundary counting for simple finite graphs, then Rayleigh's inequality in Mathlib. Avoid assuming an unlimited growth horizon on finite graphs.
