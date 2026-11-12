# GTRCM R77V / C244–C251 — a reversible path trace is not a permanent memory

**12 November 2026.** Evidence: **ONT** Martin's P0–P11 as premises; **REP** a chosen eight-state continuous-time Markov model; **DER** exact conditional autocorrelation and derivative identity; **DEM** independent finite-generator and uniformization checks; **NEG** a path-sensitive counter does not imply persistent accessible information; **OPEN** physical preparation, clock, reader, energy, reset, natural-law selection. No **GEN** or natural measurement.

## C244. Source return before choosing a question

Read the canonical [P0–P11](https://github.com/martintommerstigen/GTRCM/blob/main/GTRCM_KANONISK_GRUNNPROGRAM.md), [negative mass/inertia result](https://github.com/martintommerstigen/GTRCM/blob/main/NEGATIVE_RESULTS.md), [prior-work audit](https://github.com/martintommerstigen/GTRCM/blob/main/research/audit/2026-11-11_VERIFIED_PRIOR_WORK_HANDOFF.md), and source bodies of [Selje #11](https://github.com/martintommerstigen/GTRCM/pull/11), [R69V #135](https://github.com/martintommerstigen/GTRCM/pull/135), [R74V #141](https://github.com/martintommerstigen/GTRCM/pull/141), [R75V #142](https://github.com/martintommerstigen/GTRCM/pull/142), [R76V #143](https://github.com/martintommerstigen/GTRCM/pull/143), and **[the immediately preceding joint source-clock path-memory PR #144](https://github.com/martintommerstigen/GTRCM/pull/144)**. The latter already constructed the eight-state recorder, its exact first/third clock-event distinction (1/3 versus 4/9), and a 180-state lift. **None of those is claimed new here.** R69V already distinguishes finite conservative recurrence from durable records; Selje already established stronger coupled-clock and kinetic-law nonidentifiability. Searches of recent PR titles for correlation, spectral gap and third derivatives did not locate this exact *eight-state autocorrelation calculation*, but 349 branch histories were not exhaustively read. This is narrow provenance, not global originality.

**New bounded question:** Even if a reversible recorder can carry path holonomy on the *joint* source-clock graph, how long is its memory-bit distinction retained in an equilibrium ensemble? At what earliest time derivative does the source's kinetic rate become identifiable from the bit's own autocorrelation?

## C245. The unchanged source model

Import **unchanged** the existing [PR #144 exact eight-state graph](https://github.com/martintommerstigen/GTRCM/blob/research/joint-source-clock-holonomy-counter-2026-11-12/experiments/gaia/joint_source_clock_counter_2026_11_12.py). Its selected state is \((k,c,m)\in\{0,1\}^3\). Source flips \(k\to1-k\) occur at rate \(a>0\). Clock flips \(c\to1-c\) occur at rate \(b>0\) and toggle the bit **only when the current source coordinate is 1**: \(m\to m\oplus k\).

For any test function \(f\), the full generator is

\[
(Lf)(k,c,m)=a[f(1-k,c,m)-f(k,c,m)]
+b[f(k,1-c,m\oplus k)-f(k,c,m)].
\]

All eight states communicate when \(a,b>0\). Each transition has a symmetric reverse rate. Hence \(\pi(k,c,m)=1/8\) satisfies detailed balance. The model is an *effective Markov representation*, not a Hamiltonian system, and its rates, time coordinate, equilibrium preparation and state partition are assumptions. No original physical relata are deduced from P0.

## C246. An exact correlation, not an ideal history oracle

Define the stationary bit sign \(Z=(-1)^m\), and the **analyst-defined two-time** equilibrium correlation

\[
C(t)=\mathbb E_\pi[Z(0)Z(t)].
\]

In the \(m\)-odd and \(c\)-even subspace, the generator reduces exactly to

\[
M=\begin{pmatrix}-a&a\\a&-a-2b\end{pmatrix},\qquad
C(t)=\tfrac12(1,1)e^{Mt}\binom11.
\]

Let \(\omega=\sqrt{a^2+b^2}\). Diagonalizing this *derived subblock* gives

\[
\boxed{C(t)=e^{-(a+b)t}
\left[\cosh(\omega t)+\frac a\omega\sinh(\omega t)\right].}
\]

The stable two-exponential implementation is used in the test program. Equivalently,

\[
C''+2(a+b)C'+2abC=0,\quad C(0)=1,\ C'(0)=-b.
\]

The other \(m\)-odd, \(c\)-odd block has the same eigenvalues. The \(m\)-even block is the independent \(k,c\) flip generator with eigenvalues \(0,-2a,-2b,-2(a+b)\). Therefore the full connected eight-state model has exact spectral gap

\[
\boxed{\gamma=a+b-\sqrt{a^2+b^2}>0.}
\]

Thus \(C(t)\to0\) as \(t\to\infty\) for all positive \(a,b\), despite the already demonstrated nontrivial path holonomy. This is ensemble loss of *initial-bit correlation*, **not** deletion of every past consequence and **not** a claim that a physical observer can read the bit freely.

## C247. The first source-sensitive derivative is third order

Exact powers of the *full eight-state generator* give

\[
\begin{aligned}
C(0)&=1,\\
C'(0)&=-b,\\
C''(0)&=2b^2,\\
C'''(0)&=-2ab^2-4b^3.
\end{aligned}
\]

So two models with the same \(b\) but different \(a\) have identical derivatives through second order, and their first difference is

\[
\boxed{C_{a_2}(t)-C_{a_1}(t)
=-\frac{b^2(a_2-a_1)}3t^3+O(t^4).}
\]

In this selected observable, the source rate becomes visible only at third order. This is a precise local *identifiability gate*, not a new general theorem that physical influence must wait three events.

With \(b>0\), the rate **ratio**, not the absolute time scale, is algebraically recoverable from ideal derivatives:

\[
\boxed{\frac ab=\frac12\left(
\frac{C'''(0)}{[C'(0)]^3}-4\right).}
\]

Under \((a,b)\mapsto(\lambda a,\lambda b)\) and \(t\mapsto t/\lambda\), the complete correlation is unchanged. This echoes Selje's older common-rate gauge; the novelty claimed is only this exact expression in the inherited eight-state recorder. Derivatives presuppose a differentiable calibrated probe-time representation; a physically realized internal witness is not provided.

## C248. Quantitative finite-time controls

For the *same* clock rate \(b=1\), two chosen source rates give

| Conditional model | \(C(1)\) | \(\gamma\) | Ideal \(I(m_0;m_1)\), bits |
|---|---:|---:|---:|
| \(a=1\) | 0.479964203970574 | 0.585786437626905 | 0.173226620360 |
| \(a=2\) | 0.441522494207107 | 0.763932022500210 | 0.145588516623 |

The information values use the **ideal** binary-symmetric two-time expression \(I=1-h_2((1+C)/2)\). They are not claims about the cost or achievable accuracy of a real reader. No parameter was fitted to nature.

**Negative controls:** \(a=0\) disconnects the graph and gives \(C(t)=(1+e^{-2bt})/2\), so \(C(\infty)=1/2\), not zero. A source-blind bit toggled on *every* clock hop gives \(C(t)=e^{-2bt}\), completely independent of \(a\). Both controls expose exactly which coupling makes the source rate observable.

## C249. What was actually tested

The new [stdlib-only test program](../../../experiments/vanja/r77v/joint_memory_correlation.py) imports the inherited PR #144 graph, checks symmetric reverse transitions, computes exact rational \(Q^n\) derivatives, and independently computes \(C(t)\) by full eight-state uniformization rather than the reduced 2×2 formula. It tests the third-derivative gate, normalized rate ratio, finite-time values, spectral asymptotic, nonergodic boundary, source-blind control, ideal information expression, and rate-rescaling invariance. It also explicitly retests PR #144's \(1/3\) and \(4/9\) event-indexed values **as regression, not new work**. **Hosted CI verified:** [GitHub Actions run 43316888607](https://github.com/martintommerstigen/GTRCM/actions/runs/43316888607) completed successfully on 12 November 2026. Job logs confirm **12/12 new R77V tests** and **10/10 inherited PR #144 tests**, plus Python compilation.

## C250. The important R69V distinction

R69V's finite-volume Poincaré recurrence applies to a specified finite conservative Hamiltonian system. This eight-state CTMC has *chosen stochastic rates*, with an implicit environmental/coarse-grained completion. It does not establish microscopic energy conservation, physical reset or a thermodynamic arrow. Exponential decay of an equilibrium ensemble correlation is compatible with stochastic trajectories repeatedly revisiting individual states. There is **no contradiction** with R69V and no proof that fundamental memory is permanently erased.

## C251. What changes in GTRCM, and what does not

The path-dependent bit is a physical-model consequence of relational *joint* contact, but it is not a self-counting clock. This calculation shows another independent requirement: **a distinguishable path trace is not automatically a persistently readable difference**. P1a does not require memory; P6 says a real reading is an interaction, and this two-time correlation has **not** supplied that reader; P7 does not posit an archive; P11 requires an operational witness before making an identity or law-selection claim.

The next falsifier should be a **source-coupled physical readout** of this specific bit, with finite bandwidth, explicit backaction and a separately costed reset. R67–R74 already tested several related readers and must be source-checked before designing one. More importantly, none of this selects \(a,b\) from P0, and no natural measurement distinguishes GTRCM from standard physics. **G3 remains OPEN; CORE.md remains empty.**

**Reproduce:** `python3 -m unittest -v experiments.vanja.r77v.joint_memory_correlation`. This branch is stacked on PR #144; no automatic merge.
