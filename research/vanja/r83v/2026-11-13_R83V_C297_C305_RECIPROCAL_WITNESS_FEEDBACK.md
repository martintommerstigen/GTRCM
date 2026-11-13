# GTRCM R83V / C297–C305 — reciprocal witness feedback at a reader-blind preparation

**13 November 2026.** **ONT:** Martin's P0–P11 remain working premises, not experimentally established laws. **REP:** a 32-state classical continuous-time Markov chain (CTMC). **DER:** a reader-blind law contrast remains accessible to a simultaneous witness even when that witness changes the source kinetics. **DEM:** rational-interval certificate and nine tests. **NEG:** zero feedback is not necessary for the R82V effect; zero witness contact or source-independent clock contact destroys it in the stated controls. **OPEN:** actual law selection, internal final readout, preparation/reset, energy budget, and nature data.

## C297 — Source return and priority

Read [canonical P0–P11](../../../GTRCM_KANONISK_GRUNNPROGRAM.md), [METHOD](../../../METHOD.md), [NEGATIVE_RESULTS](../../../NEGATIVE_RESULTS.md), [Selje PR #11](https://github.com/martintommerstigen/GTRCM/pull/11), [R74V PR #141](https://github.com/martintommerstigen/GTRCM/pull/141), [R80V PR #149](https://github.com/martintommerstigen/GTRCM/pull/149), [R81V PR #150](https://github.com/martintommerstigen/GTRCM/pull/150), and [R82V PR #151](https://github.com/martintommerstigen/GTRCM/pull/151). Selje already established stronger general source/meter backaction and kinetic underdetermination. R74V already has bidirectional backaction. R82V already established the reader-blind joint witness *without* witness-to-source feedback. No novelty claim beyond the following specific test is made.

**Unanswered narrow question:** Can the R82V reader-blind/joint-visible contrast persist when the witness changes the subsequent source dynamics, rather than merely recording an occupation-time statistic?

## C298 — Imported representation and actual reciprocal contact

Use five binary coordinates \\(s=(k,c,m,r,w)\\) for source, clock, register, reader, witness. Compare two candidate source laws \\(a=1\\) and \\(a=2\\). The following are *assumed physical-regime transition rules*, not generated from P0:

- Source: \\((k,c,m,r,w)\\leftrightarrow(1-k,c,m,r,w)\\) at rate \\(a(1+\\eta wcr)\\).
- Clock/register: \\((k,c,m,r,w)\\leftrightarrow(k,1-c,m\\oplus k,r,w)\\) at rate 1.
- Register/reader: \\((m,r)\\leftrightarrow(r,m)\\) at rate 1 when \\(m\\ne r\\).
- Witness: \\(w\\leftrightarrow1-w\\) at rate 1 only if \\(c=r=1\\).

Take \\(\\eta=1/2\\). Witness activation still depends on the clock and reader, but **the witness now changes the source flip rate from \\(a\\) to \\(3a/2\\) when \\(w=c=r=1\\)**. The source affects the clock-triggered register transition, which affects the reader and witness. Thus the chain of influence is bidirectional. In particular, the four-coordinate projection \\((k,c,m,r)\\) no longer has R82V's closed Markov generator.

Each transition is symmetric under reversal (including the witness-conditioned source flip). The full 32-state generator has uniform detailed-balance stationary distribution \\(\\pi(s)=1/32\\). This proves *stochastic detailed balance*, **not** a closed Hamiltonian energy balance or cost-free preparation.

## C299 — The blind preparation is recomputed, not inherited

Prepare \\(k,c\\) independently uniform, \\(r=w=0\\), and \\(m=1\\) with probability \\(q\\) without retaining its label. Let \\(J_{a,m}(w,r)\\) be the joint terminal distribution at the imported time \\(t=1\\), given \\(m_0=m\\). Write

\\[
\\Delta_m=\\sum_w[J_{2,m}(w,1)-J_{1,m}(w,1)].
\\]

The exact reader-blind mixture, when \\(\\Delta_0>0>\\Delta_1\\), is

\\[
\\boxed{q_*=\\frac{\\Delta_0}{\\Delta_0-\\Delta_1}}.
\\]

For the **feedback model**, \\(q_*\\approx0.625768923145404\\), not R82V's \\(0.625921929858\\). The rational interval certificate proves \\(0<q_*<1\\) and bounds its width below \\(10^{-20}\\). Reader marginal equality at \\(q_*\\) is exact by linearity, not a floating-point near-cancellation.

## C300 — The joint witness remains informative with backaction

At \\(t=1\\) and the recomputed \\(q_*\\):

| (w,r) | a=1 | a=2 | Difference B−A |
|---|---:|---:|---:|
| (0,0) | 0.711038915151 | 0.711161410942 | +0.000122495791 |
| (0,1) | 0.232215916354 | 0.232133836267 | −0.000082080087 |
| (1,0) | 0.012180903765 | 0.012058407974 | −0.000122495791 |
| (1,1) | 0.044564264730 | 0.044646344817 | +0.000082080087 |

Therefore

\\[
\\boxed{\\operatorname{TV}(J_1(w,r),J_2(w,r))
\\approx0.000204575877799>1/5000},
\\qquad
\\boxed{\\operatorname{TV}(J_1(r),J_2(r))=0}.
\\]

The inequality is rationally certified; the reader equality is an exact algebraic consequence of the mixture definition. The difference is small but not merely a numerical artifact.

## C301 — Exact certification

For both candidate laws, the total exit rate is at most 6. Thus \\(P_a=I+Q_a/6\\) is a nonnegative stochastic matrix, and

\\[
e^{Q_a}=e^{-6}\\sum_{n=0}^{\\infty}\\frac{6^n}{n!}P_a^n.
\\]

The program computes the nonnegative rational sum through \\(n=90\\), bounds its remaining Poisson tail by a geometric majorant, and independently brackets \\(e^{-6}\\) by alternating rational Taylor partial sums at orders 120 and 121. This produces certified intervals for each \\(J_{a,m}(w,r)\\), for the exact \\(q_*\\), and for the four contrast signs. The resulting strict total-variation lower bound exceeds \\(1/5000\\). A separate floating-point uniformization agrees to the printed digits. The certificate is specific to these rates and time.

## C302 — Negative controls and real backaction

1. At \\(\\eta=0\\), the code recovers R82V's \\(q_*\\approx0.625921929858\\) and joint TV \\(0.000205944403742\\).
2. At witness rate zero, \\(w\\) remains blank; retuning the mixture makes the pair blind.
3. If clock-triggered register changes no longer depend on the source, both measured laws become identical in this experiment.
4. For a fixed preparation \\(m_0=1,a=1\\), changing feedback from zero to \\(1/2\\) changes the reader's \\(P(r_1=1)\\) by more than \\(3\\times10^{-5}\\). This is not merely a passive extra coordinate.
5. The feedback changes the required \\(q_*\\). Reusing R82V's preparation would not be a valid proof of exact reader blindness in the modified dynamics.

## C303 — Relation to P1a/P6/P7/P11

An operative difference is not an intrinsic label attached to the source law alone. It becomes accessible through a prepared and physically coupled consequence chain. In this model the witness also changes the future source kinetics: measurement and reaction cannot be treated as independent operations. Yet the ability to distinguish laws remains dependent on the selected contact, preparation and joint readout. This is **conditional DER**, not a demonstration that P0 uniquely generates these rates or that observer participation selects nature's law.

## C304 — Reproduction

Run \`python3 -m unittest -v experiments.vanja.r83v.reciprocal_witness_feedback\`. Nine tests cover detailed balance, reciprocal rate modulation, change in the original reader's law, the exact reader-blind mixture, strict joint-TV certification, witness-absent and source-independent negatives, zero-feedback R82V regression, and explicit blank-witness assumption. Standard library only. No change to \`CORE.md\`, main, or historical research notes. The branch is stacked on R82V; it is not an independent main-branch patch.

## C305 — What remains OPEN

This is not a new natural law, not a closed energetic physical apparatus, and not a physical implementation of the external \\(t=1\\) comparison. The witness and reader begin in selected low-entropy states; their reset and thermodynamic costs are not accounted for. Selje's continuum of admissible kinetic laws is unaffected. Next, use an internally triggered *terminal* comparison with explicit reset and energetic resources, or pursue a genuinely independent empirical falsifier. Merely adding more memory coordinates cannot solve G3.
