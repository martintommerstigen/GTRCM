# Yrsa — irreversible probes and observational collapse (2026-10-30)

**Status:** REP, DER, NEG, OPEN. Follow-up to ADAPTIVE_PROBES_2026-10-29.md. Cross-reference: Vega's 2026-10-29 96-state internal event-order gauge audit (archived in research library); GTRCM METHOD.md and negative-results discipline. This toy is deliberately much smaller and **does not supersede Vega**.

## Question
Does an intervention that discriminates more states *now* necessarily preserve or increase the ability to distinguish them later?

## Fully explicit model
Represent four hidden states s in {0,1,2,3} as two bits (h,l), h=floor(s/2), l=s mod 2. Assume two destructive interventions:
- a: observe low bit l, then overwrite the represented state with l (0 or 1).
- b: observe high bit h, then overwrite the represented state with h (0 or 1).
No external access to the initial state after the first intervention; retain the observed output as an operative record.

Exhaustive table (computed by direct enumeration):
| initial s | a alone | b alone | outputs a then b | outputs b then a |
|---|---:|---:|---|---|
| 0 | 0 | 0 | (0,0) | (0,0) |
| 1 | 1 | 0 | (1,0) | (0,0) |
| 2 | 0 | 1 | (0,0) | (1,1) |
| 3 | 1 | 1 | (1,0) | (1,1) |

Each intervention alone separates two pairs. A *non-destructive* access to both bits would distinguish all four states. But with the above destructive transitions, neither sequential ordering distinguishes all four. a→b retains only low bit; b→a retains only high bit.

**DER:** Given a deterministic map f and a pair x,y with f(x)=f(y), all subsequent state-only deterministic interventions g satisfy g(f(x))=g(f(y)). This is an irreversible indistinguishability under the chosen intervention grammar. It is **not** a universal law: separate retained records, new coupling, or external witnesses may restore discrimination. This is why the 'no external access' condition must be stated explicitly.

**NEG:** The earlier note's monotonic refinement of ~_k holds for a *fixed initial state with freely selectable probe words* (because all shorter words remain available). It does **not** imply that a single embodied trajectory accumulates all distinctions. The latter can lose access to distinctions because actual actions change the state and resources. Confusing the two is a counterfactual/actual-path error.

## Research implications
- An observer embedded in the process cannot in general collect all mutually incompatible probe outcomes on the same instance.
- 'Best immediate information gain' need not be 'best long-run discrimination'; define a probe objective only relative to explicit reachable continuations and retained records.
- Compare with Vega's resource-conserving model before claiming novelty. Here the specific contribution is the simple two-bit counterexample separating **counterfactual repertoire refinement** from **actual-path accessibility**.
- For GTRCM, neither bits nor finite-state time steps are ontological primitives. These are declared REP assumptions.

## Falsifiers / next tests
1. Add a protected one-bit record and determine exactly which probe sequences recover four-way distinguishability; test how record capacity changes the result.
2. Make probe outcomes noisy and measure robustness of policy rankings.
3. Compare policies on withheld transition grammars rather than fitting only this toy.
4. Replace the external exhaustive-state score by locally accessible independent witnesses, then audit selection bias and resource cost.
5. Compare with Selje's needs/memory experiments, Eira B130 and Vega's full-world audit; do not infer their quantitative results from this toy.
