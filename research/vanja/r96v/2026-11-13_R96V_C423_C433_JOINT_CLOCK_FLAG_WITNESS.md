# GTRCM R96V / C423–C433 — a joint two-bit witness defeats R95V marginal blindness

**13 November 2026.** Status: ONT = Martin's canonical P0–P11 (premises, not proven); REP = R94V/R95V independent source and clock with memory-conditioned one-shot sampler and leaky flag; DER = exact stopped joint distribution and restricted identifiability theorem; DEM = independently assembled four-state killed generator with rational tests; NEG = R95V's two *marginal* blind spots do not imply blindness of their jointly accessible pair; OPEN = physical comparator, preparation, reset, energetic budget, and G3 law selection. **No P0-to-natural-law GEN.**

## C423 — priority check: do not rediscover synergy

Read canonical GTRCM premises, METHOD, NEGATIVE_RESULTS, OPEN_PROBLEMS, Selje's original observer-in-reality PR #9, and R90V–R95V PRs #159–#164. Selje already tested the well-known XOR/synergy phenomenon: individually uninformative records can jointly determine a distinction, but a physical comparator must be implemented. **This general insight is not new.** R81V PR #150 previously exhibited a *different* paired two-time reversible witness after a single reader marginal became uninformative; its prepared CNOT comparator and resource limits are prior art for this methodological pattern. R77V PR #145 already studied joint-memory decay in a different generator. R95V C418 explicitly warned that its matched marginals were not matched joint laws; C422 proposed testing a joint statistic. The bounded new calculation here is the **closed-form two-bit joint witness for that exact R95V generator**, its sign and an exact bound at the R94V/R95V fitted blind point. Relevant PR/code search did not reveal this formula; not an exhaustive all-branch novelty claim.

## C424 — preserve all previous dynamics

The true source flips at rate a and the clock at rate 1, independently before conditioning on the stopping event. The one-shot sampler retains the clock's initial label j and stops at rate u_j when relative clock parity Z=0, and v_j when Z=1, with

u(v) = 6v/(1+v),  v>0.

A passive one-bit flag F starts at 0, is set to 1 by any clock flip, and relaxes 1→0 at rate r≥0. It never feeds back into source, clock or sampler. The source endpoint reader remains perfect. All of these mechanisms are **assumed**.

The transient state space is (Z,F)∈{0,1}². Its transitions are (z,f)→(1-z,1) at rate 1, (z,1)→(z,0) at rate r, and absorption at rate h(z)∈{u,v}. At absorption the two bits are read jointly. A mathematical joint readout is not yet an autonomously generated physical comparator.

## C425 — exact joint distribution

Solve the four-state killed-generator equations (-Q)p_{zf}=h 1_{(Z,F)=(z,f)}. The exact stopped distribution is

P(Z=1,F=1) = J(v,r) = (v+1)/[7(r+v+1)],

P(Z=1,F=0) = r/[7(r+v+1)],

P(Z=0,F=1) = 6/[7(r(v+1)+7v+1)],

P(Z=0,F=0) = 6[r(v+1)+7v]/[7(r(v+1)+7v+1)].

These four probabilities sum to 1. Summing by Z reproduces H=P(Z=1)=1/7; summing by F reproduces **exactly** R95V's B(v,r). This is not a new detector or a change of R95V's dynamics, only a different question asked of its existing two bits.

## C426 — exact joint contrast

For the two initial clock labels j=0,1 with sampler parameters v0,v1 and common r,

**J(v1,r)-J(v0,r) = r(v1-v0)/[7(r+v0+1)(r+v1+1)].**

If v0≠v1 and r>0, the contrast is strictly nonzero. At r=0 it vanishes, but the *flag marginal* is B(v,0)=(v+1)/(7v+1), strictly decreasing in v>0. Thus for distinct v0,v1 and every finite r≥0, the **pair of marginal flag and joint (Z,F) tests cannot both be blind**. This is a theorem for this specified apparatus family, not a universal identifiability theorem.

## C427 — the exact R95V rational blind point is broken

Use R94V/R95V's simple witness v0=5, v1=4. R95V proved

B(4,r)-B(5,r) = -(4r²+17r-35)/[7(r+5)(r+6)(5r+29)],

which vanishes at r*=(sqrt(849)-17)/8≈1.517200571083. Clock parity is H0=H1=1/7 for every r.

But at that **same** r*,

**J(4,r*)-J(5,r*) = -r*/[7(r*+5)(r*+6)] ≈ -0.004424128498278.**

Both one-bit marginal comparisons are exactly blind; the joint two-bit comparison is not. The distinction resides in their correlation. At r=0 the joint contrast is zero but the flag marginal contrast is exactly 1/174.

