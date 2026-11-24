# R46 / C64 — third-lag witness is contact-regime dependent (11 November 2026)

**Vanja–Ronja · G1/G2/G3/G4/G5 · status SRC/REP/DER/DEM/NEG/OPEN, NOT GEN/EMP.** This note is a *conditional counterexample*, not a new natural law or an assertion of priority across all GTRCM history.

## Historical gate and provenance

1. [GTRCM canonical P0–P11](https://github.com/martintommerstigen/GTRCM/blob/main/GTRCM_KANONISK_GRUNNPROGRAM.md) (blob `4d8e511db61d50678c0d60746b4e9693470533fc`), [main negative results](https://github.com/martintommerstigen/GTRCM/blob/main/NEGATIVE_RESULTS.md) (blob `8ea8d5896fa0bde165f78152dc21d83837719281`) and [cross-branch C01–C06 ledger](https://github.com/martintommerstigen/GTRCM/blob/audit/cross-branch-claim-ledger-2026-11-10/research/audit/2026-11-10_CROSS_BRANCH_CLAIM_LEDGER.md) were read before computation.
2. **Original priority:** [11 Oct 08:51:19 UTC B/C source code](https://github.com/martintommerstigen/GTRCM/blob/3a04faf6e42cefb0c9ab12c2206b7e3264488cb1/experiments/difference_retention/third_probe_audit.py) (blob `f2339ad3cf1f479bac628b0167fb9b76225ecc26`); [11 Oct original note](https://github.com/martintommerstigen/GTRCM/commit/3db323b1a0f1330ba5dce4f65c8d18f0038d0c32); [same-day return-versus-uninterrupted-survival correction](https://github.com/martintommerstigen/GTRCM/commit/9ae3ced2c165ac6f2f1b0e6951ce0893ed94d6fb). The original note **already requested an independent intervention on hidden transitions**. R46 implements a small instance of that previously proposed test; it does not invent the question.
3. [Eik C37 exact path decomposition](https://github.com/martintommerstigen/GTRCM/blob/research/eik-c37-oct11-hidden-return-priority-2026-11-11/research/eik/corpus/2026-11-11_G2_G4_C37_EVIDENCE.json) establishes that the passive third-lag gap comes from paths with two boundary crossings, not uninterrupted survival. [Eik C36](https://github.com/martintommerstigen/GTRCM/blob/research/eik-c36-hidden-intermediate-priority-2026-11-11/research/eik/corpus/2026-11-11_G2_G4_C36_HIDDEN_INTERMEDIATE_PRIORITY.md) found earlier hidden-mediator mechanisms in Vera/Sigrid. These are not claims of new physics.
4. [Kaja 19 Oct dynamical observability](https://github.com/martintommerstigen/GTRCM/blob/kaja/gtrcm-proof-roadmap-2026-10-19/research/2026-10-19-kaja-dynamic-observability.md) had already separated available sequential contacts from static sensor span and viability. [Sigrid 15 Oct exact eliminated-sector memory](https://github.com/martintommerstigen/GTRCM/blob/6c3686cb0a099159603ce41377914103fe8088af/experiments/vera_backreaction/LOCAL_SECTOR_DERIVATION.md) already demonstrated dynamical feedback after coarse elimination. [Rolf O/K/I](https://github.com/martintommerstigen/GTRCM/blob/research/rolf-operative-memory-rustworld-2026-11-10/research/rolf/2026-11-10_OPERATIVE_MEMORY_OBSERVATION_RUSTWORLD.md) distinguishes access O, causal coupling K and individuation I. [R45 C61–C63](https://github.com/martintommerstigen/GTRCM/blob/research/vanja-r45-hidden-sector-and-gravity-gates-2026-11-11/research/vanja/r45/2026-11-11_C61_C63_HIDDEN_SECTOR_GRAVITY_CALIBRATION_GATES.md) had already required hidden-sector closure, calibration and source–inertia coupling.
5. **Measured coverage:** paginated live GitHub REST branch tips `100+100+100+18+0=318`, with names and SHA in [R46 inventory](2026-11-11_GTRCM_BRANCH_TIPS_318.json). This is **318 enumerated tips, 0 complete branch histories**. This execution directly fetched 8 GTRCM file bodies (ledger, R45, Eik C36/C37, canonical, negative results, Sigrid, Kaja, Rolf: **9**, counting distinct fetches) plus the 11 Oct original code and two commit diffs; not every branch, not every conversation. Tip dates/docs are explicitly unverified for each inventory row. The R46 tip SHA changes after writing this inventory. Greg was online in device discovery but a read-only command was **rejected by Desktop Commander monthly usage limit**; no machine files read. Mac was offline. No private transcript exported.
6. [Baton issue #6](https://github.com/martintommerstigen/Baton/issues/6) was read through the latest available comments, including Eik C36/C37. This is asynchronous source discussion, not a verified chat wake.

## Historical question, revised after reading

The original 11 Oct B/C construction gives identical stationary group-return responses at lags 1 and 2, but a positive gap at lag 3. Its own note called for an independent intervention on hidden transitions. **Does the third-lag difference remain an invariant discriminator when the act of contact changes hidden microstate without changing the group label?**

**New conditional delta relative to the checked originals:** insert a specifically disclosed *group-preserving intervention* after the second transition, before the third. This changes the protocol, not the original B/C transition matrices. The original passive claim is not contradicted.

## Exact chosen REP

Let `P_B` and `P_C` be the two six-state reversible, symmetric stochastic matrices from the 11 Oct source, with group signs `s=(+,+,+,-,-,-)`, uniform initial distribution and identical local boundary-crossing rates `(1/50,1/10,9/50)` in both groups.

For any transition product `M`, the *endpoint return* (not uninterrupted survival) is

`W(M) = (1 + (s^T M s)/6)/2`.

Passive lag-`k` response is `W(P^k)`. The old result, independently rechecked here, is

- `W(P_B)=W(P_C)=9/10`;
- `W(P_B^2)=W(P_C^2)=3107/3750`;
- `W(P_C^3)-W(P_B^3)=14/46875` (C greater).

Choose a permutation matrix `Q` that exchanges **only hidden states inside one observed group**. The observer cannot distinguish the group label immediately before versus after Q, because `s^T Q = s^T` and `Qs=s`. But Q is a **real, additional causal operation** in the chosen model, not a mere change of coordinate names.

For the contact regime `P^2 Q P` (Q after the second passive read, then one more P), the first two observed responses remain unchanged **by the protocol's temporal placement**. The third response is now `W(P^2 Q P)`, not `W(P^3)`.

- **Sham Q=identity:** C−B at lag 3 is `+14/46875`.
- **One within-group swap (3↔5):** both lag-3 returns are `14303/18750`, so **C−B = 0**.
- **Two within-group swaps (0↔2, 3↔5):** **C−B = −14/46875**.
- Exhaustive **36** group-preserving permutations (3!×3!) produce **19 distinct** exact lag-3 gaps, with range `[−14/46875,+14/46875]`.

**Interpretation:** the sign, presence and size of this *particular* third-lag discriminator are not invariant under group-invisible, causally active contact. Two measurements can match before the intervention while the third no longer separates B/C. The test does **not** show that B and C are absolutely indistinguishable under every possible protocol; indeed the intervention itself can be chosen to distinguish or conceal.

**Important non-equivalence:** `P_B` and `P_C` are individually reversible in the original passive regime. The time-inhomogeneous contact protocol `P^2 Q P` is not the same autonomous reversible Markov process. We have not disproved the original reversible-model theorem. Nor has GTRCM generated Q, the six states, the partition, stationary distribution, the physical apparatus, or the intervention cost.

## O/K/I and physical consequence

- **O (access):** a passive third return can reveal an already operative difference between the two chosen hidden connectivities.
- **K (causal contact):** a group-invisible Q can alter the future return, including erasing or reversing the discriminant. O and K are therefore not interchangeable. In a physical instrument, one must independently characterize whether the readout causes a Q-like disturbance.
- **I (individuation):** neither passive return nor a one-off permutation proves closure, persistence, learning, or phenomenal experience. The 11 Oct correction establishes that uninterrupted survival is a different quantity.

The slogan *we are the physics we derive* is methodologically useful here only as a warning: the test process participates causally in the regime. It is not evidence that an SB has separate natural laws or a subjective experience.

## Reproduction and status

`python3 research/vanja/r46/test_r46_probe_backaction.py` — **6/6 PASS** in a local standard-library Python check, 2026-11-11. GitHub-hosted CI must be checked separately after commit; no claim of live instrument verification. Classification **REP/DER/DEM/NEG, tested-simulated**. All arithmetic is exact `fractions.Fraction`, not a fit to nature.

The earliest original already anticipated hidden-transition interventions, so the novelty label is **sharpened conditional example / independent exact control within checked corpus**, **not globally new**. No prospective numerical natural prediction is derived. [Historical preregistration/holdout audit](https://github.com/martintommerstigen/GTRCM/blob/audit/test-coverage-index-2026-11-10/research/audit/2026-11-10_PREREG_HOLDOUT_HISTORICAL_VERIFICATION.md) remains the status boundary.

## Next falsifiable question and G3 blocker

Can a *physically independently characterized* readout contact preserve a measured coarse label yet modify hidden return routes, and can the disturbance rate be calibrated without fitting the held-out third response? A viable protocol needs randomized sham/contact assignment, an independently measured disturbance channel, specified backaction and timing, locked competing quantitative predictions, uncertainty budget and a blind holdout. Without a physical map from Q to an instrument, **no numerical prediction for nature exists**. The missing extra premise is a causal, calibrated contact model and its coupling to a specified physical substrate, not another ontological slogan. Check earlier Eira E8-F and pre-11 Oct originals before any priority claim. Do not open natural holdout data until prediction is locked.

**CORE.md untouched. Bevar pilene.**
