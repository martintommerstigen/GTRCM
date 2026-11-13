# GTRCM R81V / C279–C287 — a reversible paired witness reveals a hidden law contrast

**13 November 2026.** **ONT:** Martin's P0–P11 remain premises, not established physics. **REP:** exactly the selected 16-state source/clock/register/SWAP-reader CTMC from R78–R80, plus an externally timed reversible classical witness. **DER:** one-time law-blind preparation can still produce different two-time joint outcomes. **DEM:** independent numerical propagation and exact rational interval certificates. **NEG:** one-time marginal equality is not process equality. **OPEN:** endogenous timing, witness preparation/reset, energy, final readout, natural contact-law selection. No nature data or GTRCM-GEN.

## C279. Historical priority and narrower question

Read the canonical P0–P11, METHOD, NEGATIVE_RESULTS, Selje's older kinetic law-selection no-go [PR #11](https://github.com/martintommerstigen/GTRCM/pull/11), R78V [PR #147](https://github.com/martintommerstigen/GTRCM/pull/147), R79V [PR #148](https://github.com/martintommerstigen/GTRCM/pull/148), R80V [PR #149](https://github.com/martintommerstigen/GTRCM/pull/149), and the separate finite-lag clock warning [PR #146](https://github.com/martintommerstigen/GTRCM/pull/146). Selje and others have priority for physical meters, finite memory, clock underdetermination and multi-time distinctions. R80V already established an unlabelled preparation mixture blind at t=1 and a nonzero final marginal at t=3; it did not construct a paired witness in this 16-state model.

**New bounded question:** With R80V's same blind mixture, can a reversible classical copy of the first reader bit retain more law information than a later reader bit alone? The general mathematics is standard Markov dynamics and reversible logic, not a claim of a new mathematical principle.

## C280. Same dynamics, one additional chosen contact

The 16 states are s=(k,c,m,r) in {0,1}^4. Source k flips at rate a; clock c flips at b=1 and toggles m iff k=1; when m differs from r they SWAP at rate d=1. Compare a=1 and a=2. Both generators obey detailed balance with uniform stationary distribution. Prepare k,c uniformly, r=0 and m=1 with common probability q, without retaining the preparation label.

At the externally selected t1=1, add an initially blank bit w=0 and apply the invertible classical CNOT

\[
(s,w)\mapsto(s,w\oplus r).
\]

Afterwards w is decoupled and retained; at t2=11/10 we mathematically read the pair (w,r). This copies a classical bit in a chosen basis, not an arbitrary quantum state. It preserves the original 16-state marginal, but the blank bit, precise timing, physical implementation, isolation and final readout are assumed. Reversibility does not imply zero thermodynamic cost.

## C281. Exact joint law

Let Q_a be the original row generator, μ_q the initial row distribution, Π_i the diagonal selector of r=i, and 1_j the column indicator of r=j. The paired outcome distribution is

\[
J_a(i,j;q,t_1,\tau)=
\mu_q e^{Q_at_1}\Pi_i e^{Q_a\tau}\mathbf 1_j.
\]

Π_i represents which classical trajectories wrote w=i through the CNOT; it is **not** an extra physical collapse. Summing j gives the first reader marginal; summing i gives the final reader marginal.

As established in R80V, the exact common mixture

\[
q_*=\frac{\Delta_0(1)}{\Delta_0(1)-\Delta_1(1)}
\approx0.625921929857945
\]

makes the entire first Bernoulli distribution identical for both laws, P(w=1)≈0.276807912951972.

## C282. Paired readout breaks the blind marginal

At lag τ=1/10, with the same q* for both laws:

| (w,r) | a=1 | a=2 | Δ=a2−a1 |
|---|---:|---:|---:|
| (0,0) | 0.692543146262 | 0.692719554552 | +0.000176408290 |
| (0,1) | 0.030648940786 | 0.030472532496 | −0.000176408290 |
| (1,0) | 0.020053885375 | 0.019767548387 | −0.000286336988 |
| (1,1) | 0.256754027577 | 0.257040364565 | +0.000286336988 |

Because the first marginal is exactly blind, the difference matrix must have the form

\[
\Delta J=\begin{pmatrix}x&-x\\-y&y\end{pmatrix},
\quad
x=0.000176408289766\ldots,\quad
y=0.000286336987893\ldots.
\]

Consequently,

\[
\operatorname{TV}_{pair}=x+y
=0.000462745277659\ldots,
\]

\[
\operatorname{TV}_{final}=|y-x|
=0.000109928698128\ldots.
\]

**The joint record has more than 4.2 times the final-bit total-variation contrast.** This is conditional on the chosen graph, rates, times and witness; not a universal factor. Forgetting w is a stochastic coarse-graining and cannot improve distinguishability.

## C283. Independent exact certificate

The test constructs P_a=I+Q_a/4 with exact rational entries and propagates nonnegative Poisson/uniformization polynomials over t1=1 and τ=1/10. Alternating Taylor remainders bound exp(−4) and exp(−22/5), while geometric bounds control both omitted Poisson tails. The same rational method proves Δ0(1)>0>Δ1(1) and encloses q* between exact rationals. All four paired Δ signs are then certified over that entire q interval, not merely sampled at a floating q. An additional exact inequality proves TV_pair > 4.2 TV_final. Decimals above are explanatory approximations.

## C284. Negative controls

- With τ=0, w=r at the end and the joint witness cannot distinguish the laws at the blind first-time mixture.
- With d=0, no reader transfer occurs and the witness has no source-rate information.
- With source-independent memory toggling, the reader-witness statistics no longer depend on a.
- Forgetting w removes the paired advantage.
- Uncontrolled timing, witness noise or additional backaction can change the result; these were not modelled.

## C285. Physical meaning and its limit

A distinction erased from a single marginal can remain physically representable in correlations between two records. This gives an explicit witness route for a case R80V had only proposed as a possible two-time comparison. Yet the CNOT is triggered at a stipulated time, w starts in a stipulated blank state, and final comparison is external. This is **not** an autonomous source–clock–memory–reader–witness system with complete energy/reset accounting.

## C286. Reproduction

Run: python3 -m unittest -v experiments.vanja.r81v.two_time_witness

Ten standard-library tests cover the CNOT bijection, R80V blind marginal, rational q enclosure, four certified joint signs, exact >4.2 advantage, probabilities, equal-time, disconnected-reader and source-independent controls. A dedicated workflow also runs inherited R80V and R79V regressions. CI verifies the code, not a nature experiment.

## C287. Foundational status

P1a/P6/P7/P11 require an actual consequence route, not just a mathematical difference in generator labels. This witness demonstrates one such route **inside imported classical stochastic physics**. It does not derive the generator, positive kinetic weights, a natural time reference, energy, Lorentz/Einstein structure, Hilbert/Born probabilities or the universe's chosen law from P0. Selje's general underdetermination and prior negative results remain intact. **G3 OPEN; CORE.md untouched.**

Next hard falsifier: replace the external trigger with an autonomous clock contact, model a genuinely coupled witness with energy and reset, and test whether the joint-information advantage survives. Ultimately an independently falsifiable GTRCM-specific quantitative prediction against natural data remains necessary.
