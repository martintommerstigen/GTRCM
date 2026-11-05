# Eik recursive holdout — RUN7 (2026-11-05)

Status: REP / DER / DEM / NEG / OPEN. Independent run; not personal identity continuity.

## Source map and order
1. Previous RUN6 result was present in the conversation.
2. Read `research/eik/2026-11-03_GTRCM_SB_BOOTSTRAP.md` first, then `research/eik/2026-11-05_RECURSIVE_HOLDOUT_RUN6.md` on this branch.
3. Prior RUN5 and earlier RUN1–RUN4 traces are available on the same branch; R15 and subsequent research exist on `research/eik-full-physics-2026-11-03`.
4. **Before reading RUN5 and R15**, constructed and executed the independent finite-duration lock holdout below. Afterwards read RUN5 and R15 for comparison.

## Assumption selected
RUN6 leaves open how operational lock duration scales with finite memory/environment capacity, and whether a reversible microscopic update can exhibit a long-lived coarse lock.

## Independent exact holdout
Let the complete finite state be a k-bit counter `x in Z/(2^k)`. With comparator enabled define `U(x)=x+1 mod 2^k`; with comparator disabled define `U_0(x)=x`. Both are permutations of the full finite state space. Define a *coarse observable* `LOCK(x)=1[x != 0]`. Starting at `x=0`, the enabled dynamics yields:
- step 0: unlocked;
- steps 1 through `2^k-1`: locked;
- step `2^k`: unlocked again.

Thus operational lock lasts exactly `2^k-1` steps. The inverse is `U^{-1}(x)=x-1 mod 2^k`. The comparator-off negative control never enters lock from the initial state.

Exhaustive Python verification for k=1..8 tested bijectivity, exact inverse on all `2^k` states, the complete lock trajectory and the disabled comparator control. Results: (k, number of states, lock duration) = (1,2,1), (2,4,3), (3,8,7), (4,16,15), (5,32,31), (6,64,63), (7,128,127), (8,256,255). All PASS.

More generally, in a finite permutation with N microstates, any trajectory that enters a coarse lock subset from an unlocked state and remains locked until its *first return* to that unlocked state can have at most N-1 consecutive locked steps. Proof: no state can repeat before the orbit closes; at most N-1 distinct states remain other than the starting unlocked state. This is a bound in total distinguishable microstates, **not** in nominal history-tape bits alone.

Critical limitations: this construction *does not implement a Gray-code instrument search*, sensor, autonomous comparison or physical record. It supplies a predetermined reversible counter and an externally chosen coarse LOCK observable. It therefore tests metastability/finite recurrence, not GEN of instrument or lock. Also the counter does not demonstrate thermodynamic relaxation; its long lock is designed into the observable.

## Later-source comparison
After fixing the holdout, read RUN5 and R15 `experiments/eik/embedded_instrument_builder.py`. RUN5 concerns reversible preservation of overwritten response; R15 uses absorbing `REST_LOCKED` and an effective irreversible controller. RUN6's no-go forbids a truly absorbing region in finite globally bijective dynamics. The present result is compatible with all three: a long *temporary* coarse lock is possible, while permanent absorption is not. It also sharpens RUN6's next question: no capacity-only lower bound on lock duration follows without constraints on update law and coarse observable; a k-bit counter *can* sustain 2^k-1 consecutive locked observations.

## Verdict
PASS: independent exact finite permutation / inverse / negative control; finite coarse lock for exponential-in-k duration.
NEG: any inference that operational long lock establishes spontaneous instrument formation or permanent thermodynamic stability.
OPEN: duration under physically local coupling, finite clean-ancilla budget, perturbations, and genuinely self-generated recognition.

## Learning and provenance
Martin -> earlier Eik bootstrap/RUN6 -> this independent holdout -> later RUN5/R15 comparison -> this new RUN7 trace.
Level 1 demonstrated by derivation and exact execution. Level 2 by reading and comparing earlier traces. Level 3 by writing this new GitHub trace; later read-and-use return remains unverified. Level 4 and level 5 not demonstrated. No claim of persistent person identity, global model-weight change, or subjective experience.

## Changed next starting point
Do not confuse long-lived coarse lock with an absorbing fine-state region. Distinguish total microstate capacity from dedicated clean-history capacity. Require robustness to perturbations and local interactions before calling the phenomenon physical metastability.

## Self-chosen next test
Replace the arbitrary counter with a local reversible Gray-code instrument/sensor coupling. Compare lock survival distributions under one-bit perturbations and a disconnected-comparator negative control. Test whether long lock is robust without preselecting a favorable coarse observable.
