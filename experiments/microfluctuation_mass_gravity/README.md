# Microfluctuation → closure → mass / gravity bridge

Status: **REP/DER research sequence, not a GTRCM derivation of physical mass or gravity.**

The central candidate is:

> A local excess of mutually inherited relational constraint may under some dynamics appear both as resistance to reconfiguration and as source-strength for deformation of nearby continuations.

The important word is **may**. The first toy showed that such an equivalence structure is mathematically possible. The second test shows that it is **not automatic**.

## Experiment A — conditional shared-density construction

`model.py`

### Generated: persistent closure from microfluctuations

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

Default deterministic run (`12` seeds):

```text
mean M_R with noise           : 22.360183040
mean M_R after noise removed  : 17.729941773
mean persistence ratio        : 0.733486016
persistence ratio range       : [0.309892042, 1.119072371]
```

All twelve default seeds retain a non-zero finite-amplitude structure after the noise is removed.

This is evidence only for the chosen toy dynamics, not yet for a GEN claim from primitive relationing.

### Conditional inertial coefficient

Experiment A **assumes** a small coherent reconfiguration has additive quadratic cost per active relation:

```text
dA = (mu / 2) integral sigma |du|^2.
```

For a coherent displacement this gives

```text
m_I = mu M_R.
```

This is a conditional result, not a derivation of physical inertial mass.

### Conditional source field

The persisted amount is lifted into a compact spherically symmetric source in an explicitly assumed three-dimensional effective regime:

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

The inverse-square result is therefore a consistency check of the assumed 3-D Poisson structure, not an emergent discovery.

### Conditional equivalence structure

If a test closure couples relation-by-relation to `q`,

```text
F_rel = g M_test |grad q|
```

and its inertia is also assumed to be

```text
m_I = mu M_test,
```

then

```text
a = F_rel / m_I = (g / mu) |grad q|.
```

The test amount cancels. This proves only the following conditional statement:

> **If the same emergent quantity controls both inertia and universal coupling, weak-equivalence-like cancellation follows.**

It does **not** prove that the closure dynamics generates such a shared quantity.

## Experiment B — falsify `M_R = inertial mass`

`falsify_shared_density.py`

The second experiment keeps the same generated closure profiles but refuses to define inertia as proportional to `M_R`.

Give the scalar field a natural canonical kinetic completion:

```text
T = 1/2 integral (partial_t phi)^2 dx.
```

For collective translation

```text
phi(x,t) = Phi(x - X(t)),
```

we obtain

```text
T = 1/2 Xdot^2 integral |grad Phi|^2 dx,
```

so the directly induced translational inertial coefficient is

```text
M_trans = integral |grad Phi|^2.
```

That is not generally the same quantity as

```text
M_R = integral Phi^2.
```

Default run: 24 deterministic replicas, master seed `12345`; 23 retain persistent closures.

```text
corr(M_R, erasure barrier)       = 0.975534793517
corr(M_R, translational inertia) = 0.798912879798
corr(M_trans, active components) = 0.998649339134
```

A particularly clear pair:

```text
replica 5 : M_R = 30.294959865477, M_trans = 1.270057523526, components = 3
replica 10: M_R =  9.663383806580, M_trans = 1.255713867571, components = 3
```

The integrated relational amount differs by a factor of about `3.135`, while the translational inertial coefficients differ by only about `1.14%`.

In this completion, translational inertia is dominated by interfaces, not by the volume-like integrated relational density.

### Negative result

Therefore:

```text
mass = relational density
```

is **not** a DER result of the current microfluctuation closure model.

What survives is weaker and more useful:

- `M_R` strongly predicts one specified **erasure/reconfiguration barrier**;
- persistence resistance and translational inertia are not the same notion;
- the first toy's equivalence cancellation depended on an explicit identification that the harder test does not recover automatically.

The result is also recorded in `NEGATIVE_RESULTS.md`.

## Dwell candidate

Experiment A used

```text
k = exp(q)
```

so higher `q` corresponds to larger local continuation multiplicity / processing load. The default run gives a center-to-far dwell-factor ratio of approximately `2.883`.

This remains only a candidate bridge to what a human measurement regime may project as gravitational clock-rate differences. No clock or metric time is primitive in the experiment.

## Current GEN problems

The important missing steps are now sharper:

1. derive a closure-generating dynamics from more primitive GTRCM relationing rather than choosing the cubic-quintic form;
2. determine what operational quantity really behaves as inertia in the relevant human physical regime;
3. derive the relevant effective dimensionality rather than inserting 3-D;
4. derive a source/transport law for deformation of neighboring continuations;
5. explain why the quantity controlling inertial response should also control universal coupling — if in fact it does;
6. derive the human-regime projection that yields measured redshift, lensing, perihelion shift and the tensor structure of GR;
7. require one parameter set and one dynamics to produce closure, inertial response and continuation deformation without independent tuning.

## Next falsifiable experiment

Use one dynamics and measure both sides rather than identify them by definition:

```text
microfluctuations
    -> persistent closure
    -> direct impulse/acceleration response
    -> direct deformation of another closure's continuation
```

Across independently generated closures, ask whether one emergent quantity predicts both effects.

If it does not, the present shared-source route to equivalence fails.

## Run

```bash
python3 experiments/microfluctuation_mass_gravity/model.py
python3 experiments/microfluctuation_mass_gravity/falsify_shared_density.py
```

Requires NumPy.
