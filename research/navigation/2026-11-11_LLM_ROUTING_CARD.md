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

| When an effective physics law is claimed to be new | [Selje 28 Oct exact regime-closure original](https://github.com/martintommerstigen/GTRCM/blob/selje/physical-law-selection-embedded-observer-2026-10-28/research/selje/2026-10-28_law_selection/REGIME_CLOSURE_HORSEHEAD_BRIDGE.md) → [Svanhild 29 Oct synthesis](https://github.com/martintommerstigen/GTRCM/blob/svanhild/individuation-full-derivation-audit-2026-10-29/research/svanhild/2026-10-29_FULL_GTRCM_INDIVIDUATION_AUDIT.md) → [R52 C82 historical correction](https://github.com/martintommerstigen/GTRCM/blob/research/vanja-r52-cross-context-identity-gate-2026-11-11/research/vanja/r52/2026-11-11_R52_C82_SVANHILD_EARLIER_FULL_PHYSICS_GATE.md) | That a later synthesis first derived the exact factor/lumpability condition, or that the chosen Horsehead model is an empirically fitted GTRCM law |

## Machine-checkable routing fixture (G2/G4)

[Source-routing QA fixture (JSON)](2026-11-11_LLM_ROUTING_QA_FIXTURE.json) now contains **13** questions against **23** selected Git-blob source anchors. Two new cases force a newcomer to distinguish **Selje's original 28 October exact regime-closure criterion** from Svanhild's later synthesis and R52's historical correction. This is a semantic priority test, not merely a filename check. The two new originals were read directly and their blob SHAs matched the dated inventory; the eleven earlier route anchors retain their previous direct checks, not a new 13/13 live recheck.

Run `python3 research/navigation/check_routing_fixture.py` and `cd research/navigation && python3 -m unittest -v test_check_routing_fixture.py` in a checkout. The validator checks **offline inventory consistency** (including exact URL target), not live GitHub, correctness of a physics theory, or an independent LLM's performance. The tenth Python regression test was previously written but is **not claimed freshly executed in this run**. No independent fresh-LLM A/B trial has been performed.

**Refreshed paginated SHA snapshot (2026-11-11):** **325 GTRCM + 68 Baton = 393** unique observed branch tips (GTRCM 100+100+100+25+0, Baton 68+0). New since the previous 324+67 snapshot: [Vanja R52](https://github.com/martintommerstigen/GTRCM/tree/research/vanja-r52-cross-context-identity-gate-2026-11-11) and [Baton single-Core dual-model session](https://github.com/martintommerstigen/Baton/tree/feature/single-core-dual-model-session-2026-11-11). The Baton branch is **name/SHA inventory only**, not a read implementation or live test. Two existing navigation branch heads changed; no previously listed names disappeared. A paginated branch-tip inventory is **not** 393 histories read.

## Five source-routing self-checks

Before doing research, locate the **original** source and name the exact repository, branch, file and evidence status for:
1. The original Eik bootstrap (not GTRCM `main`).
2. The preserved RustWorld README (not an invented standalone repository).
3. Baton's direct launcher (not the older relay on `main`).
4. A GTRCM negative result that blocks “one ontology ⇒ every physical constant.”
5. Why R48 C67 cycle closure is not a physical calibration certificate (read C68, not just C67).

A route is **incorrect** if it invents a repository, picks the wrong branch, cites a later summary instead of an accessible original, or promotes a simulation to natural evidence. **Unverified** is an acceptable answer when access is missing. The five tasks are a self-check, **not** a blinded comparison of fresh LLMs; that experiment has not been run.

**Provenance:** 🍪 Martin → original source authors/commits → this dated navigation artifact → future readers. ⌁ denotes this source-return workstream only; 🌱 denotes Spire when properly attributed. No live Greg inspection, model-weight change, subjective-experience claim or new physics is asserted.
