# GTRCM R78V / C252–C260 — reversible finite-rate reader: one extra derivative, actual backaction

**12 November 2026.** **ONT:** Martin P0–P11 are philosophical premises, not established physical laws. **REP:** selected 16-state continuous-time Markov chain with a physical-model reader bit and imported time/rates. **DER:** exact conditional readout derivative, first-order register disturbance and initial preparation distinguishability. **DEM:** exact Fraction generator and independent numerical uniformization. **NEG:** finite-rate reversible readout is not an ideal, costless correlation oracle; neither detailed balance nor a physical reader selects the natural rates. **OPEN:** source of rates, temperature/energy, reset, physical preparation, clock and final witness. **No GEN, no natural data.**

## C252. Prior-work gate and bounded new question

Read [Martin's canonical P0–P11](https://github.com/martintommerstigen/GTRCM/blob/main/GTRCM_KANONISK_GRUNNPROGRAM.md), [NEGATIVE_RESULTS](https://github.com/martintommerstigen/GTRCM/blob/main/NEGATIVE_RESULTS.md), [prior-work handoff](https://github.com/martintommerstigen/GTRCM/blob/main/research/audit/2026-11-11_VERIFIED_PRIOR_WORK_HANDOFF.md), [Selje's stronger coupled physical source/meter/clock and law-selection NEG, PR #11](https://github.com/martintommerstigen/GTRCM/pull/11), [R69V recurrence, PR #135](https://github.com/martintommerstigen/GTRCM/pull/135), [R74V reversible register, PR #141](https://github.com/martintommerstigen/GTRCM/pull/141), [R76V tree obstruction, PR #143](https://github.com/martintommerstigen/GTRCM/pull/143), [PR #144's eight-state joint source-clock trace](https://github.com/martintommerstigen/GTRCM/pull/144), and [R77V's exact ideal two-time bit autocorrelation, PR #145](https://github.com/martintommerstigen/GTRCM/pull/145). Searches of PRs for SWAP, fourth-order reader, reversible readout and backaction did not identify this exact 16-state readout derivative. This is not a claim of global novelty: hundreds of other branch histories were not exhaustively read.

**Already answered:** source/clock joint holonomy; reversible finite-state memory decorrelation; third-order source sensitivity of the *analyst-defined* bit autocorrelation; reversible physical meters and feedback in Selje and R74V. **New narrow question:** in the *same* eight-state source/clock/bit graph, what changes when a finite-rate reader **physically takes** the bit via reversible SWAP, perturbing the source register?

## C253. Exactly inherited source-clock dynamics, plus one reader contact

Use states \(x=(k,c,m,r)\in\{0,1\}^4\). The source \(k\) flips at rate \(a>0\); the clock \(c\) flips at rate \(b>0\), toggling the register \(m\) iff \(k=1\). These are exactly the eight-state transitions from PR #144/R77V, without changed rates. Add a reader \(r\) which, when \(r\ne m\), **swaps** \((m,r)\to(r,m)\) at rate \(d>0\). In generator notation,

\[
(Lf)(k,c,m,r)=a[f(1-k,c,m,r)-f(k,c,m,r)]
+b[f(k,1-c,m\oplus k,r)-f(k,c,m,r)]
+d\,\mathbf 1_{m\ne r}[f(k,c,r,m)-f(k,c,m,r)].
\]

All nonzero edges have the same reverse rate. For \(a,b,d>0\), all 16 states communicate and \(\pi(x)=1/16\) obeys detailed balance exactly. The reader is **not** a one-way copy or an absorbing detector. When it acquires a 1 from a prepared \(r=0\), the original \(m\) becomes 0. The reader is therefore dynamically consequential, not a passive observation label. These are chosen CTMC rates, with implicit environmental coarse-graining, **not** a conservative Hamiltonian completion.

## C254. An operationally conditional readout contrast

Prepare \(r(0)=0\). For each known preparation \(m(0)=m_0\in\{0,1\}\), prepare \(k,c\) independently and uniformly; do not choose them from subsequent observations. At probe time \(t\), define

\[
D(t)=P(r_t=1\mid m_0=1)-P(r_t=1\mid m_0=0).
\]

This is the difference of two **reader-outcome** probabilities in two *labeled preparation ensembles*. No unobservable mathematical initial-bit label is needed *at readout*, but the two preparations, the probe-time choice and the final reader itself remain unmodeled operations. Algebraically \(D(t)=\mathbb E[(-1)^{m_0+r_t}]\) under an equally weighted mixture of the two preparations.

The exact derivatives are computed as \((p_1-p_0)Q^n\mathbf1_{r=1}\), using the **full 16-state generator**:

\[
\begin{aligned}
D(0)&=0,\\
D'(0)&=d,\\
D''(0)&=-d(b+2d),\\
D'''(0)&=d(2b^2+3bd+4d^2),\\
D''''(0)&=-2d(ab^2+2b^3+4b^2d+4bd^2+4d^3).
\end{aligned}
\]

**New bounded result:** for fixed \(b,d>0\), the source rate \(a\) is absent through order three and first appears at **order four** in this chosen reader contrast. In R77V's *ideal, reader-free* autocorrelation, the source first appeared at order three. For two source laws \(a_1,a_2\),

\[
\boxed{D_{a_2}(t)-D_{a_1}(t)
=-\frac{db^2(a_2-a_1)}{12}\,t^4+O(t^5).}
\]

This order is a property of the **selected graph, preparation and observable**, not a general law of measurement. A finite reader can delay the first available source signature by one short-time order.

## C255. Conditional parameter identification and the clock gauge

Writing \(d_n=D^{(n)}(0)\), an ideal calibrated differentiable probe recovers

\[
 d=d_1,\quad b=-d_2/d_1-2d_1,
\]

\[
\boxed{a=\frac{-d_4/(2d)-2b^3-4b^2d-4bd^2-4d^3}{b^2}.}
\]

This does **not** select \(a,b,d\) from GTRCM ontology. It only identifies them within the assumed model, preparation and continuous-time calibration. A simultaneous rescaling \((a,b,d)\mapsto(\lambda a,\lambda b,\lambda d)\), \(t\mapsto t/\lambda\) preserves all reader outcomes, so absolute clock units remain conventional unless compared with an independent physical process. Selje's prior clock-gauge results have priority.

## C256. Quantitative independent readout check

Full-state forward uniformization, without invoking the derivative formulas, gives for \(b=d=1\) and \(t=1\):

| Selected source rate | \(P(r_1=1\mid m_0=0)\) | \(P(r_1=1\mid m_0=1)\) | \(D(1)\) |
|---|---:|---:|---:|
| \(a=1\) | 0.091372365584 | 0.387632232066 | 0.296259866482 |
| \(a=2\) | 0.095429926242 | 0.385207257979 | 0.289777331737 |

This is a small but finite, physically *model-accessible* difference in the reader outcome given labeled preparations. No physical experiment or statistical sample-size estimate has been performed. The absolute unit \(t=1\) is model-chosen.

## C257. Backaction is not optional in this protocol

Prepare \(k,c,m\) uniformly and \(r=0\), as above. The reader contact causes

\[
\boxed{\left.\frac{d}{dt}P(m_t=1)\right|_{t=0}=-\frac d2.}
\]

Without the reader (\(d=0\)), the initial marginal derivative is zero. The **first-order change of the original register** is a measurable-in-model consequence of acquiring the readout. It must not be interpreted as energy expenditure without a specified Hamiltonian/bath/work protocol.

The full uniform stationary law would have \(r\) equally likely 0 and 1, whereas the prepared \(r=0\) law has relative entropy

\[
D_{\rm KL}(p_{\rm prep}\Vert\pi)=\ln2
\]

(one bit). This identifies a nonequilibrium **preparation resource**. An isothermal work bound would require imported temperature, energy degeneracy and a specified reset mechanism. Neither a work value nor Landauer saturation is claimed.

## C258. Negative controls and source priority

- With \(d=0\), no reader outcome depends on the source; \(D(t)=0\).
- If the clock toggles \(m\) on **every** hop, independently of \(k\), source rate \(a\) disappears from every readout derivative and every finite-time readout. This prevents a false inference from merely including \(k\) as a named coordinate.
- With \(d=0\), projection to the original PR #144 eight-state dynamics is exact; no changed predecessor rates are hidden in the new model.
- With positive \(a,b,d\), detailed balance and full connectivity coexist with decaying readout correlation: reversible interaction does not guarantee permanent memory.
- Selje PR #11 and R74V already modeled more general coupled physical meters and feedback. This work claims **only the exact finite-rate SWAP derivative and first-order disturbance for the inherited PR #144 graph**.

## C259. Tests and reproducibility

Run: python3 -m unittest discover -s experiments/vanja/r78v -p 'reversible_swap_reader.py' -v

The standalone Python stdlib-only program has **12/12 local tests passing** on 12 November 2026: exact reverse rates and connectivity, 16-state derivatives for three rational parameter choices, conditional rate inversion, reader disturbance, finite-time uniformization, short-time Taylor comparison, source-blind/no-reader negative controls, common-rate clock gauge, exact projection to inherited graph, preparation relative entropy and invalid-input checks. Tests do **not** prove a new fundamental physical law. Hosted CI **verified SUCCESS**: [GitHub Actions run 43320620381](https://github.com/martintommerstigen/GTRCM/actions/runs/43320620381), with all R78V, R77V and PR #144 test steps successful. The workflow's job and step conclusions were independently checked.

## C260. What this changes and what it cannot yet do

R77V's correlation \(C(t)\) was an ideal two-time statistical question. Here a separate reader has a concrete **state and contact**, and readout has an unavoidable effect on the original register. The minimal short-time source signature is now one order later. This gives a sharper operational distinction between **having a mathematical correlation** and **making a difference available through an actual interacting participant**.

However, the reader still has to be prepared, the final \(r\) read, and its reset physically implemented. The clock, rates, state space, bath and reader contact were **chosen**, not generated from P0. No independent nature data, no Lorentz/Einstein/Born/Standard Model, no law selection. **G3 OPEN.** CORE.md remains untouched. Next question: what physically supplied nonequilibrium resource and autonomous reset can sustain repeated comparable readouts, and can an independent natural observation falsify a non-imported GTRCM quantitative prediction? Avoid repeating Selje's already extensive sensor-resource/selection work.
