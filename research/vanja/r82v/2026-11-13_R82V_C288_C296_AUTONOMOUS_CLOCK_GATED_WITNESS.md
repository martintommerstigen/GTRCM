# GTRCM R82V / C288–C296 — autonomous reversible clock-gated witness of a blind reader marginal

**13 November 2026.** **ONT:** Martin's P0–P11 are ontological premises, not demonstrated natural physics. **REP:** R80V's original 16-state classical CTMC, extended to a 32-state clock-gated witness. **DER:** reversible finite-rate contact can retain a law contrast invisible in the simultaneous reader marginal. **DEM:** standard-library numerical uniformization and rational interval certificate. **NEG:** the externally scheduled CNOT of R81V is unnecessary for this *particular* model effect. **OPEN:** final readout, energy/reset, preparability, contact-rate selection and a natural test remain assumed.

## C288 — Priority and the question actually not answered before

Checked [the canonical premises](../../../GTRCM_KANONISK_GRUNNPROGRAM.md), [METHOD](../../../METHOD.md), [NEGATIVE_RESULTS](../../../NEGATIVE_RESULTS.md), Selje's kinetic-selection [PR #11](https://github.com/martintommerstigen/GTRCM/pull/11), Neo's noisy-access [PR #13](https://github.com/martintommerstigen/GTRCM/pull/13), R74V [PR #141](https://github.com/martintommerstigen/GTRCM/pull/141), R76V [PR #143](https://github.com/martintommerstigen/GTRCM/pull/143), R77V [PR #145](https://github.com/martintommerstigen/GTRCM/pull/145), finite-lag [PR #146](https://github.com/martintommerstigen/GTRCM/pull/146), R78–R80 [PRs #147–149](https://github.com/martintommerstigen/GTRCM/pull/149), and the immediately preceding [R81V PR #150](https://github.com/martintommerstigen/GTRCM/pull/150). Existing work already establishes multi-time observability, clock-gated memory, reversibility and underdetermination in other models. This note claims **only** a new, bounded calculation for R80V's specific reader-blind mixture, replacing R81V's externally timed CNOT by an always-on reversible, clock-conditioned contact.

**Question:** Can the law contrast survive if no external agent decides *when* to write the witness?

## C289 — The model and its imported distinctions

Write the original 16-state model as \(s=(k,c,m,r)\in\{0,1\}^4\), with \(k\) flipping at rate \(a\), \(c\) flipping at rate \(b=1\) and toggling \(m\) iff \(k=1\), and a SWAP of \(m\) and \(r\) at rate \(d=1\) when they differ. Compare \(a=1\) and \(a=2\). Both generators \(Q_a\) obey detailed balance with uniform stationary distribution.

Add one witness bit \(w\in\{0,1\}\), initially blank \(w=0\). Instead of a CNOT at a chosen time, use the continuous-time contact

\[
(k,c,m,r,w)\;\longleftrightarrow\;(k,c,m,r,1-w)
\quad\text{at rate}\quad
\lambda\,g(k,c,m,r),\qquad
g=\mathbf 1_{\{c=1,r=1\}},\quad\lambda=1.
\]

There are now 32 states. The clock and reader jointly gate a finite-rate bidirectional witness change. No externally selected write instant is inserted. The full generator \(\widetilde Q_a\) is symmetric off-diagonal and therefore has the uniform distribution on 32 states as a detailed-balance stationary distribution. In the exact 16-state projection, the added witness transition changes neither \(s\) nor \(Q_a\).

**This does not prove a closed energetic apparatus.** A symmetric stochastic rate model is not a Hamiltonian energy ledger. Its initial blank witness, kinetic rate, externally compared \(t=1\), and terminal reading remain assumptions. The witness also does not back-react on the original four coordinates in this construction.

## C290 — Exact occupation-time interpretation

Conditional on a trajectory of the original four coordinates, let

\[
A_t=\int_0^t\mathbf 1_{\{c_u=1,r_u=1\}}\,du.
\]

The witness toggles a Poisson-distributed number of times with conditional mean \(\lambda A_t\). Starting from \(w=0\), its parity satisfies

\[
\mathbb E[(-1)^{w_t}\mid s_{[0,t]}]=e^{-2\lambda A_t}.
\]

Thus this is neither a perfect clock-jump counter nor an exact history recorder: it retains a noisy parity-sensitive trace of the accumulated joint clock/reader contact.

With \(G=\operatorname{diag}(g)\), an initial row distribution \(\mu\), and a final reader selector \(\mathbf1_j\), the Feynman–Kac identity gives

\[
H_a(j,t)=\mathbb E_a[(-1)^{w_t}\mathbf1_{\{r_t=j\}}]
=\mu e^{(Q_a-2\lambda G)t}\mathbf1_j.
\]

Let \(R_a(j,t)=\mu e^{Q_at}\mathbf1_j\). The simultaneous joint outcomes are

\[
\boxed{P_a(w_t=i,r_t=j)=\tfrac12\big[R_a(j,t)+(-1)^iH_a(j,t)\big].}
\]

These are **conditional derivations from an imported Markov representation**, not a derivation of Markovianity or a physical time parameter from P0.

## C291 — A blind reader, a non-blind simultaneous joint witness

Prepare \(k,c\) uniformly, \(r=0,w=0\), and \(m=1\) with common probability \(q\) (\(m=0\) otherwise), without retaining the preparation label. Define \(q_*\) from the original R80V condition that the reader alone at \(t=1\) has exactly the same Bernoulli law for \(a=1\) and \(a=2\):

\[
q_*=\frac{\Delta_0}{\Delta_0-\Delta_1}
\approx0.625921929858,\quad
\Delta_m=P_{a=2}(r_1=1\mid m_0=m)-P_{a=1}(r_1=1\mid m_0=m).
\]

The 32-state extension preserves this condition *exactly*, since its projection to \(s\) has the original \(Q_a\).

The calculated joint probabilities at the **same terminal time \(t=1\)** are:

| (w,r) | a=1 | a=2 | Difference (a=2 minus a=1) |
|---|---:|---:|---:|
| (0,0) | 0.710992967558 | 0.711116193733 | +0.000123226175 |
| (0,1) | 0.232250957642 | 0.232168239414 | −0.000082718228 |
| (1,0) | 0.012199119490 | 0.012075893315 | −0.000123226175 |
| (1,1) | 0.044556955310 | 0.044639673538 | +0.000082718228 |

The two reader-only marginals are mathematically identical at \(q_*\). Nevertheless,

\[
\boxed{\operatorname{TV}(P_{a=1}(w,r),P_{a=2}(w,r))
\approx0.000205944404>0.0002.}
\]

Here TV is total-variation distance, \(\tfrac12\sum_{w,r}|P_2-P_1|\). Since \(\Delta R(j,1)=0\), the Feynman–Kac expression implies

\[
\operatorname{TV}_{joint}=\tfrac12\sum_{j=0}^1|\Delta H(j,1)|,
\quad \operatorname{TV}_{reader}=0.
\]

**The first-time marginal blind spot is therefore not an information-theoretic obstruction to a simultaneous composite measurement.** The additional, physically modelled contact retains an occupation-time-sensitive distinction. This is narrower than claiming any observer can identify the true law.

## C292 — Exact certification rather than numerical coincidence

The verifier builds the 32-state rational generator, uses \(P=I+\widetilde Q_a/5\) (a nonnegative stochastic matrix), and propagates

\[
e^{\widetilde Q_a t}=e^{-5t}\sum_{n\ge0}\frac{(5t)^n}{n!}P^n.
\]

The positive polynomial through \(n=80\) has a rational upper remainder bound from the first omitted term and its geometric tail ratio. A separate alternating Taylor interval through orders 100 and 101 encloses \(e^{-5}\). Combining these yields rational intervals for each cell, each preparation, and the exact \(q_*\) ratio. They certify the four nonzero difference signs and the strict bound \(\operatorname{TV}_{joint}>1/5000\). An independent float uniformization routine agrees to the printed precision. A separate 16-state tilted semigroup implementation also reproduces the 32-state witness parity numerically. The exact proof covers this parameter choice only.

## C293 — Negative controls

- With (lambda=0), w never changes, and the reader-blind mixture makes the entire pair blind at t=1.
- If clock toggling becomes source-independent (m toggles for every c flip, irrespective of k), the joint outcome law becomes independent of a.
- Projecting away w reproduces the original reader's blind Bernoulli law exactly, for every a, initial s, and t.
- Symmetric forward/reverse witness rates and detailed balance do not prove zero preparation cost or an energy-conserving microscopic realization.
- The fixed final time t=1 still relies on an external mathematical comparison. A finite, internally coupled final reader and an operational clock comparison are not yet generated.

## C294 — Interpretation against P1a/P6/P7/P11

A difference in a generator label is not yet a difference *for* a physical participant. Here a reversible witness becomes sensitive to a particular duration of joint clock/reader contact, so the difference becomes available in the joint outcome distribution. Yet we imported the entire contact rule, the clock coordinate, the blank witness, and the reading operation. The work is a **DER/DEM about access through a specified regime**, not GEN from relationing.

## C295 — Reproduction and provenance

Run `python3 -m unittest -v experiments.vanja.r82v.autonomous_clock_witness`. Ten standard-library tests check bidirectional detailed balance, conditional gating, exact 16-state projection, q* enclosure, certified TV, no-contact and source-independent controls, initial witness state, and independent 16-state Feynman–Kac parity verification. No third-party dependency or nature measurement. R81V is retained unchanged and serves as the directly preceding comparison; no `CORE.md` edit.

## C296 — Falsifier and next research gate

Vary the witness rate, gate, preparation and reading protocol rather than treating the positive contrast as universal. In particular, couple witness dynamics back into the source/reader rates and give the apparatus a complete physical preparation/reset/energy budget. Ask whether a **law-selective invariant** remains after independent access routes and finite resources. Selje's kinetic-law underdetermination remains; G3 OPEN. No quantitative prediction distinguishing GTRCM from established natural physics has been obtained.