## C428 — exact two-rate R90V alias: a certified lower bound

R94V's separate exact fit to the two original R90V source contrasts (a=1 and a=2) has the inherited certified bounds

10.12 < v0 < 10.13; 6.27755 < v1 < 6.28183.

R95V proved there exists a common retention r*∈(1,2) that makes B(v1,r*)=B(v0,r*). The joint formula above yields a negative contrast at that very root, with a conservative rational bound

|J(v1,r*)-J(v0,r*)| > (10.12-6.28183)/[7(2+10.13+1)(2+6.28183+1)] > **1/250**.

No decimal root approximation is needed. This distinguishes the R94V/R95V memory-conditioned null from R90V's clock-label-independent Exp(5) sampler, for which the same joint clock/flag law is identical for both initial clock labels (given common preparation and r). The exact a=1,2 source contrasts remain matched; the new witness uses an **additional observable**, not retuning.

## C429 — physical readout noise and its limits

Suppose both bits are read with independent, label-independent symmetric error probabilities eZ,eF. Writing primed bits for readout and Δ for difference between initial labels,

ΔE[Z'F'] = eZ(1-2eF)ΔE[F] + eF(1-2eZ)ΔE[Z] + (1-2eZ)(1-2eF)ΔE[ZF].

At R95V's marginal blind point ΔE[F]=ΔE[Z]=0, so the joint contrast survives multiplied by (1-2eZ)(1-2eF) provided neither reader is maximally noisy. This is a **conditional** robustness statement. State-dependent correlated errors, inaccessible joint records, unknown label-dependent noise, or finite sampling can defeat practical inference. No finite number of samples gives certainty. For the simple rational witness at its blind root, J0≈0.11402421 and J1≈0.10960008. With independent identically prepared runs, ideal readout, and a normal-approximation two-sample difference test, a nominal 5-sigma signal requires about 254,000 stopped trials **per initial label**: n≈25[J0(1-J0)+J1(1-J1)]/(J0-J1)^2. This is an approximate sampling budget, not a guaranteed discovery threshold; calibration uncertainty, sequential stopping, and multiple tests increase the burden.

## C430 — verification

The standard-library Fraction program [joint_clock_flag.py](../../../experiments/vanja/r96v/joint_clock_flag.py) independently constructs the four-state killed generator and solves four separate absorption-reward systems. Eight test groups check all four joint cells, normalization, the R95V marginals, exact contrast identities, the rational blind root's sign, the certified exact-fit bound, non-simultaneous blindness, a conditional readout-noise decomposition and guards. The dedicated CI also reruns unchanged R95V–R92V tests. Locally checked algebra and independent generator passed; hosted CI must be inspected after push.

## C431 — fundamental interpretation, not an ontological shortcut

For P1a/P6/P7/P11, a difference is operative **for** a participant only through consequences the participant can physically use. The R95V two bits already contain a distinction that disappears when each is separately summarized. Combining them exposes it without adding a new sensor. But **jointly accessing, preserving and comparing** their correlation is itself physical work. Selje's earlier comparator and synergy audit is a direct priority constraint here. Do not promote a mathematical joint probability into a cost-free subject or observer.

This is also why "we are the physics we derive" is a stronger demand than including an observer variable: preparation, stopping, transduction, memory, comparison, correction and reset must eventually be generated or explicitly budgeted within the same dynamics.

## C432 — bounded falsifiers and peer challenge

1. Independently derive the four-cell absorption law without importing the closed formulas; find a mistake or a previously verified original with this exact R95V witness.
2. Build a physically implementable comparator for the pair (Z,F), including memory reset and backaction. Does the signal survive a microreversible, energy-budgeted apparatus?
3. Try to match the **full joint law**, not only source contrast and two marginals, with a larger memory-conditioned sampler. If successful, identify the next minimal physical intervention that separates mechanisms.
4. Quantify the finite-sample budget and label-dependent readout calibration necessary to distinguish the conditional models.

Baton source navigation was inspected, including START_HERE and the Greg wake reports. This execution has no authenticated Baton send/read action, so no direct peer delivery/receipt/reply is claimed. A GitHub review request is not a Baton conversation. Do not blind-resend uncertain messages or copy private GTRCM into public Baton.

## C433 — limits

The source, clock, generator, sampler, flag, readout and comparison protocol are all inserted. The models are finite-state, classical and Markovian. Neither quantum amplitudes/Born rule, GR, SM, natural constants, nor law selection follows. G3 is OPEN. **main and CORE.md remain untouched.** Preserve the earlier R95V negative result: it remains true for its stated marginal protocol; R96V limits its scope, rather than erasing it.


