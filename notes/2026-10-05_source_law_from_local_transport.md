# 2026-10-05 — Source law from local transport, not Newton by insertion

Status: conditional DER bridge. Not `CORE`.

The first microfluctuation toy inserted

```text
-Delta q = kappa sigma
```

as a source law. That was useful for exposing the inverse-square structure, but it also risked importing the desired answer.

There is a cleaner route already latent in the GTRCM transport work.

## 1. Start on a relation graph

Let `B` be an oriented incidence operator from edge fluxes to node balances. Let `j` be an edge flux and `s` a local source/load.

Stationary local balance is

```text
B j = s.
```

Now impose only a local linear constitutive response:

```text
j = K B^T q,
```

where `K` is a positive local edge-response operator and sign conventions are absorbed into the orientation / definition of `q`.

Then

```text
B K B^T q = s.
```

Define

```text
L = B K B^T.
```

Therefore

```text
L q = s.
```

This is the graph Poisson equation. It is not a separate gravitational postulate. It follows conditionally from:

1. local balance;
2. local linear flux response;
3. stationarity.

What remains unproved is whether the relevant GTRCM continuation/dwell variable actually satisfies these assumptions and what physical source `s` is.

## 2. Continuum projection

If a regime coarse-grains to an approximately homogeneous, isotropic, normally diffusive continuum, the graph Laplacian has the familiar long-wavelength form

```text
L -> -kappa Delta_g.
```

Then

```text
-kappa Delta_g q = s.
```

For a compact conserved source of total strength `Q`, flux conservation through a shell gives

```text
shell area * radial flux = Q.
```

In ordinary effective spatial dimension `d`, shell area scales as

```text
r^(d-1),
```

so

```text
|grad q| ~ Q / r^(d-1).
```

Thus an inverse-square gradient is recovered when the human-accessible coarse-grained regime has ordinary dimension `d = 3`:

```text
|grad q| ~ Q / r^2.
```

The exponent is therefore a statement about the coarse-grained transport geometry, not about a primitive inverse-square force.

## 3. Important correction: spectral dimension alone is insufficient

Earlier GTRCM work used the heat trace

```text
P(t) = (1/N) Tr(exp(-t L)) ~ t^(-d_s/2)
```

to define spectral dimension `d_s`.

It is tempting to say:

```text
d_s = 3 -> inverse square.
```

That is too fast.

On anomalous/fractal transport structures one can have a volume-growth (Hausdorff-like) dimension `d_H` and a walk dimension `d_w` with

```text
d_s = 2 d_H / d_w.
```

The Green-function scaling depends on both geometry and transport. Under the usual heat-kernel scaling,

```text
G(r) ~ r^(d_w - d_H)
```

for the transient case, so the corresponding radial gradient scales approximately as

```text
|grad G| ~ r^(d_w - d_H - 1).
```

Only in the normal-diffusion case

```text
d_w = 2
```

with

```text
d_H = 3
```

do we recover

```text
G ~ 1/r,
|grad G| ~ 1/r^2.
```

Therefore a measured or simulated `d_s ~ 3` is not by itself enough. GTRCM must also establish the relevant volume growth and diffusion law in the human physical regime.

This is a useful tightening of the earlier dimension argument.

## 4. What has actually been reduced

The original inserted assumption was

```text
-Delta q = kappa sigma.
```

We can now factor it into distinct questions:

```text
local balance
    + local constitutive transport
    + stationary regime
        -> graph Poisson equation L q = s
```

then

```text
normal isotropic continuum projection
        -> -Delta_g q proportional to s
```

then separately

```text
what generated closure property acts as s ?
```

The last line is exactly where the mass/equivalence falsification matters. We must not simply set

```text
s = sigma
```

and then call `integral sigma` mass.

The source functional must be measured or derived.

## 5. New experimental target

For each microfluctuation-generated closure `C`, measure independently:

```text
I(C) = response coefficient to imposed acceleration / translation
S(C) = source strength inferred from deformation of surrounding continuation flux
```

Then test whether

```text
S(C) / I(C)
```

approaches a universal constant across closure size, shape, internal state and composition.

No equality is to be inserted in either measurement.

If universality appears only after coarse-graining, that would be especially interesting: equivalence could then be a regime-level fixed property rather than a microscopic identity.
