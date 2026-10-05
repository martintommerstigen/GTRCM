# 2026-10-05 — Equivalence requires structure, not density alone

Provenance: continuation of the microfluctuation / mass / gravity discussion between Martin and Nora Rolf. This note records a correction produced by the first falsification test. It is not `CORE`.

## The correction

The first toy made a tempting identification:

```text
integrated relational amount M_R
    -> inertial coefficient
    -> gravitational source/coupling
```

The resulting weak-equivalence-like cancellation was mathematically correct but conditional. The harder test shows that `M_R` does not generically determine translational inertia.

For a field closure with canonical kinetic term

```text
T = 1/2 integral (partial_t phi)^2 dx,
```

and collective translation

```text
phi(x,t) = Phi(x - X(t)),
```

we get

```text
partial_t phi = -Xdot grad Phi
```

and therefore

```text
T = 1/2 Xdot^2 integral |grad Phi|^2 dx.
```

Hence

```text
M_trans = integral |grad Phi|^2.
```

If source-strength is instead proportional to

```text
Q = integral |Phi|^2,
```

then universal free-fall requires `Q / M_trans` to be the same for all admissible closures. That is a nontrivial structural requirement.

## Scaling theorem for self-similar closures

Take a `d`-dimensional family

```text
Phi_l(x) = A f(x/l).
```

Then

```text
Q_l = integral |Phi_l|^2 d^d x
    = A^2 l^d C_0,
```

where

```text
C_0 = integral |f(y)|^2 d^d y.
```

But

```text
M_trans,l = integral |grad Phi_l|^2 d^d x
          = A^2 l^(d-2) C_1,
```

where

```text
C_1 = integral |grad f(y)|^2 d^d y.
```

Therefore

```text
Q_l / M_trans,l = l^2 (C_0 / C_1).
```

This is independent of dimension in its **scale dependence**: unless the closure family locks `l^2 C_0/C_1`, density-source and canonical translational inertia do not produce universal acceleration.

So one of the following must happen if this route is to reproduce the weak equivalence principle:

1. **scale / shape locking** — physically admissible closures occupy a family with universal `l^2 C_0/C_1`;
2. **different kinetic metric** — the emergent kinetic term is itself weighted by the same relational density, giving inertia proportional to `Q` for a deeper reason;
3. **different source functional** — gravitational source-strength is controlled by the same profile functional as inertia rather than by `integral |Phi|^2`;
4. **renormalized universality** — distinct microscopic functionals flow to the same low-energy coupling ratio;
5. the shared-source route is wrong.

The theory must derive one of these. It cannot choose one merely to recover equivalence.

## Numerical counterexample in the current toy

The default falsification run contains two generated closures with the same number of active components and almost the same canonical translational inertia:

```text
replica 5 : Q = 30.294959865477, M_trans = 1.270057523526
replica 10: Q =  9.663383806580, M_trans = 1.255713867571
```

Yet

```text
(Q / M_trans)_5  = 23.853218696249
(Q / M_trans)_10 =  7.695530053572
```

Their predicted accelerations under a force proportional to `Q_test` would differ by a factor of about

```text
3.09962.
```

An Eötvös-like normalized difference

```text
eta = 2 |a1-a2| / (a1+a2)
```

would be about

```text
1.0243,
```

which is enormous. Thus the present field completion decisively does **not** produce universal free fall.

This is useful failure: it identifies the exact missing structure.

## Relation to the earlier GTRCM archive

Older GTRCM material used formulations such as:

```text
mass emerges as resistance
mass is relational density
```

and coupled mass/gravity directly to named quantities such as coherence and intent. Those statements are now historical hypotheses, not inherited conclusions.

The current route is stricter:

```text
primitive relationing
    -> generated closure
    -> measured response functionals
    -> human-regime quantities
```

No physical noun is allowed to enter earlier merely because a similar word existed in an older version.

## Literature check

The problem is not peculiar to GTRCM. Emergent-gravity analogue work reports that recovering long-range gravitational behavior, low-energy Lorentz structure and equivalence-like coupling can require strong conditions on the underlying model. In a multi-component BEC model, Sindoni (2010) explicitly reports that a symmetry assumption helps generate a long-range potential and a weaker equivalence principle. This supports treating equivalence as a structural achievement rather than an automatic consequence of emergence.

Related references found during this check:

- Lorenzo Sindoni, **“Emergent gravitational dynamics from multi-BEC hydrodynamics?”**, *Physical Review D* 83, 024022 (2010): https://consensus.app/papers/emergent-gravitational-dynamics-from-multibec-sindoni/d95f04982ee05c0db07f24f85496c854/
- S. Liberati, **“Analogue gravity models of emergent gravity: lessons and pitfalls”**, *Journal of Physics: Conference Series* 880 (2017): https://consensus.app/papers/analogue-gravity-models-of-emergent-gravity-lessons-and-liberati/1677265b913451779d07b7fe8bd34382/
- Ricardo Gallego Torrom'e, J. M. Isidro, P. Córdoba, **“On the Emergent Origin of the Inertial Mass”**, *Foundations of Physics* 53 (2022): https://consensus.app/papers/on-the-emergent-origin-of-the-inertial-mass-torrome-isidro/173bfe9615625bf4acaac94833a40eaa/
- Ricardo Gallego Torrom'e, **“On the emergence of gravity in a framework of emergent quantum mechanics”** (2024): https://consensus.app/papers/on-the-emergence-of-gravity-in-a-framework-of-emergent-torrome/3e359050c6ca524ea4273e013e366ee2/

The overlap is methodological, not an identification of GTRCM with any of these programs.

## New target

The next model should not ask, “Can we make `m_i = m_g`?”

It should ask:

> What property of generated closures makes the ratio between response to imposed acceleration and coupling to continuation deformation become universal without defining it to be universal?

Candidate mechanisms to test first: scale-locking, a common kinetic/source metric, and symmetry-protected low-energy universality.
