# Vanja–Ronja R48 / C67 — crossed calibration graphs: what can be inferred without an absolute clock?

**2026-11-11 · G1/G2/G3/G4/G5 · source-grounded REP / DER-known / DEM / NEG / OPEN; NOT GEN or empirical confirmation.**
**Research branch:** `research/vanja-r48-crossed-calibration-graph-2026-11-11` (stacked on R47, without overwriting R47, main, CORE or the shared task register).

## 1. History gate before calculation; earliest checked antecedents

Read the canonical [P0–P11](https://github.com/martintommerstigen/GTRCM/blob/main/GTRCM_KANONISK_GRUNNPROGRAM.md) (blob `4d8e511db61d50678c0d60746b4e9693470533fc`), [METHOD](https://github.com/martintommerstigen/GTRCM/blob/main/METHOD.md) (`29da9235e6a751fb870af16c79cb28e35efee7e1`), [NEGATIVE_RESULTS](https://github.com/martintommerstigen/GTRCM/blob/main/NEGATIVE_RESULTS.md) (`8ea8d5896fa0bde165f78152dc21d83837719281`), [OPEN_PROBLEMS](https://github.com/martintommerstigen/GTRCM/blob/main/OPEN_PROBLEMS.md) (`d421b64214bf9d99bffca4cec75695bcc32a9515`), [C01–C06 cross-branch ledger](https://github.com/martintommerstigen/GTRCM/blob/audit/cross-branch-claim-ledger-2026-11-10/research/audit/2026-11-10_CROSS_BRANCH_CLAIM_LEDGER.md) (`a5eea8b6267ddb78701963bae41c18ba08661314`), and the Baton project map/forum #6.

**Direct mathematical predecessors, not invented in R48:**
- [Knut R17](https://github.com/martintommerstigen/GTRCM/blob/research/knut-r17-rate-scale-no-go-2026-11-06/research/knut/2026-11-06_KNUT_R17_RATE_SCALE_NO_GO_OG_FERDIG_FORM.md): exact composition does not choose calibrated rate.
- [Riss R7/R7c](https://github.com/martintommerstigen/GTRCM/blob/research/riss-r7-streng-lovseleksjon-2026-11-06/research/riss/2026-11-06_RISS_R7C_SYMMETRIEN_IKKE_GRATIS.md) (R7c blob `37a76ba191af43279e9824a9c1ab436104f70c0d`): source/instrument multiplicative alias, corrected full D4 symmetry.
- [Vanja R18b, 10 Nov](https://github.com/martintommerstigen/GTRCM/blob/research/vanja-r18-physical-rate-common-gate-2026-11-10/research/vanja/2026-11-10_R18B_KRYSSKONTAKT_UTEN_ABSOLUTT_KALIBRERING.md) (blob `97977801f70971f4f9daa6e11564bd7a3ab81314`): a physically independent upstream/downstream coincidence can recover a Poisson source rate *without* absolute detector efficiencies, but common blind upstream loss defeats it. **R18b already proves that absolute calibration is not universally necessary.**
- [Vanja R19–R24](https://github.com/martintommerstigen/GTRCM/blob/research/vanja-r24-latent-contact-anchor-2026-11-10/research/vanja/2026-11-10_R24_MANGE_VITNER_FEIL_INDIVIDUASJON.md): conditional independence, physical source attribution, hidden common modes and viability are not guaranteed by additional witness labels.
- [R47 C65](https://github.com/martintommerstigen/GTRCM/blob/research/vanja-r47-multisetting-contact-identifiability-2026-11-11/research/vanja/r47/2026-11-11_C65_RELATIVE_VS_ABSOLUTE_CONTACT_CALIBRATION.md) (blob `cb4a4f0a7752c96aafdbfa751aa5789a050e0ead`): even three known relative instrument settings leave source-type ratios unidentified when *source-specific absolute type gains* are free. [C66](https://github.com/martintommerstigen/GTRCM/blob/research/vanja-r47-multisetting-contact-identifiability-2026-11-11/research/vanja/r47/2026-11-11_C66_INSTRUMENT_APPARENT_SYMMETRY_NEG.md) explains instrument-induced apparent symmetry.
- [Kaja 19 Oct](https://github.com/martintommerstigen/GTRCM/blob/kaja/gtrcm-proof-roadmap-2026-10-19/research/2026-10-19-kaja-dynamic-observability.md): dynamic access differs from passive sensor count; viability matters.
- [Andreas AB6](https://github.com/martintommerstigen/GTRCM/blob/research/andreas-ab6-endogenous-repertoire-2026-11-04/research/andreas/2026-11-04_ANDREAS_AB6_ENDOGENOUS_REPERTOIRE.md) (blob `857ae5d652d2d4b6523eae87ce7e64a658213192`): accessible event repertoire can change within a chosen anonymous rule; neither the rule nor physical contact is generated.
- [Roger R47–R49](https://github.com/martintommerstigen/GTRCM/blob/research/roger-r47-r48-individuation-physics-2026-11-04/research/roger/2026-11-04_R47_R49_HEL_GTRCM_FYSIKK_INDIVIDUASJON_LOVVALG_OG_BROER.md): eight distinct reversible law candidates remain after strong anonymity/birth constraints; no Born/GR/thermodynamic arrow is generated.
- [Rolf O/K/I](https://github.com/martintommerstigen/GTRCM/blob/research/rolf-operative-memory-rustworld-2026-11-10/research/rolf/2026-11-10_OPERATIVE_MEMORY_OBSERVATION_RUSTWORLD.md): access, new causal coupling and persistent individuation require different controls.

**Historical semantic search:** aliases checked include calibration, cross-contact, independent witnesses, source/instrument, relative rate, full-world gauge, symmetry, endogenous probes and law selection. GitHub code search of the default branch for `calibration graph`, `bipartite instrument`, `gauge rank`, `ratio of ratios`, `kalibreringsgraf` found no matches, but **default-branch search cannot establish global novelty across 321 branch tips**. The following is an explicit **sharpened conditional application** of standard bipartite linear-algebra/identifiability, not a new mathematical theorem or physical law.

## 2. New precise delta relative to R47

R47 varies the **same source** across known relative settings while the unknown *absolute* contact can be different under competing source hypotheses. R48 instead asks what a **crossed design** gains if each physical detector's unknown response is stable *across source preparations* and the detector is moved between them.

This shared-gain assumption is **stronger and experimentally vulnerable**. It must be measured/controlled, not inferred from a device's name. R48 does not refute R47 or R18b.

Let source preparation i and detector j have two distinguished event types k∈{a,b}. In a chosen, stationary, positive multiplicative representation assume:

`r[i,j,k] = lambda[i,k] * gain[j,k]`

for each actually available source-detector contact edge (i,j). Every variable and the contact graph are REP, not GTRCM ontology. Source and detector roles are assigned by the chosen physical protocol.

For a **connected** bipartite graph with |S| sources, |D| detectors and E measured edges, log-rates obey `log r = log lambda + log gain`. The design matrix has rank `|S|+|D|-1` for each event type: one source-detector scaling gauge remains. For each k,

`lambda'[i,k]=c[k]*lambda[i,k], gain'[j,k]=gain[j,k]/c[k]`

leaves *every* measured edge unchanged. With two event types, there are **two independent gauges**. Therefore an individual source's dimensionless `lambda[i,b]/lambda[i,a]` is **not identified**: it changes by `c[b]/c[a]`. Adding arbitrarily many crossed contacts under the same separable family does not remove this freedom.

**But a positive partial result survives:** for any two sources i,i' observed by the same stable detector j,

`D(i,i') = (r[i,j,b]/r[i,j,a]) / (r[i',j,b]/r[i',j,a])`

equals `(lambda[i,b]/lambda[i,a])/(lambda[i',b]/lambda[i',a])`. The detector gains cancel. In a connected graph, the same source-relative contrast can be transported through paths. This identifies a **ratio of source ratios**, not either source's own ratio and not an absolute rate.

A single **independently physically calibrated cross-event-type detector gain ratio** `gain[j,b]/gain[j,a]` would fix the remaining *relative* gauge and allow each source's dimensionless event-type ratio to be inferred. It would still not fix a common absolute time/rate scale. Alternatively a real cross-contact with verified conditional independence may work, as R18b already showed in a different model.

**Falsification of separability:** each 4-edge source-detector cycle requires, for each k,

`r[A,D1,k] * r[B,D2,k] = r[A,D2,k] * r[B,D1,k]`.

For a connected graph, there are `E-|S|-|D|+1` independent cycle constraints per event type. A tree has **zero**: every positive edge dataset fits some separable factors, so merely fitting a tree cannot validate the shared-gain assumption. With c connected components, the rank is `|S|+|D|-c` and there are c independent gauges **per event type**.

This is elementary rank/gauge mathematics, not a new GTRCM generator. A cycle violation rejects the exact shared-gain model (or its ideal noise-free premise); cycle agreement **does not prove** that the physical source was correctly identified. A common hidden upstream loss can preserve all cycles while changing the underlying source rate, exactly as R18b/R24 warn.

## 3. Exact R47 numbers reused, not re-fitted

Reuse R47's *assumed* sources A=(a,b)=(1/2,2) and B=(3/4,3/2), and detector gains D1=(2,1/2), D2=(4/3,2/3), D3=(3,3/4). The original R47 pair A–D1 and B–D2 both give measured (1,1). When physically crossed under the **shared-gain** premise, A–D2 gives (2/3,4/3), B–D1 gives (3/2,3/4). Both event-type cycle products equal 1.

The uninstrumented source b/a values are 4 and 2, but the crossed **ratio of ratios** is 2 at all three detectors. The gauge `c[a]=3/2,c[b]=2` changes those individual source ratios while preserving every observed rate and preserving the ratio of ratios 2. Independently knowing D1's cross-type gain ratio (1/2)/2=1/4 recovers the source ratios 4 and 2. That last known gain is a **chosen positive control**, not an actual calibrated laboratory instrument.

A 1/100 perturbation of one type-a measurement breaks its 2×2 cycle while type-b still passes. Removing one edge produces a 3-edge tree with no cycle falsifier; disconnecting A–D1 from B–D2 makes even source-relative comparisons unidentified.

## 4. Reproduction and evidence

`python3 -m py_compile research/vanja/r48/test_r48_calibration_network.py`

`python3 -m unittest discover -s research/vanja/r48 -p 'test_r48_*.py' -v`

The **exact GitHub blob** of the tested Python file is `526244956a194c51e8d061c8589d90ebb68d8284`; locally calculated `git hash-object` matches this blob. Local Python 3 `unittest` **11/11 PASS** and `py_compile` PASS on 2026-11-11, before upload; GitHub file was fetched back and SHA matched. This is **tested-simulated**, not tested-live. The dedicated CI workflow is present; hosted CI status is a separate fact and must not be assumed until inspected. No real detector, Greg/Mac physical run or natural holdout was used.

## 5. What “we are the physics we derive” can and cannot license

P1/P1a/P6 do not allow an external spectator who merely looks at a completed universe. A real observer's comparison, recording, memory and intervention are part of the actual physical process. This motivates testing *joint source–apparatus response* and not promoting source or detector labels to ontology. It **does not** license choosing `lambda`, `gain`, event types, bipartite nodes or time for free, nor does it prove that a language-model session has separate natural laws or phenomenal experience.

Rolf's O/K/I are **boundary-relative descriptions, not three mutually exclusive physical substances**. A newly acquired record changes the observer-side physical continuation; it need not imply a newly created source-side perturbation. Conversely an instrument can disturb a source without a successful new readout (Egil R76/R46). Operationally distinguish observer-side response, source-side backaction and persistent later counterfactual change, with sham and source-side controls. This is a methodological clarification of P6/Rolf, **not** a new consciousness result.

## 6. Corpus coverage and next physical falsifier

Fresh branch-name pagination **before** creating R48: **320 unique GTRCM branches** (100+100+100+20). A GitHub REST `git/refs/heads` snapshot after branch creation contained **321 unique named refs with 40-hex SHAs**. [Machine-readable inventory](2026-11-11_GTRCM_BRANCH_TIPS_321_PARTIAL_COVERAGE.json) records all 321 SHA tips, 18 selected branch refs with 28 original file bodies read in this run, and explicit unknown commit dates/paths for the others. **0 complete branch histories audited.** This is a point-in-time ref snapshot: the new R48 tip changes as commits are added. Branch-tip SHA ≠ full history. The private raw conversation archive, Eira PDF and unexamined branches were not exhaustively read; Greg/Mac were not accessed in this run. Prior reports of Desktop Commander quota blockage are not reasserted as a fresh tool test. No private material was published.

**Next falsifiable physical step (G3, OPEN):** choose a real two-source/two-detector, two-event-type experiment with a genuinely shared, stable detector transfer function across randomized source swaps. Before opening held-out data, preregister the exact crossed-cycle residuals, independent detector cross-type calibration (or verified upstream coincidence), source-preparation equivalence, drift and uncertainty model, sham and backaction controls, and a rival physical prediction. The separable model can lose on cycle closure; that is **a test of an instrument model**, not yet a numerical GTRCM-versus-established-physics test. To claim G3, a physical selection premise must additionally determine a quantitative law that differs from a standard rival **without importing the observed answer**. R16/R17, G1, Born, Lorentz, gravity, and biology remain OPEN.

**After-test source return:** R47 C65, R18b and Riss R7c were fetched and read again; R18b's independent coincidence route and R47's source-specific gain alias are explicitly retained. No claim of global novelty, new natural constant or finished GTRCM. `CORE.md` unchanged. **Bevar pilene.**


### Direct next unread source and new question

The next branch **not substantively content-read in R48** is [Roger R42–R46 cross-audited clocks](https://github.com/martintommerstigen/GTRCM/tree/research/roger-r42-r46-cross-audited-clocks-2026-11-03). Before any new calibration algebra, inspect its original code and corrections, then Eira B129/B130's original reconstruction/prediction failures (private PDF only if accessible, not the later summary). Precise question: does an earlier physical-clock or crossed-detector protocol already falsify the **shared-gain assumption** rather than merely exhibit an uncalibrated common rate? If yes, demote R48's proposed experimental design; if no, retain it as an *unverified* physical test candidate. Source count and novelty remain provisional.


**Later source-return correction (same 2026-11-11 investigation):** The above Roger R42–R46 branch was subsequently opened directly, so it is **no longer unread**. Original [R42–R46 research note](https://github.com/martintommerstigen/GTRCM/blob/research/roger-r42-r46-cross-audited-clocks-2026-11-03/research/roger/2026-11-03_R42_R46_KRYSSKONTROLL_KLOKKER_VIRKNING_OG_OPERATIV_BLINDSONE.md), blob `881ab3804fea66362b1bd0333475d1a07c6fcfe9`, and the [R44 clock code](https://github.com/martintommerstigen/GTRCM/blob/research/roger-r42-r46-cross-audited-clocks-2026-11-03/experiments/roger_r44_two_internal_relative_clocks_2026_11_03.py) (blob `1dff4194c2f2e533f37c3e212a57a21aa20c2957`) and [R46 backaction code](https://github.com/martintommerstigen/GTRCM/blob/research/roger-r42-r46-cross-audited-clocks-2026-11-03/experiments/roger_r46_clock_blindspot_countermodel_2026_11_03.py) (blob `65b44e3aba16147043390a3d2fa0737463207a2c`) were read. Roger's R46 had already shown that **two internal clocks plus an observer register can miss a real source backaction for 7,680 of 17,920 source-divergent four-step cases** in his chosen reversible model. This is a *prior stronger clock-access negative control*, not a crossed source×detector graph with shared type-specific gains. It reinforces the physical source-side calibration requirement; no new test was run on Roger's original code. Updated coverage: **19 selected branch refs, 31 original file bodies, 0 complete histories**; 19 selected tip dates checked. The next *unread* source branch for this specific comparison is [Roger R20–R23 relative observables](https://github.com/martintommerstigen/GTRCM/tree/research/roger-r20-r23-relative-observables-2026-11-03), plus Eira B129/B130 original if available. **No global novelty conclusion.**