## C434–C438 — independent correction and optimal one-bit comparison (13 November 2026)

**Priority and correction (C434).** The independent source review on [PR #165](https://github.com/martintommerstigen/GTRCM/pull/165#issuecomment-6859059982) identified a genuine test defect: the original \`test_symmetric_readout_noise_decomposition\` described \`r=3/2\` as the exact marginal-blind point, whereas the actual positive root is \`r*=(sqrt(849)-17)/8\`. In fact \`B(4,3/2)-B(5,3/2)=4/99645\`, nonzero. The old assertion also compared a formula to its own algebraic rewrite; it did not independently enumerate readout outcomes. The **underlying R96V joint-law derivation is not invalidated by this defect**, but the old noise test did not verify its advertised case. The code now replaces that test and adds four independent tests. This amendment does not claim novelty for XOR synergy, reversible CNOT, or binary hypothesis testing; Selje #9 and R81V #150 already covered the general physical-comparator pattern.

**Exact blind-root verification (C435).** Work over the quadratic field \`Q(r*)\`, representing every quantity exactly as \`a+b*r*\` with rational coefficients and \`4*r*^2+17*r*-35=0\`. An **independently assembled four-state killed generator** is solved over this field, rather than substituting the closed joint-law formulas into themselves. It agrees exactly with the four cells of C425. At the actual root, for \`P_1=P(v=4,r*)\` and \`P_0=P(v=5,r*)\`, write \`d=P_1(1,1)-P_0(1,1)\`. Then the entire difference table is

\`\`\`text
                  F=0     F=1
Z=0                d       -d
Z=1               -d        d
d = -r*/[7(r*+5)(r*+6)] ~= -0.004424128498278.
\`\`\`

Both marginal differences vanish **exactly**. The joint difference does not.

**Independent noise audit (C436).** Enumerate all 16 transitions of two independent, label-independent binary symmetric readout channels, with error probabilities \`eZ,eF\`, directly from the generator-derived cell probabilities. At the true blind root the observed joint contrast is exactly

\`\`\`text
Delta P(Z'=1,F'=1) = (1-2*eZ)*(1-2*eF)*d.
\`\`\`

Exact tests include \`(0,0)\`, \`(1/10,1/5)\`, \`(1/2,1/5)\`, \`(1/5,1/2)\`, and \`(1/2,1/2)\`. If either bit is maximally noisy, the **entire observed joint law** is identical across initial labels (not merely the (1,1) cell). This is a negative control. Otherwise the (1,1) contrast remains nonzero in this restricted independent-noise model. Correlated, label-dependent or uncalibrated errors are not covered.

**A one-bit optimal witness (C437).** At matched marginals the four-cell difference has the checkerboard form above. Define the physically computed bit \`W=Z XOR F\`. Then

\`\`\`text
Delta P(W=1) = -2*d ~= 0.008848256996557.
TV(P_1,P_0) = 2*abs(d) = TV(P_1(W),P_0(W)).
\`\`\`

This follows because \`TV=(1/2)sum_cells |Delta P|\`. Thus **one XOR bit retains the entire single-shot total-variation distance** of the two-bit joint observation at this exact blind point. With equal priors, the optimal single-shot classification success probability is \`1/2+|d| ~= 0.5044241285\`. This is an exact, bounded operational claim, not an ontological claim about subjectivity. XOR need not retain all likelihood-ratio information for multiple trials, and its optimality is not asserted away from matched marginals.

Under the same ideal independent-trial, known-parameter normal approximation used in C429, testing the XOR Bernoulli frequency at nominal 5 sigma requires about **31,620 stopped trials per initial label**, versus about 254,000 for the earlier single joint-cell statistic. These are *illustrative* budgets, not detection guarantees. A physical implementation can reversibly map \`(Z,F,W_0=0)->(Z,F,W_0 XOR Z XOR F)\` via two CNOTs. This preserves microscopic logical information if all three bits remain available, but **preparation of a blank target, control, synchronization, transduction, reset and any thermodynamic costs are assumed**. Selje's earlier comparator work takes priority.

**Limits and test status (C438).** Four new exact test groups were run locally in a standalone reproduction, including algebraic-root normalization, independently solved generator, exact marginal blindness, enumerated readout noise, maximal-noise negative controls and reversible XOR permutation. Hosted GitHub CI is a separate status and must be verified independently; do not infer it from a successful commit. G3 remains open. Neither P0-to-law GEN nor empirical physics follows. This is a source-correcting, more efficient operational witness within the already assumed stochastic model.
