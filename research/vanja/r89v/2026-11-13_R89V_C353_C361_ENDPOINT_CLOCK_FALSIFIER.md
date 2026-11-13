# GTRCM R89V / C353–C361 — clock-conditioned endpoint falsifier of a detector-created count alias

**13 November 2026.** **ONT:** Martin's P0–P11 are research premises, not established natural laws. **REP:** two unchanged finite reversible CTMC generators from R83V and R88V. **DER:** an exact conditional two-endpoint discriminator, including a rational finite-time certificate. **NEG:** matching lower-order ideal counting statistics do not imply matching source/clock endpoint response; a detector-generated count alias need not survive a different access route. **OPEN:** physically implemented two-time reader, local clock comparison, preparation and reset, natural law selection G3. No GEN claim or natural measurements.

## C353 — source and prior-art gate

Read [canonical P0–P11](https://github.com/martintommerstigen/GTRCM/blob/main/GTRCM_KANONISK_GRUNNPROGRAM.md) (blob `4d8e511db61d50678c0d60746b4e9693470533fc`), [METHOD](https://github.com/martintommerstigen/GTRCM/blob/main/METHOD.md) (blob `29da9235e6a751fb870af16c79cb28e35efee7e1`), [NEGATIVE_RESULTS](https://github.com/martintommerstigen/GTRCM/blob/main/NEGATIVE_RESULTS.md), [Selje #11](https://github.com/martintommerstigen/GTRCM/pull/11), [R73V #140](https://github.com/martintommerstigen/GTRCM/pull/140), [R76V #143](https://github.com/martintommerstigen/GTRCM/pull/143), [R84V #153](https://github.com/martintommerstigen/GTRCM/pull/153), [R87V #156](https://github.com/martintommerstigen/GTRCM/pull/156), [R88V #157](https://github.com/martintommerstigen/GTRCM/pull/157). PR search for endpoint/clock and GitHub code search for clock-conditioned source flip did not reveal the identical R83/R88 comparison. **This does not establish global novelty or exhaustive historical coverage.**

R84V already showed two-time correlations can distinguish kinetic laws. R88V already showed that source overdispersion can distinguish its two models at short time. **The narrow new question** is whether the *same clock coordinate and source coordinate* in those two models permit a conditional two-endpoint falsifier requiring no ideal event count.

## C354 — keep both generators unchanged

R83V states `s=(k,c,m,r,w)`, 32 states, source flip intensity `a(1+wcr/2)`, clock map `(c,m)->(1-c,m XOR k)` at rate 1, SWAP and gated-witness transitions as in the original. R88V detector model states `s=(k,c,p_k,p_c)`, 16 states, source flip intensity `a(15+4p_c)/16`, clock map `(c,p_c)->(1-c,1-p_c)` at rate 1, independent parity noise rates 1 and 3/4. Both have unique uniform equilibrium. `a=1` or `a=2` is a *chosen* parameter, not a law derived from P0.

The two common coordinates `k,c` are represented bits, **not** fundamental substances or a generated universal clock. All other coordinates are averaged over their stationary distribution. We start in uniform equilibrium and condition on the **initial clock bit**, not on an imposed nonequilibrium preparation.

## C355 — one conditional endpoint statistic

Define

```math
F_c^{M}(T)=\Pr_M[k(T)\ne k(0)\mid c(0)=c],\qquad c\in\{0,1\}.
```

This uses a source-state comparison between two endpoints, together with the initial clock-state bit. It does **not** require the mathematically ideal full event counts `N_k,N_c` used in R85V–R88V. It still presupposes two readouts, a stored first reading, a clock-separated interval, and an externally specified `T`; none is generated as a physical apparatus here.

## C356 — exact first-order discriminator

For any CTMC in which only source transitions change `k`, the initial slope of `F_c(T)` is the conditional mean source hazard. Under the uniform distribution,

```math
\begin{aligned}
(F_0^{R83})'(0)&=a, &
(F_1^{R83})'(0)&=a(1+\tfrac12\Pr(w=r=1))=\frac{9a}{8},\\
(F_0^{R88})'(0)&=\frac{17a}{16}, &
(F_1^{R88})'(0)&=\frac{17a}{16}.
\end{aligned}
```

Hence

```math
\boxed{F_1^{R83}(T)-F_0^{R83}(T)=\frac{a}{8}T+O(T^2).}
```

The detector model has **zero** corresponding contrast for *all* times, not just at first order.

## C357 — why R88V's clock contrast vanishes exactly

In the R88V model, the involution `(k,c,p_k,p_c)->(k,1-c,p_k,p_c)` commutes with every transition and preserves the uniform stationary distribution. The endpoint event `k(T)!=k(0)` is unchanged by this involution. It exchanges the conditioning events `c(0)=0` and `c(0)=1`. Therefore

```math
\boxed{F_1^{R88}(T)=F_0^{R88}(T)\quad\text{for every }T\ge0.}
```

This does **not** say the detector has no backaction: its source hazard depends on the detector's *clock-parity register* `p_c`. In fact its initial source-flip slope conditional on `p_c(0)=0` is `15a/16`, and conditional on `p_c(0)=1` is `19a/16`, an exact `a/4` difference. Thus the apparent coupling migrates from `c` to `p_c` under the detector mechanism.

## C358 — finite-time rational certificate

At `T=1/10`, uniformize both original generators with common `L=6` (valid for `a=1,2`). Let `P=I+Q/6` and `z=LT=3/5`. For each initial clock value and each initial source value, compute the positive sum of the first 13 Poisson terms `S_12`. The remaining positive tail is bounded by

```math
\sum_{n=13}^{\infty}\frac{z^n}{n!}
\le\frac{z^{13}}{13!\,(1-z/14)}.
```

Enclose `e^{-z}` by consecutive rational alternating partial sums through degrees 20 and 21. Because all probabilities are nonnegative, `[e^-_\mathrm{lo}S_{12}, e^-_\mathrm{hi}S_{12}+\mathrm{tail}]` is a rigorous interval.

| a | R83V: F0(0.1) | R83V: F1(0.1) | R88V: both F0,F1(0.1) | certified R83V gap lower |
|---|---:|---:|---:|---:|
| 1 | 0.0910989388097 | 0.0999465796744 | 0.0956070335050 | > 0.0088476408644 |
| 2 | 0.165576997669 | 0.1794075413095 | 0.1727502024204 | > 0.0138305436404 |

All decimal entries are display approximations to exact rational intervals; the bounds have width < 2.2e-13. The exact R88V equality follows from symmetry, **not** numerical overlap.

## C359 — controls and what this falsifies

- Both generators have zero row and column sums, so uniform equilibrium is exact.
- If R83V's source feedback gate is switched off, both initial-clock conditional source hazards become `a`: the first-order contrast disappears.
- R88V's initial-clock symmetry survives its detector backaction; conditioning on `p_c` instead exposes that backaction.
- No new generator, rate fitting, or third-order count statistic was introduced to obtain this discriminator.

Thus R88V's detector-generated match to R87V through `T^4` in `K21` is **not** a match in this different observable. This does not prove that all detector models can be separated by the same observable; a more flexible detector could reproduce it.

## C360 — executable checks

`python3 -m unittest -v experiments.vanja.r89v.endpoint_clock_falsifier` runs six test groups: stationary generators, exact conditional slopes, all-time detector clock symmetry, detector-register backaction, source-feedback-off control, and finite-time rational certificates. The implementation imports the **unchanged** R88V original transition functions and reconstructs each generator directly. CI should also execute the inherited R88V and R87V tests. No physical data are involved.

## C361 — consequence for P1a, P6, P8 and P11

The same lower-order mathematical trace can arise through different causal organizations. A *new route of access* may separate them without more elaborate statistics. But access still depends on physically preparing, preserving, and comparing records. Here even the apparently simple endpoint event `k(T)!=k(0)` is an **external mathematical comparison**, not an internally generated observer.

**G3 OPEN.** No kinetic law, natural parameter, autonomous physical memory, energy/reset cost, local time interval, quantum dynamics or gravitation is generated from P0. The main improvement is an exact, independent, lower-resource falsifier of one specific measurement alias. **Bevar pilene; leave `CORE.md` and `main` unchanged.**
