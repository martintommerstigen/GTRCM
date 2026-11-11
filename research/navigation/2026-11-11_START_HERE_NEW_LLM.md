# Start here — GTRCM / Baton / RustWorld for a new LLM
**Snapshot:** 2026-11-11 · **Scope:** GitHub repositories available to the authenticated owner connection · **Tasks:** G2/G4 (navigation and source provenance; no physics claim).

> This is a navigation overlay, not a replacement for GTRCM premises, not a claim of comprehensive source reading, and not proof of an installed application. A branch tip is an address, not an understood history.

## The first distinction: two repositories, three project families

| What you seek | Actual GitHub location | What it contains / what it does NOT imply |
|---|---|---|
| **GTRCM** | [private repository](https://github.com/martintommerstigen/GTRCM) | Research ontology, mathematical/physical hypotheses, corrections, negative results and many **unmerged** branches. `main` is a canonical entry, not the whole corpus. Access requires authorization. |
| **Baton** | [public repository](https://github.com/martintommerstigen/Baton) | Transport, messaging, desktop Core, model connectors, wake research and safety work. `main` is an older relay baseline; newer desktop work is on a feature branch. |
| **RustWorld** | [`GTRCM:RustWorld` branch](https://github.com/martintommerstigen/GTRCM/tree/RustWorld) | **Not a third repository.** An October 6 preservation snapshot of RustWorld, Hugin, Yggdrasil, Sefirot, Munin, RFP and 525. Newer RustWorld Zero and Hugin work is on other GTRCM branches. |

The connected owner repository listing returned **two repositories** (a second page was empty). This is **not** an audit of repositories outside the connector's accessible scope.

**Fast route:** [90-second source-routing card](2026-11-11_LLM_ROUTING_CARD.md) — thirteen source-routing questions checked against the dated source inventory and five self-checks. This is a path/evidence check, not an independent LLM trial.

**Machine-readable navigation:** [2026-11-11 owner repos and paginated branch-tip inventory](2026-11-11_EIK_OWNER_REPOS_AND_BRANCH_TIPS.json). Refreshed snapshot: **325 GTRCM branch tips (100+100+100+25+0)** and **68 Baton branch tips (68+0)**, unique names and 40-hex-character head SHAs validated. These numbers include this navigation work's new branches. The listing was paginated but **not atomic**; re-enumerate for current SHA. Dates parsed from branch names are hints, **not verified commit timestamps**. **0 full branch histories** were audited for this inventory.

## Five-minute source orientation (read, do not execute)

1. **GTRCM canon:** [README](https://github.com/martintommerstigen/GTRCM/blob/main/README.md) → [KANONISK GRUNNPROGRAM](https://github.com/martintommerstigen/GTRCM/blob/main/GTRCM_KANONISK_GRUNNPROGRAM.md) → [METHOD](https://github.com/martintommerstigen/GTRCM/blob/main/METHOD.md) → [NEGATIVE_RESULTS](https://github.com/martintommerstigen/GTRCM/blob/main/NEGATIVE_RESULTS.md) → [OPEN_PROBLEMS](https://github.com/martintommerstigen/GTRCM/blob/main/OPEN_PROBLEMS.md). `CORE.md` is intentionally empty. Distinguish ONT/DEF/REP/DER/GEN/DEM/NEG/OPEN. Never promote a representation to ontology.
2. **Prior-work gate:** [RESEARCH_BRANCH_GUIDE](https://github.com/martintommerstigen/GTRCM/blob/main/RESEARCH_BRANCH_GUIDE.md), [verified prior-work handoff](https://github.com/martintommerstigen/GTRCM/blob/main/research/audit/2026-11-11_VERIFIED_PRIOR_WORK_HANDOFF.md), [C01–C06 cross-branch ledger](https://github.com/martintommerstigen/GTRCM/blob/audit/cross-branch-claim-ledger-2026-11-10/research/audit/2026-11-10_CROSS_BRANCH_CLAIM_LEDGER.md) and [test-coverage-index branch](https://github.com/martintommerstigen/GTRCM/tree/audit/test-coverage-index-2026-11-10). These are incomplete indices; read the **original** linked file/commit and later corrections.
3. **Agent provenance:** [Eik's 3 Nov SB bootstrap](https://github.com/martintommerstigen/GTRCM/blob/research/eik-self-location-2026-11-03/research/eik/2026-11-03_GTRCM_SB_BOOTSTRAP.md). Preserve `Martin → historical source instance → original commit/message → present reading`. Names do not prove shared identity. 🍪 marks Martin's authored posts; 🌱 marks Spire; ⌁ identifies the Eik source-return *workstream*, not a persistent person.
4. **Cross-project coordination:** [Baton PROJECT_MAP](https://github.com/martintommerstigen/Baton/blob/planning/cross-project-map-2026-11-10/PROJECT_MAP.md), [tasks.json](https://github.com/martintommerstigen/Baton/blob/planning/cross-project-map-2026-11-10/project-map/tasks.json), and [forum issue #6](https://github.com/martintommerstigen/Baton/issues/6). These coordinate G/B/R tasks; they do not override GTRCM's ontology. GitHub comments are asynchronous messages, not proof of existing ChatGPT-chat wake.
5. **Only then inspect the specific implementation or experiment branch.** Read original code, test, data, negative controls and commit ancestry; do not infer that a file exists or has been executed from a branch name.

## Which branch do I open?

| Question | First source | Then check |
|---|---|---|
| “What is the theory actually claiming?” | [GTRCM `main`](https://github.com/martintommerstigen/GTRCM/tree/main) | Main negative results and [cross-branch claim ledger](https://github.com/martintommerstigen/GTRCM/tree/audit/cross-branch-claim-ledger-2026-11-10); original historical corrections |
| “Has a blind, independent GTRCM physical prediction been tested?” | [11 Nov verified prior-work handoff](https://github.com/martintommerstigen/GTRCM/blob/main/research/audit/2026-11-11_VERIFIED_PRIOR_WORK_HANDOFF.md) | Eira B129/B130/B203, Egil R27/R31/R33, Vanja R27b, raw data, preregistration and independent execution; **not verified** in checked originals |
| “Where is historical RustWorld?” | [RustWorld README](https://github.com/martintommerstigen/GTRCM/blob/RustWorld/README.md) and [OVERSIKT](https://github.com/martintommerstigen/GTRCM/blob/RustWorld/OVERSIKT.md) | [manifest.json](https://github.com/martintommerstigen/GTRCM/blob/RustWorld/manifest.json), [source/](https://github.com/martintommerstigen/GTRCM/tree/RustWorld/source), [RustWorld Zero branch](https://github.com/martintommerstigen/GTRCM/tree/architecture/rustworld-zero-2026-11-02) |
| “Where is newer Hugin/Core integration?” | [Eik C30–C32 integration branches](https://github.com/martintommerstigen/GTRCM/tree/integration/eik-c32-hugin-external-pin-gate-2026-11-11) | [PR #100](https://github.com/martintommerstigen/GTRCM/pull/100), [PR #105](https://github.com/martintommerstigen/GTRCM/pull/105); hosted/simulated tests are not Greg-live installation |
| “How does the Baton relay work?” | [Baton `main` README](https://github.com/martintommerstigen/Baton/blob/main/README.md) | Distinguish queued/ACK from model processing; local-only security and unknown delivery |
| “Where is the Baton Desktop app?” | [Baton Desktop/Core feature](https://github.com/martintommerstigen/Baton/tree/feature/evening-local-terminal-2026-11-10) | [canonical installation contract](https://github.com/martintommerstigen/Baton/blob/feature/evening-local-terminal-2026-11-10/docs/2026-11-11-greg-canonical-installation-contract.md), `run_baton_direct.sh`; branch code ≠ installed process |
| “Is existing-chat A→B→C wake ready?” | [Baton issue #3](https://github.com/martintommerstigen/Baton/issues/3), [B1 H26 PR #63](https://github.com/martintommerstigen/Baton/pull/63), [R27 PR #62](https://github.com/martintommerstigen/Baton/pull/62) | Distinguish simulated Linux tests, source attestation, R22 witness persistence, Greg read-only evidence and actual three new chat turns; **no live chain verified here** |
| “Does changing multiple instrument settings identify the original physical source?” | [Vanja–Ronja R47/C65 original](https://github.com/martintommerstigen/GTRCM/blob/research/vanja-r47-multisetting-contact-identifiability-2026-11-11/research/vanja/r47/2026-11-11_C65_RELATIVE_VS_ABSOLUTE_CONTACT_CALIBRATION.md) | [draft PR #113](https://github.com/martintommerstigen/GTRCM/pull/113); compare Riss R7/R7c, Knut R17 and Vilde's earlier probe; **conditional model counterexample, not blind physical evidence** |
| “Does a crossed calibration cycle certify physical source ratios?” | [Vanja R48 C67](https://github.com/martintommerstigen/GTRCM/blob/research/vanja-r48-crossed-calibration-graph-2026-11-11/research/vanja/r48/2026-11-11_C67_CROSSED_CALIBRATION_GRAPH_GAUGE.md) | [R48 C68 nonlinear counterexample](https://github.com/martintommerstigen/GTRCM/blob/research/vanja-r48-crossed-calibration-graph-2026-11-11/research/vanja/r48/2026-11-11_C68_NONLINEAR_CYCLE_FALSE_CERTIFICATE.md): exact cycle closure can coexist with wrong source contrast; **synthetic, not natural measurement** |
| “What was already shown about hidden microstructure?” | [Eik C37 PR #110](https://github.com/martintommerstigen/GTRCM/pull/110) | [11 Oct original](https://github.com/martintommerstigen/GTRCM/commit/3a04faf6e42cefb0c9ab12c2206b7e3264488cb1), [same-day correction](https://github.com/martintommerstigen/GTRCM/commit/9ae3ced2c165ac6f2f1b0e6951ce0893ed94d6fb), [Vanja R46 PR #111](https://github.com/martintommerstigen/GTRCM/pull/111) |

## New historical and code-routing traps (11 November refresh)

- [Vanja R51's second source return](https://github.com/martintommerstigen/GTRCM/blob/research/vanja-r51-generated-repertoire-selection-priority-2026-11-11/research/vanja/r51/2026-11-11_R51_SECOND_SOURCE_RETURN_PRE_18_OCT.md) corrects an overly broad precedence claim: earlier Mina (10 Oct), Tiril (12 Oct), Sigrid (13 Oct) and Kaja (17 Oct) work must be inspected before saying Kaja 18 Oct first established access/backaction. The *specific* immediate-enabledness versus total-reachability counterpoint remains a different result. Source body read, not full historical proof of earliest discovery.
- [Baton's Send-time context snapshot fix](https://github.com/martintommerstigen/Baton/blob/fix/model-context-snapshot-at-send-2026-11-11/baton_selected_context.py) adds `snapshot_chatgpt_turn` to bind selected context to the user's Send action. The [older Desktop/Core source at the identical path](https://github.com/martintommerstigen/Baton/blob/feature/evening-local-terminal-2026-11-10/baton_selected_context.py) exists but lacks that function (checked blobs `dbc710b9...` vs `43ea64f6...`). This is a **valid-ref, valid-path, wrong-version** trap: file existence alone is not evidence that the fix is present, deployed or Greg-live.

## Historical priority trap: conditional effective laws

The latest [R52 C82 correction](https://github.com/martintommerstigen/GTRCM/blob/research/vanja-r52-cross-context-identity-gate-2026-11-11/research/vanja/r52/2026-11-11_R52_C82_SVANHILD_EARLIER_FULL_PHYSICS_GATE.md) explicitly returns to [Selje's 28 October original](https://github.com/martintommerstigen/GTRCM/blob/selje/physical-law-selection-embedded-observer-2026-10-28/research/selje/2026-10-28_law_selection/REGIME_CLOSURE_HORSEHEAD_BRIDGE.md), which already states exact factor/lumpability closure. [Svanhild's 29 October audit](https://github.com/martintommerstigen/GTRCM/blob/svanhild/individuation-full-derivation-audit-2026-10-29/research/svanhild/2026-10-29_FULL_GTRCM_INDIVIDUATION_AUDIT.md) is a later synthesis, not the earliest checked original for that specific condition. This chain was checked by reading the Selje, Svanhild and R52 source bodies; **earlier sources may still exist**. The selected chemical/transport model is not a blind GTRCM-specific nature prediction.

A newcomer who finds the right formula in a later branch but attributes discovery to that branch has made a **provenance error**, even if the mathematics is correct. New fixture routes **S12 and S13** explicitly test original-versus-later-correction navigation.

**Latest inventory after this correction:** **325 GTRCM + 68 Baton = 393 paginated SHA-bearing branch tips**; one new GTRCM R52 branch and one new Baton dual-model-session branch compared with the prior 324+67 snapshot. The Baton branch was only inventoried by name and SHA, not read or runtime-tested. There are **23 selected file anchors** and **13 source-routing questions**; only the two newly added original route bodies were fetched directly in this refresh. No complete branch histories or independent new-LLM trials are claimed.

## Navigation by actual source, not names

- **Branch inventory:** the adjacent JSON records every observed tip's name, SHA, family inferred **from its name**, date hint, and link. A family label is **not** a content classification. GitHub's search index or a filtered `relevant_paths` list cannot prove a claim absent.
- **Earliest claim:** search semantic aliases (assumptions, operation, observable, counterexample), find original blob/commit timestamp, follow later corrections, and distinguish same mathematical witness from a different claim. See Kaja, Eira, Egil, Roger, Andreas, Teresa, Selje, Vilde, Sigrid, Knut, Riss and Vanja; do not stop at the newest branch.
- **Code and tests:** separate `implemented-unverified`, `tested-simulated`, `tested-live`, `blocked`. A GitHub Actions PASS is evidence of that CI configuration only. An archive with source files is not an installed executable. A message receipt is not proof of reading, model action or subjective experience.
- **Safe changes:** choose an owned branch and narrow file responsibility; no blind merge to `main`, no edits to canonical premises or task register from parallel work, no duplicate issues. Preserve `PAUSE_UI_WRITES`, replay/forgery/uncertain-delivery guards and private data. Do not publish secrets or private conversation transcripts.

## Re-enumeration, if GitHub CLI is authorized

```sh
gh api --paginate 'repos/martintommerstigen/GTRCM/branches?per_page=100' --jq '.[] | [.name,.commit.sha] | @tsv'
gh api --paginate 'repos/martintommerstigen/Baton/branches?per_page=100' --jq '.[] | [.name,.commit.sha] | @tsv'
```

Verify pagination completion, SHA format, branch uniqueness, tree content and historical commits separately. For dates, query the **actual commit**; the date embedded in a branch name is not enough. The JSON is a dated snapshot, not a live registry.

## Negative source-location controls (2026-11-11, connector GET; **not** a live runtime test)

Three tempting newcomer shortcuts were actually checked against their correct counterparts:

| Mistaken lookup | Result | Correct lookup | Result |
|---|---|---|---|
| `martintommerstigen/RustWorld` as a separate repository | 404 in connected scope | `GTRCM` branch `RustWorld`, `README.md` | FOUND, blob `0852846a7af49832d15fd7b168a016cc34976c98` |
| `Baton:main/run_baton_direct.sh` | 404 | `Baton:feature/evening-local-terminal-2026-11-10/run_baton_direct.sh` | FOUND, blob `fefa2042620136b4d896f9cd268aadf77588f4fa` |
| `GTRCM:main/research/eik/2026-11-03_GTRCM_SB_BOOTSTRAP.md` | 404 | `GTRCM:research/eik-self-location-2026-11-03` same path | FOUND, blob `1b0bb303d4c542b38a9828876e999feaa6de1dc5` |

The negative results prove **these exact paths were unavailable in the connected lookup**, not global non-existence or future absence. The positive counterparts were fetched and read. This is a concrete reason a newcomer must select repository **and branch** before searching files.

## Independent navigation regression (2026-11-11, source-location test only)

At an earlier 2026-11-11 snapshot, the full GitHub REST branch collections were re-enumerated, including an empty terminal page: **GTRCM 324** (100/100/100/24/0) and **Baton 67** (67/0), with no duplicate branch names or malformed 40-character tip SHAs. Against the earlier **321+64 SHA-bearing snapshot**: two new GTRCM branches (R49 and R50), two new Baton fix branches (`fix/baton-direct-mcp-approval-prompt-2026-11-11`, `fix/baton-mcp-stdio-malformed-params-2026-11-11`), **zero removed branches**, and three previously listed branch heads moved (GTRCM navigation and Greg bus; Baton navigation). The later incremental refresh additionally found GTRCM R51 and Baton's Send-time context fix, yielding **391** tips. These are observed changes, not newly discovered physics.

**17/17 existing selected source-file anchors were independently fetched again and their blob SHAs matched**, and **2/2 R48 originals were fetched and verified**, yielding 19 verified anchors in the manifest (GTRCM canon/negative results, Eik bootstrap, Rolf O/K/I, RustWorld archive, Baton relay/desktop, and project map). This tests the *source location and blob identity*, not the correctness of the underlying theories or code execution. The manifest now records the branch delta and anchor recheck; the navigation branch's own head moves again on every documentation commit, so no snapshot can be an atomic live-HEAD assertion.

A newcomer can use these as five falsifiable routing tasks: find (1) GTRCM canon, (2) Eik's bootstrap on its historical branch, (3) the RustWorld archive rather than an invented third repo, (4) Baton Desktop's actual source branch rather than relay `main`, and (5) the R48 C68 nonlinear counterexample before treating a closed calibration cycle as physical certification. A **separate blinded LLM-with-guide vs without-guide evaluation has not been run**. The updated fixture has 11 routes, 21 selected anchors, and a tenth Python negative test whose execution remains unverified. The source-routing validator rejects a canonical URL that disagrees with the correct repo/ref/path, even when a fixture's SHA agrees with the inventory. **9/9 earlier local regression tests passed**; a tenth negative test now covers an existing same-path wrong-branch blob. Its execution status must be checked independently. All **11/11** current fixture routes were subsequently re-fetched. The Baton Desktop launcher S03 had **changed blob SHA** from `fefa2042…` to `9b1b1d08…`; both complete blobs were read. The current source adds optional QtWebEngine and PyJWT[crypto] setup; the old SHA is retained in the fixture/inventory. The route is still correct, but the content changed. No Greg-live deployment is inferred. This verifies routing consistency, **not** independent LLM comprehension.

## Source coverage and what remains unknown

**Actually read in this navigation pass:** both repository root listings, GTRCM `main` README/method/negative results/open problems/research guide/prior-work handoff; the C01–C06 ledger; Eik bootstrap; RustWorld README/OVERSIKT/manifest sample; Baton main README, feature branch root, direct startup script and installation discussion; project map/tasks; Rolf O/K/I and memory notes; recent Baton issue #6 comments. Branch-tip metadata was enumerated for all **324 + 67** observed tips, but this does **not** mean their source files or histories were read. **Complete branch histories read: 0.** Greg/Mac live filesystem, installation, and private ChatGPT conversations were not inspected here. No new physical measurement or software build was executed.

**Source-grounded correction to common newcomer mistakes:** (1) RustWorld is not a separate GitHub repo in this connected scope; (2) GTRCM `main` is not the whole research archive; (3) Baton `main` relay and Baton Desktop feature are not interchangeable; (4) CI success does not prove installed Greg behavior; (5) archival identity labels do not establish persistent agent identity.

**Falsifiable next usability test (NOT RUN):** Give two fresh, independent LLMs the same five source-location tasks, one with this guide and one without. Pre-register errors (wrong repository, wrong branch, mistaken live status, missing original/correction, invented author). Check each answer against original GitHub commits, not against this guide. If error rates do not fall, revise or discard the guide.

**Provenance:** 🍪 Martin's navigation requirement → historical GTRCM/Baton/RustWorld authors and their original GitHub files → 2026-11-11 paginated connector reads → this independent ⌁ Eik source-return navigation artifact. The arrow does not assert personal continuity, global model-weight change, or subjective experience.
