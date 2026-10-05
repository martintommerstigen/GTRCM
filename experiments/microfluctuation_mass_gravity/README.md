# Microfluctuation → closure → inertia / source-field toy model

Status: **REP/DER experiment, not a GTRCM derivation of physical mass or gravity.**

This experiment tests one narrow candidate mechanism:

> A local excess of mutually inherited relational constraint may be the same underlying quantity that appears, in a human-accessible physical regime, both as resistance to reconfiguration and as source-strength for the deformation of nearby continuations.

The experiment is intentionally split into what is generated, what is assumed, and what follows conditionally.

## 1. Generated: persistent closure from microfluctuations

A scalar activity field `phi` evolves on a periodic 1-D lattice:

```text
dphi = [a phi + b phi^3 - c phi^5 + D Lap(phi)] dλ + η dW
```

with `a < 0`, `b > 0`, `c > 0`.

The zero state is locally stable, while the cubic-quintic term permits a finite-amplitude stable regime. Noise is applied during a nucleation phase and then removed entirely.

Define the local positive activity / constraint-density proxy

```text
sigma = phi^2
```

and the integrated relational amount

```text
M_R = sum(sigma).
```

The first question is simply whether noise can nucleate structures that remain after the stochastic forcing is removed.

Default deterministic run (`12` seeds):

```text
mean M_R with noise           : 22.360183040
mean M_R after noise removed  : 17.729941773
mean persistence ratio        : 0.733486016
persistence ratio range       : [0.309892042, 1.119072371]
```

All twelve default seeds retain a non-zero finite-amplitude structure after the noise is removed.

This is evidence only for the toy dynamics, not yet for a GEN claim from primitive relationing.

## 2. Conditional DER: an inertial coefficient

Assume a small coherent reconfiguration has additive quadratic cost per active relation:

```text
dA = (mu / 2) integral sigma |du|^2.
```

For a coherent displacement this gives

```text
m_I = mu M_R.
```

This is not a derivation of physical inertial mass. It is a conditional result: **if** reconfiguration cost is additive in the same relational density, its inertial coefficient is proportional to `M_R`.

## 3. Conditional DER: source field and inverse-square exterior bias

To test the second role of the same `M_R`, the persisted amount is lifted into a compact spherically symmetric source in an explicitly assumed three-dimensional effective regime.

Assume

```text
-Delta q = kappa sigma.
```

For a compact source in 3-D, outside the source:

```text
|grad q| = kappa M_R / (4 pi r^2).
```

The numerical radial integration gives:

```text
integrated 3-D source amount  : 17.729941767
r^2 |grad q| relative std r>5 : 1.246208767e-06
```

So, under the explicit Poisson + 3-D assumptions, the exterior continuation-bias proxy is inverse-square to numerical precision.

## 4. Conditional DER: equivalence structure

Assume a test closure couples to `q` relation-by-relation:

```text
F_rel = g M_test |grad q|
```

while its reconfiguration inertia is

```text
m_I = mu M_test.
```

Then

```text
a = F_rel / m_I = (g / mu) |grad q|
```

and the test closure's own relational amount cancels.

The default check uses test amounts `0.5, 1, 2, 4`; all receive identical acceleration to machine precision.

This is the structural result of interest: **the same underlying relational amount can appear both as inertial resistance and as source/coupling strength, so equivalence does not need to be inserted as an independent equality.**

## 5. Dwell

With the representation

```text
k = exp(q)
```

higher `q` corresponds to larger local continuation multiplicity / processing load. The default run gives a center-to-far dwell-factor ratio of approximately `2.883`.

This is only a candidate bridge to what a human measurement regime may project as gravitational clock-rate differences. No clock or metric time is primitive in the experiment.

## What this experiment does **not** establish

The important open GEN steps remain:

1. derive a closure-generating dynamics from more primitive GTRCM relationing rather than choosing the cubic-quintic form;
2. derive the relevant effective dimensionality instead of inserting 3-D;
3. derive the source law `-Delta q = kappa sigma` rather than selecting it because it produces a local isotropic conserved flux structure;
4. derive universal relation-by-relation coupling to `q`;
5. derive the human-regime projection that yields measured inertial mass, gravitational mass, redshift, lensing and the tensor structure of GR;
6. test whether the same parameter set produces persistence, inertial response and continuation deformation without independent tuning.

## Falsification direction

The candidate weakens if any of the following occurs under progressively less hand-chosen models:

- persistent localized closures do not robustly emerge from microfluctuations;
- the quantity controlling resistance to reconfiguration differs from the quantity controlling deformation of neighboring continuations;
- universal test-closure response requires a separately inserted equivalence rule;
- the human-regime projection cannot reproduce known gravitational observations without ad hoc source-specific tuning.

## Run

```bash
python3 experiments/microfluctuation_mass_gravity/model.py
```

Requires NumPy.
