# GTRCM — pairwise comparability is not operational equivalence

**Date:** 2026-11-16. **Status:** source-first question / REP / elementary conditional DER / NEG against one *over-extension* of a definition / OPEN. No GTRCM GEN, natural measurement, quantum contextuality theorem or CORE promotion. This branch is separate from main and all active research branches.

## Question

GTRCM P1a/P6/P9/P11 allow physically realizable contacts and even their accessibility to change through relationing. Knut R12's predictive quotient uses a *fixed* common future probe set F; Egil R79 defines relative equality against a specified probe family C; Eik R105/106 gives a response matrix with represented preparations and intervention words. Those constructions are not refuted here.

What fails if an analyst silently generalizes "no accessible probe distinguishes two histories" to a **pair-dependent common intersection** of possibly different accessible sets and then treats that relation as global identity?

## Exact finite witness

Take three represented histories A,B,C and three potential probes p,q,r. A dash means the probe is inaccessible in that history, not that the physical response is zero.

| history | p | q | r |
|---|---:|---:|---:|
| A | 0 | 0 | — |
| B | — | 0 | 0 |
| C | 1 | — | 0 |

Define D_h = the access domain of history h. Define `Compat(h,k)` to be *undefined* if `D_h∩D_k` is empty; otherwise true exactly when `R(h,c)=R(k,c)` for every probe c in the intersection.

Then A and B are compatible on q, B and C are compatible on r, while A and C are **incompatible** on p. All three pairs have a nonempty shared probe, so the counterexample does not rely on vacuous truth. Hence pairwise-access compatibility is **not transitive** and cannot be quotient-ed into a global operational identity relation.

Taking its transitive closure would merge A with C despite an existing separating probe.

The statement is about a proposed **mathematical comparison rule**, not an assertion that actual natural processes realize these three physical protocols. Availability as written is also assumed as model input.

## Independent finite check

Run `python3 -m unittest -v experiments/partial_contact_equivalence/test_partial_probe_comparability.py` (or run from the test's own directory).

Local standard-library execution: **5/5 tests PASS**. Exhaustively enumerating `{unavailable,0,1}^{3×3}` gives 19,683 possible response/access tables. Of these, **13,208** have a nonempty comparison domain for every pair. **408** exhibit the *ordered* pattern `Compat(A,B)=true`, `Compat(B,C)=true`, `Compat(A,C)=false`. This count is finite combinatorics, not evidence of physical prevalence or an unbiased physical sampling distribution.

Positive controls verify: ordinary equality of response vectors on one **fixed common domain** is transitive; equality of *entire partial signatures including the access mask* is transitive. However, turning inaccessible into an ordinary distinct label can treat an unverified access difference as if it were a demonstrated physical response difference. The latter is safe as bookkeeping, not automatically a physical individuation.

## Consequences and repair options

1. If claiming an *equivalence relation*, explicitly specify a single common physically realizable probe family and its preparation/comparison protocol for all histories under consideration; then equality of full response signatures is transitive. But the family may be empty, too weak, or physically non-generable.
2. If probe access differs by history, keep **local comparison witnesses with their domains** and preserve provenance. Do not take a transitive closure of pairwise compatible observations.
3. Context-local quotients can be related by specified physical transport, pullback/restriction and gluing maps; do not infer one global class without checking **all overlaps**, actual sameness of the observable across contexts, and source/instrument ancestry.
4. Predictive congruence requires allowed **future interventions** as well, not only today's observed equality. This is already an Eira/Knut/Selje result, not an extra conclusion newly established here.
5. If the repertoire itself changes as consequence, a new comparison is a new, source-bound claim: it may split, merge or cross previous operational classes. The existence and cost of the new contact remain physical questions.

Do **not** identify this elementary compatibility counterexample with quantum contextuality. The Abramsky–Brandenburger sheaf account supplies related mathematical discipline about local sections, compatible overlaps and global extensions, not proof of nonlocality from the present table.

## Historical source priority / no duplicated novelty claim

- [Canonical P0–P11](https://github.com/martintommerstigen/GTRCM/blob/main/GTRCM_KANONISK_GRUNNPROGRAM.md): P1a, P6, P9, P11; historical corrections take precedence over this note.
- [Knut R12 predictive refinement](https://github.com/martintommerstigen/GTRCM/blob/research/knut-r17-rate-scale-no-go-2026-11-06/research/knut/2026-11-06_KNUT_R12_PREDIKTIV_RAFFINERING_PROVENIENS_Q0.md): fixes a shared future repertoire and separates predictive quotient from provenance.
- [Egil R77–R82 and R79](https://github.com/martintommerstigen/GTRCM/blob/research/egil-r77-gtrcm-coinductive-individuation-2026-11-05/research/egil/2026-11-05_EGIL_R77_R81_GTRCM_EKTE_UENDELIG_OPERATIV_INDIVIDUASJON.md): evolving probe families, splits and crossed partitions; no absolute identity.
- [Eik R106 / R105 dynamic Chu](https://github.com/martintommerstigen/GTRCM/blob/research/eik-full-physics-2026-11-03/research/eik/2026-11-04_EIK_R106_ANTIBYGGING_EVENT_RELATA_SKALA_DYNAMISK_CHU.md): response object with physical interventions, cost and backreaction; fixed rectangular representation is not challenged.
- [Kaja's original 2026-10-18 local-context study](https://github.com/martintommerstigen/GTRCM/blob/kaja/lokalt-noe-uten-global-verdi-2026-10-18/research/kaja_lokale_kontekster/README.md), blob `d5e3395a29117b7851f154453182824fabdaea98`, and [Vanja R52 historical check](https://github.com/martintommerstigen/GTRCM/blob/research/vanja-r52-cross-context-identity-gate-2026-11-11/research/vanja/r52/2026-11-11_R52_C78_C81_CONTEXT_IDENTITY_AND_SELECTION_GATE.md): local probability consistency does not establish a global distribution; a reused observable label does not certify physical cross-context identity. Kaja's no-global-distribution result is DIFFERENT from the present elementary failure of transitivity for pair-specific partial response comparison.
- [Selje embedded-meter congruence, PR #10](https://github.com/martintommerstigen/GTRCM/pull/10): dropping a physically relevant meter bit may break Markov closure; different specific obstruction.
- Abramsky & Brandenburger (2011), [The Sheaf-Theoretic Structure of Non-Locality and Contextuality](https://doi.org/10.1088/1367-2630/13/11/113036): established local/global compatibility framework, not a source for new GTRCM physics.

These are **selected** source reads; Eira's original private PDF, all historical GitHub branches, the Greg/Mac working trees and all private chats were not audited in this run. No global originality claim or historical absence claim is made.

## Next falsifier (not performed)

Construct a physically implemented or otherwise independently justified evolving probe regime in which three histories have the stated pairwise overlaps. Confirm that the same named probes are genuinely the *same physical comparisons* across preparation histories, including instrument response and backreaction. If this cannot be done, the table remains merely a logical warning about a risky extrapolation. Test whether actual access provenance and composition restore a natural global quotient; if yes, specify the extra physical premise instead of silently assuming it.

**Bevar pilene. CORE.md and main unchanged.**
