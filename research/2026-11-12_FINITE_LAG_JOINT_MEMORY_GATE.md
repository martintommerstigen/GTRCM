# Finite-lag R77V gate: equal intervals identify a ratio; unobserved intervals do not

**12 November 2026.** Narrow continuation of [joint source-clock PR #144](https://github.com/martintommerstigen/GTRCM/pull/144) and [R77V PR #145](https://github.com/martintommerstigen/GTRCM/pull/145), on a separate stacked draft branch. **REP** unchanged eight-state reversible CTMC; **DER** exact finite-lag inversion and its consistency condition; **DEM** five local Python regression tests; **NEG** explicit sampling-schedule alias; **OPEN** physical equal-spacing witness, reader backaction, reset, error bars and natural-law selection. No **GEN** and no nature measurements.

## Source-first novelty boundary

R77V already derived the equilibrium bit correlation and a third-derivative rate-ratio identity, under an ideal continuous-time probe. PR #144 already constructed the path-sensitive bit and its event-indexed first/third distinction. [R75V PR #142](https://github.com/martintommerstigen/GTRCM/pull/142) already tested internal clock-event sampling with an unmodeled n-th-event reader; [R73V PR #140](https://github.com/martintommerstigen/GTRCM/pull/140) already showed detector bandwidth can reverse a contrast. [Selje PR #11](https://github.com/martintommerstigen/GTRCM/pull/11) has earlier clock and kinetic-law nonidentifiability results. These are not reclaimed.

The [12 Nov question-first router](https://github.com/martintommerstigen/GTRCM/blob/docs/eik-g2-g4-repo-navigation-2026-11-11/research/navigation/2026-11-12_QUESTION_FIRST_ROUTER.md) and searches of available PR titles for Prony, Hankel and finite-lag did not locate this particular **three finite-lag values + equal-spacing consistency** calculation. This is *not* an exhaustive search of hundreds of branch histories or a claim of global mathematical novelty; two-exponential moment inversion is classical.

## Exact conditional reconstruction

For the unchanged R77V model, write the ideal stationary correlation at equal positive intervals as

```
C_n = C(n Delta) = p lambda_+^n + (1-p) lambda_-^n,  n=0,1,2,3
w = sqrt(a^2+b^2),   p = (1+a/w)/2
lambda_+ = exp[-(a+b-w) Delta]
lambda_- = exp[-(a+b+w) Delta]
```

Here a,b,Delta are strictly positive, C_0=1, and **equal physical intervals are an additional premise**. From only C_1,C_2,C_3:

```
h = C_2 - C_1^2 = p(1-p)(lambda_+ - lambda_-)^2 > 0
s = (C_3 - C_1*C_2)/h = lambda_+ + lambda_-
q = s*C_1 - C_2 = lambda_+*lambda_-
lambda_+,- = (s +/- sqrt(s^2-4*q))/2
p = (C_1-lambda_-)/(lambda_+-lambda_-)
z = 2*p-1 = a/sqrt(a^2+b^2)
a/b = z/sqrt(1-z^2)
```

Thus an **ideal dimensionless a/b** can be recovered without knowing the *unit* of Delta. The same three values provide an additional R77V consistency check beyond a generic two-exponential mixture:

```
[-ln(lambda_+) - ln(lambda_-)] / [ln(lambda_+) - ln(lambda_-)]
    = (a+b)/sqrt(a^2+b^2)
    = z + sqrt(1-z^2).
```

For a=2,b=1,Delta=0.7, the exact-model values rounded to 15 digits are C_1=0.556242496988344, C_2=0.325097840550687, C_3=0.190427590433236; the inversion returns a/b≈2. This is **not** three physical observations: they are computed from the chosen model.

The inversion is ill-conditioned when h is tiny, intervals are too short or long, or the fast mode becomes negligible. The implementation rejects rank deficiency, nonphysical roots/weights and R77V inconsistency; it does **not** provide statistical error bounds. A source-blind bit gives a single exponential, h=0, and cannot identify a.

## Constructive negative control: timing is part of the measurement

The three numbers above also arise **exactly** from the different model a'=b'=1, sampled at the ordered but unequal times

```
t'_1 = 0.764372397121107
t'_2 = 1.650586106780672
t'_3 = 2.561101734618352
```

instead of 0.7,1.4,2.1. The respective intervals are about 0.76437,0.88621,0.91052. Each alternative time was obtained by monotone inversion of R77V's same C(t) formula. The observed correlations are indistinguishable **if their timestamps or interval-equality witness are absent**. Assuming equal spacing would report a/b=2 even though the alternative process has a'/b'=1.

This is not merely a three-point trick: for any finite strictly decreasing ideal correlation sequence in (0,1), every positive alternative pair (a',b') admits a unique increasing sequence of sampling times by inverse C_{a',b'}(t). Without restrictions on the physical sampling schedule, the source-rate ratio is therefore not identified by those values alone.

A deliberately shifted middle timestamp 1.41 instead of 1.40 in the first model violates the exact R77V equal-spacing consistency test. That test can reject some unreported clock distortions; it **cannot** establish that equal spacing physically occurred, because the exact alias above passes it.

## Reproduction and next falsifier

`python3 -m unittest -v experiments.finite_lag_joint_memory_gate_2026_11_12`

Five local tests passed before GitHub upload: exact ratio recovery, common-rate gauge, source-blind rank loss, shifted-time inconsistency, and exact alternative-clock alias. Hosted CI must be verified separately. Next work must construct an actual interacting clock/readout that certifies equal intervals (or supplies a bounded uncertainty model) **without assuming the answer**. Existing R65–R75 instrument and clock work must be revisited first. No claim about a natural physical law, ChatGPT continuity, or installed Baton follows.
