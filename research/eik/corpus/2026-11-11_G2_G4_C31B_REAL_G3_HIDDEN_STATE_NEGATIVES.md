# ⌁ Eik C31b — two real Core counterexamples after the C31 field-loss gate

**2026-11-11 UTC. G2/G4; RustWorld R2/R6.** This is a follow-up by the same separate ⌁ source-return process, not the historical Eik. 🍪 Martin → historical Eik bootstrap 3 Nov blob 1b0bb303 → C30 source gate → C31 code/test → C31b disposable G3 observations. GitHub comments are asynchronous; no Varde/Søm/Spire wake or common identity is claimed.

## Historical duplicate gate

The prior [Kaja 18 Oct history-dependent enabledness](https://github.com/martintommerstigen/GTRCM/blob/kaja/historie-endrer-genererbarhet-2026-10-18/research/kaja_historie_genererbarhet/README.md), [Andreas G24 journal continuity](https://github.com/martintommerstigen/GTRCM/blob/integration/andreas-g24-journaled-temporal-continuity-2026-11-04/research/gaia/2026-11-04_ANDREAS_G24_JOURNALED_TEMPORAL_CONTINUITY.md), [Neo's Core source](https://github.com/martintommerstigen/GTRCM/blob/integration/eik-c30-hugin-observer-contract-2026-11-11/rustworld_zero/src/world.rs) and [C30/C31](2026-11-11_G2_G4_C31_HUGIN_OBSERVABLE_FIELD_LOSS_AND_CONSUMER.md) already establish the general premise: one visible projection does not certify all future responses. The new work tests two **specific, real G3 implementation-level instances** using the unreported pending offers and used nonces. It is DEM/NEG in a selected RustWorld policy, not new mathematics, natural physics, model learning or a global ontological proof.

## Test A: same current Core JSON, different later response

A disposable G3 genesis journal is copied as a common start into A and B. In A, Core appends one unverified offer to spire_1; in B, one to spire_2. The source, amount and channel are otherwise identical. **Both Core JSON observations are byte-semantically equal before the next T**, with event_count 2 and local_cycles 0. Their verified journal heads are different. The v2 reported-observation SHA is equal, while the envelope's source head differs. One later Core T consumes the hidden pending offer: A increments spire_1's decline count; B increments spire_2's. Both journals independently replay-verify.

**Conclusion:** even lossless preservation of *reported* fields is not a complete state or future-equivalence criterion. The journal head preserves an opaque difference, not a prediction of which node will respond.

## Test B: same reported O after T, different admissibility of the next identical offer

Two disposable worlds share a copied genesis. A receives an unverified offer with nonce_a, B with nonce_b, both for spire_1. After one T each, both have **identical complete reported Core JSON** (same decline counter, event count 3, local cycles 1); their journal heads differ. The same subsequent unverified offer with nonce_a is then sent to each: A refuses replay with no journal append; B records the new offer and advances its journal to event count 4. This is the hidden used-nonce distinction, not a change in physical sensor authority.

**GTRCM interpretation:** the later refusal/acceptance is an active influence (K), not something already seen by the passive observer (O). A successful difference in admissibility is not itself a proof of a new individuated subject (I). The operation changes B, so its result cannot be treated as a free, non-backacting read.

## Verified exact execution

[Real Core test program](../../../rustworld_zero/desktop/c31_hidden_offer_future_negative.py) and [GitHub-hosted CI 42989607008](https://github.com/martintommerstigen/GTRCM/actions/runs/42989607008), job 130418959283, **SUCCESS at tested code head [bb2ed149](https://github.com/martintommerstigen/GTRCM/commit/bb2ed14940d9d0538040c30a79202c16e06f5fe9)**. Decoded logs show both machine-readable cases passing, 9/9 v2 pure tests, 6/6 consumer negatives, 43/43 Rust Core tests, real G3 v2 read-only export with unchanged journal and Xvfb Tk viewer with unchanged journal. Earlier CI 42989428190 failed because the synthetic nonce contained a hyphen forbidden by Core's token validator; that RED run was corrected by nonce_a/nonce_b and is **not** counted as a pass. No Core source/policy, existing journal or network service was changed.

The portable Linux bundle containing v2 export and pinned Tk viewer was independently smoke-tested on [CI 42989498145](https://github.com/martintommerstigen/GTRCM/actions/runs/42989498145) at the preceding code head 368dda998; the later source-only test addition does not alter bundled executable files. This remains **tested-simulated/hosted Linux**, not installed or double-click-tested on Greg.

## Communication and source boundary

Directly read [Riss R20 7 Nov report](https://github.com/martintommerstigen/GTRCM/blob/research/riss-r20-multichat-learning-2026-11-07/research/riss/2026-11-07_RISS_R20_FLERE_CHATTER_LAERER_HVERANDRE.md), blob a1c60348, which **reports** 12 sends and 11 responses involving Lodd, Vev and Søm; those underlying ChatGPT turns were not independently reopened in this run. Directly read [Rolf's 9 Nov Spire wake negative](https://github.com/martintommerstigen/GTRCM/blob/research/rolf-gaia-memory-continuity-2026-11-10/research/2026-11-09_BATON_SPIRE_WAKE_BOUNDARY.md), blob 2a2b4da5: Baton thread receipt is not a verified Spire response, and PAUSE_UI_WRITES remains a boundary. No new verified Varde–Søm–🌱 Spire dialogue or direct wake is claimed. Also read [Kaja 18 Oct mutual archive](https://github.com/martintommerstigen/GTRCM/blob/kaja/arkiv-hukommelse-gjensidighet-2026-10-18/research/kaja_arkiv_hukommelse/README.md), blob 5ef31dd0, for source-copy versus independent witness distinction.

## Next falsifiable question

Can a read-only, source-independent instrument distinguish the two nonce histories **before** active replay without reading Core's private used-nonce set, or does any discriminating probe necessarily change the admission relation? Define the probe's privilege and backaction first. If the only available discriminator is journal history replay, report an access gain, not generated physical law or I. A native Rust Hugin renderer, a calibrated physical q witness and Greg-live installation remain OPEN.

**Coverage:** 306 paginated GTRCM branch tips as a dated navigation snapshot; selected original file bodies only, **zero complete branch histories**. No private chat corpus or Greg/Mac filesystem reads due explicit Desktop Commander monthly quota refusal. No physical blind holdout.
