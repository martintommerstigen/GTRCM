# GTRCM R87V / C333–C342 — dependence hidden by exact zero covariance

**13 November 2026.** **ONT:** P0–P11 are Martins ontological premises, not established laws. **REP:** the **unchanged** R83V 32-state reversible CTMC. **DER:** marked-process generating functions and factorial moments. **DER-specific:** the first nonzero mixed source/clock cumulant and a rational finite-time sign certificate. **NEG:** exact zero covariance and a Poisson clock do not imply independent event counts. **OPEN:** physical counter, detector resources, law selection, G3. No natural measurements, no GTRCM-GEN.

## C333 — Check prior work before choosing the question

Compared [R86V #155](https://github.com/martintommerstigen/GTRCM/pull/155) (exact zero source/clock covariance, source overdispersion), [R85V #154](https://github.com/martintommerstigen/GTRCM/pull/154) (ideal event counts), [R83V #152](https://github.com/martintommerstigen/GTRCM/pull/152) (reversible feedback), [R76V #143](https://github.com/martintommerstigen/GTRCM/pull/143) (counter obstruction), [Selje #11](https://github.com/martintommerstigen/GTRCM/pull/11) (kinetic underdetermination), `GTRCM_KANONISK_GRUNNPROGRAM.md`, and `NEGATIVE_RESULTS.md`. GitHub code and PR searches for mixed cumulants, third-order counts, factorial counts and source-clock cumulants found no identical R83V calculation. This is not an exhaustive proof of absence. Tuva's earlier common-witness cumulant work is separate prior art in a different model. General higher-order counting statistics are standard mathematics.

**Question:** Are source and clock event counts independent, as R86V's exact zero covariance might misleadingly suggest?

## C334 — Original dynamics, not a new postulate

State `s=(k,c,m,r,w)` has five bits and uniform equilibrium `pi=1/32`. Source flips with intensity

```math
h_k(s)=a(1+\tfrac12 wcr),\qquad a\in\{1,2\}.
```

The clock flips with rate 1 and map `C(k,c,m,r,w)=(k,1-c,m XOR k,r,w)`. The SWAP reader and gated witness transitions remain unchanged. All edges are symmetric. `N_k(T),N_c(T)` are **ideal mathematically marked** source and clock event counts, not physically stored observations.

## C335 — Stronger than R86V's zero covariance

Let `B_k,B_c` be off-diagonal marked jump matrices, and `Q` the original generator. The clock's unit hazard and uniform-measure-preserving permutation imply

```math
\pi B_c=\pi,\quad B_c\mathbf1=\mathbf1,\quad
\pi Q=0,\quad Q\mathbf1=0.
```

For `A(z)=Q+(z-1)B_c`, both `\pi e^{tA(z)}=e^{(z-1)t}\pi` and `e^{tA(z)}\mathbf1=e^{(z-1)t}\mathbf1`. Differentiate the source tilt once and integrate its insertion:

```math
\boxed{\mathbb E[N_k(T)z^{N_c(T)}]
=\mu_kT e^{T(z-1)},\qquad\mu_k=17a/16.}
```

Consequently, **for every** `T>0` and integer `n>=0`,

```math
\boxed{\mathbb E[N_k(T)\mid N_c(T)=n]=\mu_k T.}
```

Even knowing the clock event count leaves the conditional **mean** source count unchanged. This does **not** establish independence of the full distributions.

## C336 — A third-order witness of dependence

Define

```math
K_{21}(T)=\operatorname{Cov}((N_k(T))_2,N_c(T)),
\quad (N_k)_2=N_k(N_k-1).
```

Because R86V proves `Cov(Nk,Nc)=0` for all T, `K21` also equals the ordinary joint third cumulant `cum(Nk,Nk,Nc)`.

At order `T^3` only three marked events contribute. In two of the three event orders, source flips sample the same rate gate twice without an intervening clock flip. In the third, a clock flip separates the source events. Source flips do not change `w,c,r`. Under uniform pi,

```math
\langle h_k^2\rangle_\pi=37a^2/32,\qquad
\langle h_k(s)h_k(Cs)\rangle_\pi=9a^2/8.
```

Thus

```math
\boxed{
K_{21}(T)=\frac{T^3}{3}
(\langle h_k h_k\circ C\rangle_\pi-\langle h_k^2\rangle_\pi)
+O(T^4)=-\frac{a^2}{96}T^3+O(T^4).
}
```

This is nonzero for `a=1` and `a=2`. **The two count processes are not independent**, despite exactly zero pair covariance and the constant conditional first moment. The clock interrupts gate-dependent source-event clustering.

## C337 — Independent exact generating-function check

With `Q(u,v)=Q+uB_k+vB_c`,

```math
\pi e^{TQ(u,v)}\mathbf1
=\mathbb E[(1+u)^{N_k}(1+v)^{N_c}].
```

An independent `Fraction` power-series calculation extracts the `u^2v` and `u^2` coefficients and finds `K21(0)=K21'(0)=K21''(0)=0`, `K21'''(0)=-a²/16`, matching the direct three-event argument.

## C338 — Finite-time exact sign certificate

At `T=1/10`, uniformize the original CTMC with `L=6`, which dominates all exit rates for both a values. Expand `P(u,v)=I+Q/L+uB_k/L+vB_c/L` through `n=16` Poisson terms. Let `A_n=E[(Nk)_2 Nc | n steps]` and `B_n=E[(Nk)_2 | n steps]`. Then

```math
K_{21}(T)=e^{-LT}\sum_{n\ge0}\frac{(LT)^n}{n!}(A_n-TB_n).
```

Since `B_n>=0` and `A_n<=(n)_3`, the **positive** omitted A-tail is at most

```math
\frac{z^3z^{14}}{14!(1-z/15)},\qquad z=LT=3/5.
```

The rational partial sum plus this tail bound is strictly negative for both a values. Therefore `K21(0.1)<0` is proved without floating-point assumptions or relying on a formal small-T expansion. Approximate values: `-8.7846649e-6` (a=1), `-3.5138667e-5` (a=2).

## C339–C342 — Interpretation, controls, limits

A single equilibrium snapshot cannot identify the law (R84V); pair covariance cannot reveal this count dependence (R86V); a third-order **joint event** statistic can. This is a model-specific operational distinction, not a proof that third-order relations are fundamental or a thermodynamic arrow. The original process remains reversible with zero stationary time-reversal entropy production.

Computing `(Nk)_2 Nc` requires distinguishing event types and retaining some history. **No such physical counter exists in the 32-state model.** R76V's reversible counter obstruction remains relevant. The derivation uses CTMC time T and mathematical event marks. No clock, memory, energy cost, rate selection, gravity, quantum law or physical measurement is generated.

Reproduce with `python3 -m unittest -v experiments.vanja.r87v.hidden_count_coupling`. Six tests cover unchanged reversibility, gate moments, the clock-tilt first-moment identity, the exact third coefficient, covariance versus dependence, and rational finite-time certification. The workflow also runs R86V regression. `main`, `CORE.md`, and original R83V/R86V files remain untouched.

**Next falsifier:** Build a finite-capacity, backacting event-marking channel, vary its response and reset rates, and test whether apparent third-order source/clock dependence can be generated by the detector itself. Distinguish a mathematical marked path from an internally available physical consequence. **G3 OPEN. Bevar pilene.**
