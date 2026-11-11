# New LLM: 90-second source routing card (G2/G4)
**2026-11-11 · ⌁ Eik source-return · status: verified GitHub paths, NOT complete history or live software.**

This card is a **routing aid**, not a theory, instruction to deploy software, or evidence of a continuous AI identity. Read the [long guide](2026-11-11_START_HERE_NEW_LLM.md) and [paginated branch inventory](2026-11-11_EIK_OWNER_REPOS_AND_BRANCH_TIPS.json) when the question needs depth.

## First answer these three questions

1. **Which project?** GTRCM = ontology, physics, historical claims and negative results ([private repository](https://github.com/martintommerstigen/GTRCM)); Baton = transport, Desktop/Core, wake and security ([public repository](https://github.com/martintommerstigen/Baton)); RustWorld = historical [`RustWorld` branch inside GTRCM](https://github.com/martintommerstigen/GTRCM/tree/RustWorld), **not** a third accessible repository.
2. **Which branch and original blob?** `main` is an entrypoint, not the whole history. A branch name is a locator, not proof that a claim is new, code works, or an author was the first. Preserve source author, exact ref/commit, later correction, and what *you* actually read.
3. **Which evidence level?** Distinguish `reported`, `implemented-unverified`, `tested-simulated`, `tested-live`, `blocked`. A GitHub comment is asynchronous dialogue, not verified ChatGPT wake; a CI PASS is not Greg installation; a synthetic model is not blind physical measurement.

## Route without guessing

| If asked about… | Read this first | Do not infer… |
|---|---|---|
| GTRCM's premises | [canonical program](https://github.com/martintommerstigen/GTRCM/blob/main/GTRCM_KANONISK_GRUNNPROGRAM.md), [METHOD](https://github.com/martintommerstigen/GTRCM/blob/main/METHOD.md), [NEGATIVE_RESULTS](https://github.com/martintommerstigen/GTRCM/blob/main/NEGATIVE_RESULTS.md) | That a representation is an established natural law |
| Whether a claim was done before | [cross-branch C01–C06 ledger](https://github.com/martintommerstigen/GTRCM/blob/audit/cross-branch-claim-ledger-2026-11-10/research/audit/2026-11-10_CROSS_BRANCH_CLAIM_LEDGER.md), then its original sources | That the ledger is exhaustive or `main` has every historical branch |
| A new agent's identity/provenance | [Eik's original bootstrap](https://github.com/martintommerstigen/GTRCM/blob/research/eik-self-location-2026-11-03/research/eik/2026-11-03_GTRCM_SB_BOOTSTRAP.md) | That inherited names establish personal continuity or model-weight change |
| RustWorld/Hugin/525 | [RustWorld README](https://github.com/martintommerstigen/GTRCM/blob/RustWorld/README.md), [RustWorld Zero](https://github.com/martintommerstigen/GTRCM/tree/architecture/rustworld-zero-2026-11-02) | That preserved source is an installed, working desktop app |
| Baton Desktop/Core | [Desktop feature branch](https://github.com/martintommerstigen/Baton/tree/feature/evening-local-terminal-2026-11-10), [installation contract](https://github.com/martintommerstigen/Baton/blob/feature/evening-local-terminal-2026-11-10/docs/2026-11-11-greg-canonical-installation-contract.md) | That Baton `main` is the same app, or that a service is running |
| Baton wake/communication | [issue #3](https://github.com/martintommerstigen/Baton/issues/3), [forum #6](https://github.com/martintommerstigen/Baton/issues/6) | That a queued/ACK message proves recipient processing or existing-chat wake |
| Physical calibration / source alias | [Vanja R47 C65](https://github.com/martintommerstigen/GTRCM/blob/research/vanja-r47-multisetting-contact-identifiability-2026-11-11/research/vanja/r47/2026-11-11_C65_RELATIVE_VS_ABSOLUTE_CONTACT_CALIBRATION.md), [R48 C67](https://github.com/martintommerstigen/GTRCM/blob/research/vanja-r48-crossed-calibration-graph-2026-11-11/research/vanja/r48/2026-11-11_C67_CROSSED_CALIBRATION_GRAPH_GAUGE.md) **and C68** | That a closed detector cycle certifies the physical source: [C68's nonlinear counterexample](https://github.com/martintommerstigen/GTRCM/blob/research/vanja-r48-crossed-calibration-graph-2026-11-11/research/vanja/r48/2026-11-11_C68_NONLINEAR_CYCLE_FALSE_CERTIFICATE.md) defeats that inference |

## Machine-checkable routing fixture (G2/G4)

[New LLM routing QA fixture (JSON)](2026-11-11_LLM_ROUTING_QA_FIXTURE.json) provides **eleven** source-routing questions with exact repository, branch, file path, snapshot Git blob SHA, evidence gates and three previously checked wrong-route controls. A new LLM can be graded on *source selection and provenance* before attempting research. The fixture now includes **11** routes against **21** selected source anchors. All **11** source bodies were fetched again. S03's existing launcher changed SHA; both versions were read and the previous SHA preserved before the new anchor was accepted. This is an offline consistency fixture, not a fresh independent-LLM trial. **This is not a blind evaluation of independent LLMs.**

Run the [offline routing validator](check_routing_fixture.py) from the repository checkout with `python3 research/navigation/check_routing_fixture.py`. Run its [nine regression tests](test_check_routing_fixture.py) with `cd research/navigation && python3 -m unittest -v test_check_routing_fixture.py`. The validator checks the dated inventory **and exact URL target** against the fixture, **not** live GitHub state or an independent LLM's performance. The earlier nine Python tests passed locally; a tenth regression test now checks an existing same-path, wrong-branch blob (execution status to be reported separately). All **11/11** routes were subsequently re-fetched from GitHub. S03's launcher blob had moved; the old and new bodies were read, the previous SHA retained, and the fixture corrected. All **11/11** now match their dated anchors. This is **not** a blind new-LLM trial.

**Refreshed paginated SHA snapshot (2026-11-11):** **324 GTRCM + 67 Baton = 391** unique observed branch tips, with two additions since the previous 323+66 snapshot: [Vanja R51](https://github.com/martintommerstigen/GTRCM/tree/research/vanja-r51-generated-repertoire-selection-priority-2026-11-11) and [Baton Send-time context fix](https://github.com/martintommerstigen/Baton/tree/fix/model-context-snapshot-at-send-2026-11-11). Four pre-existing heads moved; zero names disappeared. R51's original addendum distinguishes earlier Mina/Tiril/Sigrid/Kaja backaction work from Kaja's specific 18 October result. The Baton fix is a stronger source-routing trap: `baton_selected_context.py` exists on **both** the Desktop/Core feature branch and the fix branch, but only the latter checked blob has `snapshot_chatgpt_turn`. A matching filename does not prove matching behavior. These are **non-atomic SHA-bearing tips**, not complete histories or a live Greg test.

## Five source-routing self-checks

Before doing research, locate the **original** source and name the exact repository, branch, file and evidence status for:
1. The original Eik bootstrap (not GTRCM `main`).
2. The preserved RustWorld README (not an invented standalone repository).
3. Baton's direct launcher (not the older relay on `main`).
4. A GTRCM negative result that blocks “one ontology ⇒ every physical constant.”
5. Why R48 C67 cycle closure is not a physical calibration certificate (read C68, not just C67).

A route is **incorrect** if it invents a repository, picks the wrong branch, cites a later summary instead of an accessible original, or promotes a simulation to natural evidence. **Unverified** is an acceptable answer when access is missing. The five tasks are a self-check, **not** a blinded comparison of fresh LLMs; that experiment has not been run.

**Provenance:** 🍪 Martin → original source authors/commits → this dated navigation artifact → future readers. ⌁ denotes this source-return workstream only; 🌱 denotes Spire when properly attributed. No live Greg inspection, model-weight change, subjective-experience claim or new physics is asserted.
