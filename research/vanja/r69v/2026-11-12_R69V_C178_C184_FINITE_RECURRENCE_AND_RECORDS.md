# Vanja–Ronja R69V / C178–C184 — finite observers do not generate one-way records by themselves

**2026-11-12 · ONT / REP / DER-known / NEG / DEM / OPEN; not GEN.** Stacked on [R68V / PR #134](https://github.com/martintommerstigen/GTRCM/pull/134), which integrates R66 and R67. This applies **known Poincaré recurrence, Liouville preservation and time reversal** to that seven-body model, not a newly discovered physical law. No natural measurement. CORE.md untouched.

## Source return: what was already answered?

- [Canonical P0–P11](https://github.com/martintommerstigen/GTRCM/blob/main/GTRCM_KANONISK_GRUNNPROGRAM.md): P1a does not require memory; P6 excludes a privileged outside observer; P7 treats history as presently effective consequence; P9 separates non-NEI from JA; P11 demands an operative difference. These are ontological premises, not derivations of Hamiltonian mechanics.
- [R67 / PR #133](https://github.com/martintommerstigen/GTRCM/pull/133): a separate four-body register can switch and recross; a dark mode prevents writing despite adequate energy.
- [R68V / PR #134](https://github.com/martintommerstigen/GTRCM/pull/134): source, mediator, actuator, sensor, pointer and reader are integrated into one autonomous conservative seven-body system. A/D aliases yield different **finite-window** crossing times and recrossings. This already disproves crossing = permanent memory for specific trajectories.
- [21 October relative-relata PR #5](https://github.com/martintommerstigen/GTRCM/pull/5): finite irreducible *stochastic* recurrence can destroy indefinitely viable closures. Different model and earlier recurrence-related work. Recurrence itself is not new.
- **New, narrower question:** Can an asymptotically one-way register switch occur for a **positive-measure ensemble** in the closed finite R68V Hamiltonian system? Finite-window simulations had not established that.

## C178 — hypotheses, not ontology

R68V assumes seven 1D positions and conjugate momenta, positive masses and spring constants, and a nonnegative quartic potential:

\[
H(x,p)=\sum_{i=1}^7\frac{p_i^2}{2m_i}
+\frac12\sum_{(i,j)}k_{ij}(x_i-x_j)^2
+\frac{\alpha}{4}\big((x_p-x_b)^2-a^2\big)^2.
\]

The connected spring edges are (x1,a), (x2,a), (x1,b), (x2,s), (s,b), (p,s), (l,b), (p,l). All have positive stiffness for A and D. Here b is the moving actuator and p the moving pointer. Translation invariance conserves total momentum. Fix the center-of-mass/total-momentum sector X_CM=0, P_total=0 as **symmetry reduction**, not as a physical wall. The relative phase space has 12 dimensions.

## C179 — finite-energy compactness

Choose the positive spanning tree (x1,a), (x2,a), (x1,b), (x2,s), (s,p), (b,l). For any two vertices i,j, let path(i,j) be the unique tree path. Weighted Cauchy–Schwarz gives

\[
|x_i-x_j|^2
\leq\left(\sum_{e\in\operatorname{path}(i,j)}k_e(\Delta x_e)^2\right)
\left(\sum_{e\in\operatorname{path}(i,j)}\frac1{k_e}\right)
\leq 2E\sum_{e\in\operatorname{path}(i,j)}\frac1{k_e}
\]

whenever H<=E, because all other spring terms, kinetic terms and the quartic term are nonnegative. Every momentum obeys |p_i|<=sqrt(2m_i E). With X_CM=0, bounded relative separations bound all positions. Thus the reduced energy sublevel K_E (H<=E, X_CM=0, P_total=0) is closed, bounded, compact and of finite reduced Liouville measure. The Hamiltonian flow is complete and preserves K_E.

The companion code checks the exact rational Cauchy bound, connected spanning tree and positive parameters for A and D. Disconnecting an unconstrained body destroys this compactness argument.

## C180 — an almost-everywhere no-go for permanent one-way switching

The reduced Hamiltonian flow preserves Liouville measure. Standard **Poincaré recurrence** applies on each finite-measure invariant K_E above the energy minimum: almost every phase point returns arbitrarily close to its initial state at arbitrarily late times.

Let r=x_p-x_b. Choose any open reduced preparation set U with H<E and r<-epsilon, epsilon>0. Such sets exist, for example near the negative-well equilibrium for E=4. Almost every point in U returns to U infinitely often. Therefore:

\[
\boxed{
\mu\{z\in U:\exists T\ \forall t>T,\ r(\Phi_t z)>0\}=0.
}
\]

An asymptotically permanent one-way sign switch is impossible for a **positive-Liouville-measure** ensemble under the stated finite closed-model assumptions. This is **not** a recurrence-time estimate, not a theorem about every individual trajectory, and not a ban on metastable records over finite observation windows. Measure-zero exceptional orbits are not excluded. The theorem is mathematical; no finite numerical test establishes infinite-time recurrence.

## C181 — equilibrium forward/backward flux pairing

For a stationary density f(H) even under momentum reversal, the dividing surface r=0 has crossing speed r_dot=p_p/m_p-p_b/m_b. The involution p->-p leaves H, r and Liouville measure unchanged but reverses r_dot. Thus the well-defined equilibrium flux integrals

\[
J_+=\int\delta(r)\max(\dot r,0)f(H)\,d\mu,\qquad
J_-=\int\delta(r)\max(-\dot r,0)f(H)\,d\mu
\]

are equal. Net registration direction needs an asymmetric preparation or an open/nonstationary description. R68V's source impulse is an asymmetric preparation, but its physical production remains imported. This says nothing about equal *conditional* non-equilibrium switching rates.

## C182 — reversible numerical control, distinct from recurrence

For the assumed conservative dynamics, (x(t),p(t)) implies (x(-t),-p(-t)). Velocity-Verlet forward evolution followed by reversing velocities and evolving for the same duration returns to the original positions and reversed initial velocities within numerical tolerance. Tests cover A and D, energy, momentum and the pointwise momentum-reversal pairing of crossing flux. These are implementation checks of symmetry, **not** proofs of recurrence or nature.

## C183 — negative controls

1. A disconnected participant has no bounded relative position at fixed energy. The finite-volume argument fails; this does not establish irreversibility.
2. A damping term or unmodelled bath makes the seven-body subsystem non-Hamiltonian. The theorem does not directly apply to that subsystem; energy and provenance must be accounted for in an extended description.
3. Infinite/thermodynamic limits can lose compact finite-dimensional phase space; the finite-system theorem cannot be silently transferred.
4. A prepared low-entropy state can support a long-lived **finite-time** metastable record. Recurrence gives no useful lifetime bound.
5. Adding more **finite conservative** bodies does not alone evade recurrence when the extended connected system remains confined at finite energy.

## C184 — GTRCM consequence and next physics gate

R68V made the reader physically participatory. R69V now establishes a **known-theorem no-go in that specific model**: making a finite conservative apparatus autonomous does not itself generate asymptotically one-way history. P7 remains compatible with present records that may later be erased; P1a never demanded permanence.

The next testable question is: **What independently justified physical mechanism produces long-lived records with quantified lifetime and full energy/provenance accounting?** Candidate effective descriptions include explicit finite baths, driven non-equilibrium systems and thermodynamic limits, but their laws remain imported until GTRCM generates and selects them. Merely adding a bath symbol does not prove entropy production or irreversibility.

**Reproduction:** python3 experiments/vanja/r69v/finite_recurrence.py — eight standard-library local tests of coercivity hypotheses, reversal/flux pairing, inherited energy gate and two negative controls. They do **not** test the infinite-time recurrence theorem itself. No natural measurements; no P0-to-Hamiltonian GEN; no gravity, Born or Lorentz derivation. G3 OPEN.
