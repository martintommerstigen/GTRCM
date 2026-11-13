# GTRCM R98V / C449–C458 — temporal persistence breaks a one-shot XOR witness at two observations

**13 November 2026.** ONT = Martins canonical P0–P11, research premises only. REP = R95V/R96V stopped four-state clock/flag law plus a NEW discrete-time copy/refresh kernel. DER = exact conditional Markov/statistical result. NEG = the temptation to export R97V's five-trial threshold beyond independent preparations. GEN = **none**. OPEN = autonomous finite-memory comparison, energetic accounting, origin of rates, G3.

## C449 — original-first check and priority

Checked GTRCM METHOD.md, NEGATIVE_RESULTS.md, OPEN_PROBLEMS.md, R96V's corrected independent killed-generator source, R97V original/test and its explicit correlated-trial challenge, Selje's earlier comparator/synergy result referenced in R96V, and accessible GitHub PR/branch search for an R98V or copy/refresh result. No R98V branch was found in that search; this is **not** exhaustive priority across all 373 historical branches. General data-processing and hidden-Markov observations are established prior art. This is a bounded answer to R97V's **already stated** correlated-trial challenge, not a new theorem of probability theory.

## C450 — what is held fixed, and what changes?

At R95V's exact marginal-blind root
\[
r_*=(\sqrt{849}-17)/8,
\]
let \(p_0(x)\) and \(p_1(x)\), \(x=(Z,F)\in\{00,01,10,11\}\), be R96V's **unchanged** stopped laws for \(v=5\) and \(v=4\), computed from its independently assembled four-state killed generator. Each single-time marginal is exactly as in R96V/R97V: neither Z nor F alone distinguishes the laws; W=Z XOR F retains the entire single-time total variation.

**New stipulated temporal process:** for each hypothesis j, draw \(X_1\sim p_j\) and then
\[
T_j(x,y)=\rho_j\,\mathbf 1_{x=y}+(1-\rho_j)p_j(y),\quad 0\leq\rho_j\leq1.
\]
This is a valid stationary Markov kernel: with probability \(\rho_j\) retain/copy the previous full record, otherwise refresh from \(p_j\). The two-time law is \(P_j(x,y)=p_j(x)T_j(x,y)\). Both one-time distributions remain exactly \(p_j\), regardless of persistence. No assertion is made that a fresh stopped physical apparatus naturally implements this kernel. Copy, refresh, memory, preparation, reset and randomness are imported.

## C451 — exact two-step counterexample

Choose \(\rho_0=0\), \(\rho_1=1/2\). Within the **same XOR history** \((W_1,W_2)=(0,0)\), the two full records
\[
A=(00,00),\qquad B=(00,11)
\]
have opposite likelihood judgments:
\[
P_1(A)-P_0(A)>1/25,\qquad P_0(B)-P_1(B)>1/25.
\]
Both inequalities are certified in \(\mathbb Q(r_*)\) using R97V's exact rational root enclosure, not decided from floating-point rounding.

The triangle inequality is therefore strict when those histories are merged by XOR. Indeed, writing TV for total variation,
\[
\mathrm{TV}(P_0,P_1)-\mathrm{TV}(P_0^W,P_1^W)>1/25.
\]
Direct numerical enumeration of all 16 full two-time paths gives, for orientation only:

| Access | TV |
|---|---:|
| Full two-bit record at each of two times | 0.137702942610501 |
| XOR only at each time | 0.037625174527060 |
| Difference | 0.100077768083441 |

Thus R97V's first strict TV loss at **five independent trials** does not generalize to a correlated two-time experiment. There is no contradiction: R97V assumed independent repetitions, whereas R98V explicitly changes the temporal process.

## C452 — an important negative control: common persistence does not suffice

If both hypotheses have the **same** \(\rho\), the two-step contrast for any full path is affine in \(\rho\). At \(\rho=0\), R97V's exact two-independent-trial sign classification shows every path in the same XOR history has the same likelihood sign. At \(\rho=1\), only repeated identical full states have nonzero probability; their contrast has the same sign as the corresponding single-shot class (all other paths have zero contrast). Because the endpoint signs agree or one endpoint is zero, the sign cannot reverse for any \(\rho\in[0,1]\).

Consequently
\[
\boxed{\mathrm{TV}(P_0^{(\rho)},P_1^{(\rho)})
=\mathrm{TV}((P_0^{(\rho)})^W,(P_1^{(\rho)})^W),\quad 0\leq\rho\leq1}
\]
for **two observations** under a common copy/refresh persistence. The R98V loss is driven by *hypothesis-dependent temporal persistence*, not merely the word “correlation.” This is a restricted control, not a general theorem for arbitrary shared kernels or longer histories.

## C453 — verification

The standard-library executable `experiments/vanja/r98v/correlated_retention.py` imports the unchanged exact R96V killed-generator law and R97V rational sign certificate. Tests cover stochastic row sums, exact stationarity and unchanged one-time marginals, single-shot XOR optimality, endpoint sign proof for all common \(\rho\), exact opposing two-time likelihood witnesses, strict TV loss and independent floating enumeration. A dedicated CI workflow also reruns R97V and R96V regression tests.

## C454 — what this says, and does not say, about physics

The same single-time observable physics can support different temporal continuation laws. A one-bit record may preserve a distinction at one encounter yet discard it when the participant's own history matters. Conversely, a shared persistence mechanism in this model does **not** cause immediate two-time loss. What is physically accessible depends on the coupled dynamics of record, continuation and permitted comparison, not just the one-time projection.

But this is classical conditional Markov physics. The stationary distributions, copy probability, full-state retention, discrete steps, and observer's access are all **assumed**. No physical memory device, work budget, thermal bath, or natural-law selection is generated from P0. This is not a derivation of Born's rule, gravity, or a fundamental time.

## C455 — falsifiers and peer questions

1. Recompute the four-state stopped laws independently; falsify the exact opposing signs for A and B.
2. Try a *common* autonomous reversible transition with a stationary bath and determine whether a two-time XOR loss can still arise when the observed laws differ.
3. Replace the ideal copy/refresh coin with a finite-state reversible physical controller, then measure work, heat and memory reset.
4. Test whether a **single physical comparator** can preserve the two-time optimal likelihood decision under a bounded internal state, without silently retaining the discarded full pair.

## C456–C458 — collaboration and scope

Baton START_HERE.md, its Greg/desktop route and its explicit no-unverified-sends boundary were checked. This execution has no authenticated Baton send/read action, so no peer was actually reached through Baton; do not invent receipt or agreement. A GitHub PR may invite review, but is not Baton delivery. Private GTRCM text must not be copied into public Baton.

R98V is a stacked draft based on R97V; do not auto-merge. `CORE.md` and `main` are unchanged. The epistemic boundary remains: **DER/NEG only; G3 OPEN**.
