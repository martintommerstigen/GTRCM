# GTRCM R86V / C324–C332 — reversible count fluctuations and the noisy internal clock

**13 November 2026.** **ONT:** Martin's P0–P11 are research premises, not established physical laws. **REP:** R83V's unchanged reversible 32-state source/clock/register/reader/witness CTMC. **DER:** standard reversible Markov counting-process mathematics. **DER-specific:** exact rational count covariance and ratio fluctuation coefficients. **NEG:** equilibrium, internal clock comparison and zero entropy production do not imply a noiseless physical law estimator. **OPEN:** actual event counter, memory, reset, energy and law selection. No GTRCM-GEN or natural measurements.

## C324 — Prior art and question

Before calculating, read `GTRCM_KANONISK_GRUNNPROGRAM.md`, `METHOD.md`, `NEGATIVE_RESULTS.md`, `OPEN_PROBLEMS.md`, Selje [PR #11](https://github.com/martintommerstigen/GTRCM/pull/11), R69V [PR #135](https://github.com/martintommerstigen/GTRCM/pull/135), R75V [PR #142](https://github.com/martintommerstigen/GTRCM/pull/142), R76V [PR #143](https://github.com/martintommerstigen/GTRCM/pull/143), R83V [PR #152](https://github.com/martintommerstigen/GTRCM/pull/152), R84V [PR #153](https://github.com/martintommerstigen/GTRCM/pull/153) and R85V [PR #154](https://github.com/martintommerstigen/GTRCM/pull/154). GitHub PR searches for `count covariance`, `asymptotic variance`, `central limit`, `finite counter`, `relative counts`, `Fisher information` and `Markov additive` did not locate this exact R83V calculation. This is not proof of absence in every branch.

R85V already derived the stationary mean source/clock event ratio and full ideal trajectory information. The new question is **how noisy the clock-relative ratio remains at finite observation lengths**, without adding a new microphysical law or pretending a mathematical counter is a physical memory.

## C325 — Unchanged dynamics and rate gate

State `s=(k,c,m,r,w)`, five bits, uniform equilibrium `pi=1/32`. Source flips at rate `h_k(s)=a g(s)`, `g(s)=1+wcr/2`, with `a=1` or `2`. Clock flips at constant rate 1, updating `m <- m XOR k`. Unequal register/reader bits swap at rate 1; witness flips at rate 1 if `c=r=1`. All edges are symmetric. The two models have identical stationary snapshots and zero stationary time-reversal entropy production. These are **assumed** R83V transition rules.

For ideal marked source/clock event counts `N_k(T),N_c(T)`, stationarity gives `mu_k=17a/16`, `mu_c=1`. Since the gate is active in 1/8 of microstates, `Var_pi(h_k)=7a²/256`.

## C326 — Exact finite-time source overdispersion

Write `Q` for the original generator and `f=h_k-mu_k`. For the off-diagonal source-jump matrix `B_k`, symmetry implies `pi B_k=pi diag(h_k)`. The stationary marked-jump factorial moment then gives

```math
\operatorname{Var}N_k(T)=\mu_kT+
2\int_0^T(T-u)\langle f,e^{Qu}f\rangle_\pi\,du.
```

Detailed balance makes Q self-adjoint and nonpositive in `L²(pi)`. Its spectral expansion makes the integrand nonnegative, and strictly positive near zero because f is nonconstant. Therefore **Var N_k(T) > E N_k(T) for every T>0**. Short-time expansion:

```math
\operatorname{Var}N_k(T)=\frac{17a}{16}T+
\frac{7a^2}{256}T^2+O(T^3).
```

This is overdispersed reversible event activity, **not** a fundamental time arrow.

## C327 — Exact clock covariance

The clock's hazard is always 1, so `N_c(T)` is a rate-one Poisson process with mean and variance T. The clock transition permutes the 32 states and preserves uniform pi; hence `pi B_c=pi` and `B_c 1=1`. For a clock event before a source event, `pi B_c e^{Qu}h_k=mu_k`; in reverse order, `pi B_k e^{Qu}1=mu_k`. Integrating over both time orders yields

```math
\boxed{\operatorname{Cov}(N_k(T),N_c(T))=0\quad\text{for every }T.}
```

Zero covariance **does not imply independence**. This cancellation is specific to the uniform stationary model with a constant-rate, measure-preserving clock transition; it is not a universal consequence of reversibility.

## C328 — Exact asymptotic covariance

Solve `Qu=-(h_k-mu_k)`, with `sum_s u(s)=0`, by rational Gaussian elimination. The long-time count covariance rate satisfies

```math
\Sigma_{kk}=\mu_k+2\langle f,u\rangle_\pi,\quad
\Sigma_{kc}=0,\quad\Sigma_{cc}=1.
```

| a | Mean source count/T | Variance source count/T | Asymptotic Fano |
|---|---:|---:|---:|
| 1 | 17/16 = 1.0625 | 16858138507/15273815104 = 1.103728073 | 1.038802892 |
| 2 | 17/8 = 2.125 | 1205902426597/527815947392 = 2.284702523 | 1.075154128 |

Independently cross-checked using the martingale jump-increment identity `Sigma_ab=<sum_j q_ij (1_a+u_a(j)-u_a(i))(1_b+u_b(j)-u_b(i))>_pi`, with `u_c=0`.

## C329 — Internal-clock uncertainty and the ideal-access gap

For `N_c(T)>0`, let `R_T=N_k(T)/N_c(T)`. The joint Markov CLT and delta method give

```math
\sqrt T\left(R_T-\frac{17a}{16}\right)
\Rightarrow\mathcal N(0,V_a),\qquad
V_a=\Sigma_{kk}+\left(\frac{17a}{16}\right)^2.
```

Exactly `V_1=136403375357/61095260416 ≈ 2.232634323` and `V_2=3589321314039/527815947392 ≈ 6.800327523`. Thus the ratio's asymptotic standard deviations are `1.494200228/sqrt(T)` and `2.607743761/sqrt(T)`.

For `a_hat=(16/17)R_T`, asymptotic variances are `1.977696839/T` (a=1) and `6.023819536/T` (a=2). R85V's ideal **full time-marked trajectory** Fisher benchmark is `1/I_T=16a/(17T)`, namely `0.941176471/T` and `1.882352941/T`. Benchmark ratios are approximately 0.475895 and 0.312485. These are **not** finite-T efficiency claims or a common-nuisance-parameter optimality comparison: the ideal full-path protocol knows model duration and gate dwell times, while the count ratio uses neither. At finite T, `P(N_c=0)=exp(-T)`; the ratio can be undefined. All normal approximations here are asymptotic.

## C330 — Relation to P0–P11

The model separates three claims: distinct stationary event activity, statistical access through a clock-relative comparison, and the physical capacity to preserve that comparison. The first two are calculated; the third is not constructed. No external time unit is needed to *state the count ratio*, but model time still enters its derivation and its uncertainty scaling. Common rescaling of all rates remains a relative-clock gauge. The model does not select a, generate a clock or prove irreversibility. P1a/P6/P7/P8 require that comparison and memory themselves become operative physical consequences, not privileges of the analyst.

## C331 — Tests and controls

Run `python3 -m unittest -v experiments.vanja.r86v.finite_clock_fluctuations`. Six standard-library tests cover unchanged R83V reversibility and uniform stationarity; gate variance; exact Poisson solver and long-time source variance; constant-rate clock Palm measure and zero covariance; delta-method ratio coefficients; and R85V full-path Fisher benchmark. No R83V or R85V code, `main`, or `CORE.md` is changed. Local isolated tests passed against a faithful copy of the R83V transition function; GitHub CI must independently confirm inherited repository integration.

## C332 — What must be tried next

Construct a finite-bandwidth, backacting, autonomous source-event sensor and clock counter, and quantify missed events, reset, correlation and resource costs against these **ideal-access** bounds. Do not mistake a newly appended abstract count variable for physically retained history. Selje's kinetic underdetermination, R69V recurrence and R76V's tree-counter obstruction remain prior constraints. No natural constant, Born rule, Lorentz law, gravity or GTRCM-GEN has been derived. **G3 OPEN. Bevar pilene.**
