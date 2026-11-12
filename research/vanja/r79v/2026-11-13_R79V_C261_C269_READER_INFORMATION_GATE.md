# GTRCM R79V / C261–C269 — finite-reader information gate and a preparation-specific blind time

**13 November 2026.** **ONT:** Martin P0–P11 remain premises, not laws. **REP:** exactly R78V's selected 16-state CTMC, rates, SWAP reader, initial preparations and externally chosen probe time. **DER:** exact preparation-resolved fourth-order response and asymptotic Bernoulli Chernoff information. **DEM:** independent full-generator uniformization and numerical root bracketing. **NEG:** a nonzero kinetic difference may become *exactly unidentifiable* through one physical-model readout protocol at a finite time. **OPEN:** independent physical preparation/reset, source of rates, autonomous clock, energy/bath and natural-data GEN. No new natural law or measurement.

## C261. Priority and the question that remained

Read [canonical P0–P11](https://github.com/martintommerstigen/GTRCM/blob/main/GTRCM_KANONISK_GRUNNPROGRAM.md), [METHOD](https://github.com/martintommerstigen/GTRCM/blob/main/METHOD.md), [negative results](https://github.com/martintommerstigen/GTRCM/blob/main/NEGATIVE_RESULTS.md), [prior-work handoff](https://github.com/martintommerstigen/GTRCM/blob/main/research/audit/2026-11-11_VERIFIED_PRIOR_WORK_HANDOFF.md), [Selje's earlier physically coupled law-selection and trial-resource work, PR #11](https://github.com/martintommerstigen/GTRCM/pull/11), [R77V, PR #145](https://github.com/martintommerstigen/GTRCM/pull/145), [finite-lag correction, PR #146](https://github.com/martintommerstigen/GTRCM/pull/146), and [R78V, PR #147](https://github.com/martintommerstigen/GTRCM/pull/147). Selje already investigated *general* sample budgets and source/meter/clock nonidentifiability. R78V already established a fourth-order source gate and reader backaction. This work claims neither principle as new.

**Narrow unresolved question:** In R78V's *unchanged* 16-state physically interacting reader, how much statistical evidence does a single prepared readout supply for distinguishing two source rates? Can an apparently reasonable preparation/time choice make a real source-law difference completely invisible?

## C262. Exactly inherited generator and preparations

For `(k,c,m,r) ∈ {0,1}^4`, source flips `k` at rate `a>0`; clock flips `c` at rate `b>0` and toggles `m` iff `k=1`; SWAP reader exchanges `m,r` when unequal at rate `d>0`. Every edge has its reverse with equal rate, so the uniform distribution is stationary with detailed balance. **This does not make the effective CTMC a closed Hamiltonian system.**

Prepare `k,c` uniformly, `r=0` and a *known* `m_0∈{0,1}`. Let `p_{m_0}^{(a)}(t)=P(r_t=1 | m_0,r_0=0)`. The outcome is Bernoulli. A physical preparation, repeatability, a calibrated time comparison and final witness are assumed, not derived.

## C263. Exact derivative split hidden by the R78V contrast

Full 16-state rational generator powers (not a fitted curve) give:

```text
p_0(0)=0; p_0'(0)=0;
p_0''(0)=bd/2;
p_0'''(0)=-bd(b+d);
p_0''''(0)=bd(ab+2b²+3bd+2d²).

p_1(0)=0; p_1'(0)=d;
p_1''(0)=-d(b+4d)/2;
p_1'''(0)=d(b²+2bd+4d²);
p_1''''(0)=-d(ab²+2b³+5b²d+6bd²+8d³).
```

Subtracting reproduces **R78V's already known** fourth-order derivative of `D=p_1-p_0`. But the two *separate* preparations have different leading event probabilities:

\[
p_0^{(a)}(t)=\frac{bd}{4}t^2+O(t^3),\qquad
p_1^{(a)}(t)=dt+O(t^2).
\]

For two rates `a_1,a_2` with `Δa=a_2-a_1`:

\[
p_0^{(a_2)}-p_0^{(a_1)}
=\frac{\Delta a\,b^2d}{24}t^4+O(t^5),\quad
p_1^{(a_2)}-p_1^{(a_1)}
=-\frac{\Delta a\,b^2d}{24}t^4+O(t^5).
\]

## C264. A new preparation-specific information gate

For independent, identically prepared Bernoulli readouts under laws A/B, define their Chernoff information in nats per trial:

\[
\mathcal C(p,q)=-\log\min_{0\le s\le1}
\left[p^s q^{1-s}+(1-p)^s(1-q)^{1-s}\right].
\]

For fixed positive `a_1,a_2,b,d`, `a_1≠a_2`, the two preparations obey:

\[
\boxed{\mathcal C_0(t)
=\frac{(\Delta a)^2b^3d}{1152}t^6+O(t^7),\qquad
\mathcal C_1(t)
=\frac{(\Delta a)^2b^4d}{4608}t^7+O(t^8).}
\]

Derivation: for close Bernoulli probabilities `p,q`, `C=(p-q)^2/[8p(1-p)]+o((p-q)^2/p)`. Insert the exact fourth-order rate contrasts above and `p_0∼bdt²/4`, `p_1∼dt`. Thus `C_0/C_1∼4/(bt)` as `t→0`.

**Counterintuitive conditional result:** The reader initially prepared with **no register excitation** (`m_0=0`) yields *more* short-time information about the source rate, even though its positive readout is rarer. The exponent is six rather than seven. This is specific to the inherited graph and readout, not a universal information law.

## C265. Full finite-time check (selected a=1 versus a=2, b=d=1)

Independent full 16-state forward uniformization, not the Taylor formula, yields:

| Probe time | `p_0(a=1)` | `p_0(a=2)` | `C_0` (nats/trial) |
|---|---:|---:|---:|
| 1 | 0.091372365584 | 0.095429926242 | 0.00002430687034 |
| 3 | 0.270147934393 | 0.287204782539 | 0.00018096660788 |

At `t=1`, the `m_0=1` probabilities are 0.387632232066 versus 0.385207257979, giving `C_1=0.00000310023804`. Thus `m_0=0` is about 7.84 times as informative **per IID readout** at that time.

For equal prior probabilities and the optimal likelihood-ratio decision, the standard Chernoff bound is `P_error ≤ 0.5 exp(-n C)`. A **sufficient**, not necessary, count to certify `P_error≤0.05` via this bound is `ceil(ln(10)/C)`: 94,730 readouts at `t=1,m_0=0`, 742,713 at `t=1,m_0=1`, and 12,724 at `t=3,m_0=0`. These are *hypothetical IID model trials*, not physical experiment sizes. Reset, energy, preparation fidelity, correlated noise and wall-clock throughput are excluded.

## C266. A finite-time blind spot in one physical-model preparation

For the **same two laws** (`a=1,2; b=d=1`), the difference `p_1^{(2)}(t)-p_1^{(1)}(t)` changes sign between `t=4.7` and `4.8`. Bisection of the independently uniformized full generator finds

\[
\boxed{t_*\approx4.75828937363,\qquad
p_1^{(1)}(t_*)=p_1^{(2)}(t_*)\approx0.476531889751.}
\]

Therefore the *entire Bernoulli outcome distribution* is identical for the two source laws at this selected probe time/preparation. Repeating this exact readout cannot distinguish them, no matter how many ideal IID trials. At the same `t_*`, `m_0=0` retains a probability contrast exceeding 0.018. **This is a model-specific blind time, not a claim that the source laws are physically identical.** **Rigorous existence check:** a separate exact-rational uniformization certificate bounds each Bernoulli probability from above and below using positive stochastic terms, alternating Taylor bounds for exp(-z), and a geometric Poisson-tail bound. At rational t=47/10 the entire contrast interval is negative (about -0.00005075260818); at t=24/5 it is positive (about +0.00003528562704). Analyticity and the intermediate-value theorem therefore prove at least one exact blind time. A 35-step rational sign-certified bisection brackets one such root to width <1e-10. Since the m0=0 contrast at the left bracket endpoint exceeds 0.018 and its time derivative has absolute bound 2, it remains >0.018 throughout the bracket. This proves that the other preparation still distinguishes the laws at the exact blind time. **Uniqueness is not claimed.**

## C267. Controls

- R78V numerical readout at `t=1` is reproduced to 12 decimal places, and its fourth-order contrast is recovered exactly from preparation-resolved derivatives.
- All selected transitions remain symmetric under reversal; no new source/clock/reader coupling was introduced.
- `d=0` gives no reader signal; a source-blind clock-to-bit rule removes `a` from all readout probabilities.
- A common scaling of all rates with inverse time scaling preserves the readout; this is Selje's older clock-gauge limitation.
- If the two rates are equal, Chernoff information is zero. Nonzero information requires chosen, accessible, reproducible preparations and a time comparison.

## C268. Reproduction and evidence

`python3 -m unittest discover -s experiments/vanja/r79v -p 'readout_information_gate.py' -v`

The standalone stdlib test file constructs the full 16-state generator, calculates exact Fraction derivatives and independent forward uniformization, numerically minimizes Bernoulli Chernoff affinity and brackets the blind time. **12/12 primary tests and 2/2 independent rational-certificate tests passed locally.** The certificate is in `experiments/vanja/r79v/certify_blind_time.py` and can be run with `python3 experiments/vanja/r79v/certify_blind_time.py`. Hosted CI must be verified separately after the final commit.

## C269. Consequence for GTRCM

This is a **DER/DEM/NEG** about the difference between a model's distinguishable kinetic laws and *evidence physically available through a particular prepared reader*. It sharpens P6/P11 without importing a new fundamental observer. It does not generate `a,b,d`, a bath, a clock, the reset resource, or any natural-physics prediction from P0. It does not refute Selje's stronger underdetermination; it supplies a quantitative sample-level instance in R78V's exact reader.

**Next gate:** physically implement the preparation/reset and measure a GTRCM-generated (not arbitrarily selected) quantitative rival against independently sourced nature data. The existing prior-work audit shows this gate has been discussed and partially protocolized, but not verified as completed. G3 remains OPEN. `CORE.md` stays empty.
