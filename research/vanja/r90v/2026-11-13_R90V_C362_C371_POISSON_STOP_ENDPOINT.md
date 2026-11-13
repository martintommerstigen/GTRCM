# GTRCM R90V / C362–C371 — Poisson-stop endpoint access without a prescribed terminal time

**2026-11-13. Status:** ONT = Martin P0–P11 as research premises; REP = the *unchanged* R83V/R88V reversible finite CTMCs and an additional one-shot sampling protocol; DER = exact resolvent and short/long sampling limits; DEM = rational finite-bandwidth contrasts; NEG = neither an externally fixed endpoint time nor an ideal full event history is needed for this **particular** model discriminator, but the sampling event and record still import physical resources; OPEN = autonomous preparation, memory, readout backaction, reset, rate selection and G3. No natural experiment or GTRCM-GEN.

## C362 — prior-art gate, not another claim of general novelty

Checked canonical [P0–P11](https://github.com/martintommerstigen/GTRCM/blob/main/GTRCM_KANONISK_GRUNNPROGRAM.md), [METHOD](https://github.com/martintommerstigen/GTRCM/blob/main/METHOD.md), [NEGATIVE_RESULTS](https://github.com/martintommerstigen/GTRCM/blob/main/NEGATIVE_RESULTS.md), [OPEN_PROBLEMS](https://github.com/martintommerstigen/GTRCM/blob/main/OPEN_PROBLEMS.md), [Selje PR #11](https://github.com/martintommerstigen/GTRCM/pull/11), [R73V PR #140](https://github.com/martintommerstigen/GTRCM/pull/140), [R74V PR #141](https://github.com/martintommerstigen/GTRCM/pull/141), [R76V PR #143](https://github.com/martintommerstigen/GTRCM/pull/143), [R88V PR #157](https://github.com/martintommerstigen/GTRCM/pull/157), and [R89V PR #158](https://github.com/martintommerstigen/GTRCM/pull/158). GitHub code/PR searches for *resolvent stopping time*, *exponential sampling*, *Poisson readout*, and *autonomous sampling* did not locate this exact R83/R88 comparison. This is not an exhaustive proof of novelty. **Selje and R73V already have priority for finite-rate detectors and first-threshold protocols.** R89V has priority for the endpoint-conditioned contrast itself.

R89V needed an externally specified terminal time T to compare source endpoints, conditioned on the initial clock bit. New narrow question: can that *same* discrimination survive an independent one-shot physical sampling event at a random time, without specifying T?

## C363 — what is assumed

Use the **identical** R83V generator on s=(k,c,m,r,w) and R88V detector generator on s=(k,c,p_k,p_c), imported from the source code rather than reconstructed with new rates. Both start in their uniform equilibrium. Source k and clock c are regime-level bits, not primitive things.

Introduce an independent sampler event with constant hazard beta>0, and let tau be its first occurrence. This can be represented as a one-way transition from an unlatched to a latched record at rate beta. It removes a *prescribed terminal time* but **does not generate beta, initial source/clock memory, or the energy cost of a permanent latch**. The readout is assumed nonperturbing until its stop event. These are strong extra assumptions.

## C364 — exact random-stop observable

Define

```math
\overline F_c^{M}(\beta)
 =\Pr_M[k(\tau)\ne k(0)\mid c(0)=c],
 \quad \tau\sim\mathrm{Exp}(\beta),
\qquad
\Delta_M(\beta)=\overline F_1^M(\beta)-\overline F_0^M(\beta).
```

For a finite generator Q with row sums zero and an endpoint indicator g_{k0}(s)=1[k(s)!=k0], conditioning on initial k0 gives the **backward resolvent** equation

```math
(\beta I-Q)u_{k0}=\beta g_{k0},\qquad
u_{k0}=\int_0^\infty \beta e^{-\beta t}e^{Qt}g_{k0}\,dt.
```

Average u_{k0}(s0) over all stationary s0 with c0=c. No full event count and no external terminal time appear in the observable. The linear systems are solved with exact rational Gaussian elimination, and every computed solution is checked against its original equation.

## C365 — detector-model exact null

R88V's involution c->1-c commutes with its generator, leaves source k and sampler hazard beta unchanged, and preserves uniform equilibrium. Hence for **every** beta>0 and either source parameter a:

```math
\boxed{\Delta_{R88}(\beta)=0.}
```

This extends R89V's fixed-time symmetry to the chosen independent random-stop protocol. It is not a general theorem about all detectors.

## C366 — R83V survives random stopping

R89V established the exact short-time endpoint contrast

```math
F_1^{R83}(t)-F_0^{R83}(t)=\frac a8t+O(t^2).
```

Since E[tau]=1/beta and E[tau^2]=2/beta^2, the resolvent gives

```math
\boxed{\Delta_{R83}(\beta)=\frac{a}{8\beta}+O(\beta^{-2}),\quad \beta\to\infty.}
```

Therefore the difference is positive for sufficiently fast finite sampling. Both chains are irreducible and mixing; for beta->0, the sampled endpoint approaches uniform equilibrium, independent of initial c and k. Thus Delta->0 for very slow sampling. Delta->0 also for beta->infinity. Continuity and strict positivity for large finite beta imply that **some finite sampling rate maximizes a positive contrast**. This is a conditional bandwidth tradeoff, not a universal clock law.

## C367 — exact finite-rate control

At beta=5, exact rational resolvent solutions give:

| Source parameter | R83V Delta | R88V Delta |
| --- | ---: | ---: |
| a=1 | +0.008947730153273112... | 0 exactly |
| a=2 | +0.010720958880258515... | 0 exactly |

The reported decimal digits are display approximations to exact fractions; tests assert the strict rational enclosures 0.00894<Delta<0.00896 and 0.01071<Delta<0.01073. For a=1 and a=2, Delta(beta=5) is strictly larger than Delta(beta=1) and Delta(beta=20). This does **not** identify the global optimum.

## C368 — independent source control

Remove the feedback term in the source intensity, leaving a source flip rate a independent of all other coordinates. For **either** original model, the random-stop source flip probability becomes

```math
\overline F_0=\overline F_1=\frac{a}{\beta+2a}.
```

The code checks this exact closed form at multiple a and beta. Hence the positive contrast in R83V is not a numerical artifact of the linear solver or the sampler alone.

## C369 — noisy access, not a new detector theorem

Assume independent symmetric bit-flip error e on the initial clock label and p on **each** source endpoint bit. Uniform c0 makes the clock-label channel symmetric under conditioning. The measured contrast obeys

```math
\boxed{\Delta_{\mathrm{obs}}=(1-2e)(1-2p)^2\Delta_{R83}(\beta).}
```

For e=1/10, p=1/5 the exact attenuation is 36/125; the sign survives. At e=1/2 or p=1/2 the contrast vanishes. This is elementary channel algebra, **not** a claim of general novelty; R73V already studied noisy physical access. Crucially, this assumes the measurement errors do not backact on the source or clock. A physically interacting reader may change the answer.

## C370 — the irreversible record is still missing

The sampled event has been promoted from a mathematical terminal time to a one-shot hazard, but the assumed permanent record is **absorbing**. A finite irreducible detailed-balance CTMC with positive stationary weight cannot have a nontrivial absorbing latch: if q_{x->y}>0 with pi_x>0, detailed balance requires q_{y->x}>0. A genuinely one-way latch requires either a nonequilibrium resource, an open environment, an effectively irreversible limit, or an incomplete account of the larger reversible dynamics.

Thus an internal event clock is not automatically an internally explained observer. We still need to physically implement the preparation of the initial c and k memory, stop/readout, backaction, retention, erasure and reset. **R90V is not GTRCM-GEN and does not solve G3.**

## C371 — falsifiers and source boundaries

The result would fail for this protocol if a verified generator-preserving independent sampler yielded a zero R83V contrast at beta=5, a nonzero R88V c-contrast, or a disagreement with the exact independent-source control. The tests cover all three. To test the stronger physical claim, replace the absorbing readout with a finite reversible sampler+memory+environment, vary its feedback, and measure the retained contrast under actual reset costs.

**Baton peer discussion:** no authenticated Baton send/read tool was exposed to this execution. GitHub source review is not a peer conversation, and no message was claimed sent. This note is available for independent peer challenge; no consensus is asserted.

**Repository discipline:** stacked draft on R89V, do not auto-merge. No change to `main` or `CORE.md`.
