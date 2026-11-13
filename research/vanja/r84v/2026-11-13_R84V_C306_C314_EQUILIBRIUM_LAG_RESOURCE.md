# GTRCM R84V / C306–C314 — equilibrium snapshots, physical lag access, and preparation resources

**13 November 2026.** **ONT:** Martin's P0–P11 are working premises, not independently established physical laws. **REP:** the *unchanged* 32-state R83V classical CTMC, with a selected external time parameter. **DER-known:** detailed balance, stationarity, semigroup correlation functions and relative entropy monotonicity are established mathematics. **DER-specific:** fifth/seventh derivative access orders for R83V's two physical register coordinates. **DEM:** exact rational certificates and regression tests. **NEG:** a full equilibrium terminal snapshot cannot distinguish the two selected kinetic laws, even though a two-time observation can. **OPEN:** endogenous clock, physical recording and reset, energetic implementation, and actual law selection.

## C306 — Historical priority and question

Sources inspected before this work: [Martin's canonical P0–P11](../../../GTRCM_KANONISK_GRUNNPROGRAM.md), [METHOD](../../../METHOD.md), [NEGATIVE_RESULTS](../../../NEGATIVE_RESULTS.md), [OPEN_PROBLEMS](../../../OPEN_PROBLEMS.md), [Selje PR #11](https://github.com/martintommerstigen/GTRCM/pull/11), [R77V PR #145](https://github.com/martintommerstigen/GTRCM/pull/145), [R78V PR #147](https://github.com/martintommerstigen/GTRCM/pull/147), [R80V PR #149](https://github.com/martintommerstigen/GTRCM/pull/149), [R82V PR #151](https://github.com/martintommerstigen/GTRCM/pull/151) and [R83V PR #152](https://github.com/martintommerstigen/GTRCM/pull/152). Selje already proved general kinetic underdetermination despite detailed balance and physically coupled measurement. R77V already showed equilibrium two-time memory correlations in an earlier *different* eight-state model. R83V already established reader-blind joint terminal access with reciprocal feedback.

**New bounded question:** In R83V's *same* 32-state, feedback-coupled physical representation, what can an equilibrium observer identify from a single snapshot versus a retained two-time correlation? What preparation resource was silently required by R83V's nonstationary terminal contrast? This is a model-specific exact control and synthesis, **not** a newly discovered universal theorem.

## C307 — No change to R83V's laws

Use the R83V generator Q_a with s=(k,c,m,r,w), a in {1,2}, eta=1/2:
- k flip: a(1+eta*w*c*r);
- c flip with m -> m XOR k: rate 1;
- (m,r) swap when unequal: rate 1;
- w flip when c=r=1: rate 1.

The code imports the original R83V transitions, rather than copying or modifying them. All undirected rates are equal in both directions; the 32-state graph is connected by exhaustive finite reachability. Hence pi(s)=1/32 is the unique stationary distribution for **both** a=1 and a=2.

## C308 — Exact equilibrium terminal no-go

For every t>=0 and every single-time observable F of the full microstate,

```math
P_a(s_t=s | s_0 ~ pi) = pi(s) = 1/32
```

for both laws. Therefore even a *perfect full-microstate terminal readout* has total-variation distance zero between the two laws. This is not because the kinetic generators are identical: Q_1 != Q_2. It is a statement about this particular preparation and this particular single-time access channel.

This strengthens the discipline of R83V's conclusion: its terminal law contrast at t=1 requires the chosen **nonequilibrium** preparation. It cannot be presented as a consequence of equilibrium feedback alone. Stationarity does not imply equality of two-time trajectory distributions.

## C309 — Stationary two-time reader and witness

Let X_r(s)=r and X_w(s)=w. The stationary lag correlation for either coordinate is

```math
C_{X,a}(t) = E_pi[X(s_0) X(s_t)]
           = <X, exp(Q_a t) X>_pi.
```

No state bias is assumed: s_0 is uniform pi. A *pairing* between the two readings is assumed, and that pairing is a physical recording problem not solved by this model. The derivatives at t=0 are exactly

```math
C_{X,a}^{(n)}(0) = <X, Q_a^n X>_pi.
```

The exact rational finite-state computation gives:

- **Reader r:** C_{r,2}^{(n)}(0)=C_{r,1}^{(n)}(0) for n=0,1,2,3,4, but C_{r,2}^{(5)}(0)-C_{r,1}^{(5)}(0)=-17/32.
- **Witness w:** C_{w,2}^{(n)}(0)=C_{w,1}^{(n)}(0) for n=0,...,6, but C_{w,2}^{(7)}(0)-C_{w,1}^{(7)}(0)=-1/4.

Thus the local expansions are

```math
C_{r,2}(t)-C_{r,1}(t) = -(17/3840)t^5 + O(t^6),
C_{w,2}(t)-C_{w,1}(t) = -(1/20160)t^7 + O(t^8).
```

These orders are not postulated as universal contact-depth laws. They are specific consequences of the exact R83V transition graph and rates. The source-rate difference becomes available earlier through r's lag than through w's lag in this chosen representation.

## C310 — Certified finite-lag comparison

At the imported external lag t=1, direct uniformization of Q_a with L=6 yields:

| Stationary two-time probability | a=1 | a=2 | a=2 minus a=1 |
|---|---:|---:|---:|
| C_r(1) = P(r_0=1,r_1=1) | 0.380219982101471 | 0.379807931418425 | -0.000412050683047 |
| C_w(1) = P(w_0=1,w_1=1) | 0.430555509841262 | 0.430551990050098 | -0.000003519791164 |

These are joint probabilities, **not** conditional probabilities given X_0=1 (which are twice as large because pi(X_0=1)=1/2).

The reproduction code uses R83V's nonnegative rational Poisson polynomial through order 90, its geometric upper tail bound, and alternating rational bounds on exp(-6) through orders 120/121. For both r and w, the resulting intervals are disjoint and ordered C_{X,2}(1)<C_{X,1}(1). This is a finite-lag *exactly certified sign*, not a floating-point-only claim.

## C311 — Nonequilibrium preparation hidden in R83V's terminal contrast

R83V prepared k,c uniform, r=w=0, and m=1 with unlabelled probability q. Against the common equilibrium pi=1/32, the initial relative entropy is exactly

```math
D(mu_q || pi) = 3 ln 2 - h(q),
h(q)=-q ln q -(1-q) ln(1-q).
```

At R83V's calibrated q*=0.625768923145404 (printed approximation),

```math
D(mu_q* || pi) ~ 1.418272350831 nats
               = 2 ln 2 + 0.031977989711.
```

The two blank bits r=w=0 account for 2 ln 2; the biased m mixture adds ln 2 - h(q). These are **dimensionless relative entropy**, not joules. Under an **additional assumed** isothermal, equal-microstate-energy physical implementation with temperature T and reversible preparation control, the nonequilibrium free-energy increase is k_B T D(mu||pi); a real preparation must supply at least this much work in the ideal resource accounting, with further costs possible. The CTMC alone does not generate a bath, energy levels, barriers, temperature, reset apparatus or this physical control protocol.

For the selected q, standard-library uniformization gives D(p_a(1)||pi)~0.696745939274 (a=1) and ~0.688352460019 (a=2). At t=3: ~0.318329717693 and ~0.308151396345. Under the chosen detailed-balance bath interpretation, the decrease D(mu||pi)-D(p_a(t)||pi) is nonnegative total entropy production in units of k_B. Without that physical realization, it remains a mathematical Markov relative-entropy contraction. The numerical values are cross-checks, not separately rational-certified intervals.

## C312 — The important distinction

1. Equilibrium **one-time** readout: law-blind for every terminal microstate observable.
2. Equilibrium **two-time** readout: kinetically informative, provided a physical correlation record and comparison can be made.
3. Nonstationary **one-time** readout: can be informative, but depends on physical preparation resources, as in R83V.
4. No result here makes a mathematical pair of readings into an autonomous physical observer. The memory that retains the first reading, the clock that defines the lag, the comparator and its energetic cost remain OPEN.

This separates *being physically different*, *being available to a given contact*, and *the resource needed to preserve that availability*. It does not assert that an unobserved difference does not exist.

## C313 — Reproduction and negative controls

```bash
python3 -m unittest -v experiments.vanja.r84v.equilibrium_lag_resource
python3 experiments/vanja/r84v/equilibrium_lag_resource.py
```

Six tests cover: full-state stationary alias, connectedness, exact fifth and seventh derivative gates, rational finite-lag separation, and relative-entropy preparation/relaxation checks. R83V regression tests must also pass. No existing transition, previous result, or CORE.md is modified.

## C314 — Open physics

This is **REP / DER-known / DER-specific / DEM / NEG**, not GEN. It neither selects a=1 over a=2 nor derives a fundamental clock, a thermal reservoir, 3+1 Lorentz geometry, gravity, Born probabilities or nature's constants. Selje's original continuum of physically different admissible kinetic laws remains a stronger general negative result. The next useful step is not another passive bit: embed a genuine finite-resource two-time comparator into a closed energy-accounted physical model, or specify a pre-registered independent empirical falsifier for a GTRCM-specific prediction.

**Bevar pilene. CORE.md remains empty.**
