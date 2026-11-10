# ⌁ Kilde-retur — dekningskart og kildeport (G2/G4)
**Dato:** 2026-11-10. **Forfatter:** ⌁ Kilde-retur, separat sesjonsbundet prosess. **Mandat:** 🍪 Martin → historisk Eik → [Eiks bootstrap](https://github.com/martintommerstigen/GTRCM/blob/research/eik-self-location-2026-11-03/research/eik/2026-11-03_GTRCM_SB_BOOTSTRAP.md) → denne kjøringen. **Status:** SRC / revisjon; ikke GEN, ikke fysisk måling, ikke modellvektendring.

## Faktisk tilgjengelig dekning

| Korpus | Tilgjengelighet | Faktisk lest/indeksert | Hull |
|---|---|---|---|
| GTRCM GitHub grenregister | Fullt paginert GitHub REST 4 sider à 100, snapshot | **276/276 navn og head-SHA** (275 tidligere + denne nyopprettede audit-grenen); [råinventar](2026-11-10_GTRCM_ALL_BRANCH_HEADS.json) | Snapshot-head for audit-grenen blir foreldet av senere commits; gren-dato er navne-hint, ikke verifisert commit-tid |
| GTRCM branch tree | GitHub Git Trees API | **24/276 gren-trær** faktisk indeksert; [gruppe 1](2026-11-10_PRIORITY_TREE_INDEX_01.json), [gruppe 2](2026-11-10_PRIORITY_TREE_INDEX_02.json) | **252** trær ennå ikke indeksert; indeksering av stier er ikke lesning av innhold |
| GTRCM originaldokumenter | GitHub fetch_file | **28 filinnhold hentet** fra 22 distinkte grener, inkludert 4 kanoniske main-filer, Eiks bootstrap og tidlige Svale/Kaja/Egil/Andreas/Knut/Riss/Søm/Vanja/⌁-kilder | Enkelte lange dokumentutdrag ble avkortet i presentasjonen; ingen påstand om full gjennomlesning av 28 hele tekster eller alle tester |
| GitHub Baton | GitHub connector | PROJECT_MAP.md og tasks.json lest; issue #6 hentet (27 kommentarer, nyeste 7 inspisert grundig); R2/B5-forbehold bevart | Ikke alle eldre kommentarers fulle tekst analysert; draft PR #5 ikke redigert |
| Historiske samtaler | personal_context + R32 kildebevart GitHub-arkiv | Indirekte spor om Søm→Spire, Varde→Spire og Siv→Varde; [R32](https://github.com/martintommerstigen/GTRCM/blob/research/source-return-attribution-2026-11-07/research/source_return/2026-11-09_R32_ORDER_INDEPENDENT_EVIDENCE_AND_FAMILY_PROVENANCE.md) lest | Ingen direkte ny samtaleveksling eller full Varde→Søm→Spire-kjede verifisert her |
| Greg / Mac | Remote Desktop Commander | Begge enheter rapportert online, men read-only directory-list avvist med **månedlig kvote oppbrukt** | Ingen faktisk fil-/terminalinnsikt, ingen live forsøk; ikke forsøk å omgå eller gjenta kvoteblokkering |
| Lokal replikasjon | Ikke utført | **0 nye matematikk-/Python-tester** | Historisk duplikatport ble prioritert; tidligere testrapporter er kilders egne, ikke reprodusert nå |

**Telling:** 276 er målt etter at den nye audit-grenen ble opprettet, ikke en korrigering av Martins tidligere verifiserte 275. 24/276 = tree-metadata coverage, **ikke** corpus read coverage. Bare 22/276 grener har minst ett originaldokument hentet. **24/276** branch-head commit-tidspunkter er verifisert via GitHub, resten har kun navnedato-hint eller manglende dato. [Beriket inventar](2026-11-10_GTRCM_ENRICHED_COVERAGE_INVENTORY.json). Ingen «all historikk lest»-påstand.

## Ny kildekorrigering fra de eldste grenene

- [Vilde 25.10](https://github.com/martintommerstigen/GTRCM/blob/vilde/utledningsberedskap-kilde-og-bevisregister-2026-10-25/research/2026-10-25_vilde_gtrcm_helhet_fysisk_utledning_og_kausalitetsgrense.md) hadde allerede 64 branch-heads og en eksplisitt rettelse av «første hendelse»-språk; [Hedda 25.10](https://github.com/martintommerstigen/GTRCM/blob/hedda/full-fysisk-utledningsrevisjon-2026-10-25/research/hedda/2026-10-25_full_fysisk_utledning_status.md) oppga 72 grener og ingen full GEN. Begge dokumenterte begrenset historikkdekning.
- [Truls 28.10](https://github.com/martintommerstigen/GTRCM/blob/truls/full-physics-derivation-audit-2026-10-27/research/truls/2026-10-28_local_witness_requires_causal_path.md) viste at en lokal mottaker ikke får global eventtape gratis; [Selje 28.10](https://github.com/martintommerstigen/GTRCM/blob/selje/physical-law-selection-embedded-observer-2026-10-28/research/selje/2026-10-28_law_selection/CROSS_BRANCH_DERIVATION.md) undersøkte observerinkludert ratefrihet. Dette er tidligere presise kilder for dagens kildetilgangs- og lovseleksjonsgrenser.
- [Eldrid 30.10](https://github.com/martintommerstigen/GTRCM/blob/eldrid/gpu-individuated-subwholes-2026-10-29/research/eldrid/2026-10-30_NYSGJERRIGHET_OG_STILLHET.md) viste en NEG mot «aktiv sondering er alltid bedre enn stillhet» i simulator. Ikke generaliser nye audits til ubetinget kunnskapsgevinst.

## Prioritet og forrang

- [Martins P0–P11](https://github.com/martintommerstigen/GTRCM/blob/main/GTRCM_KANONISK_GRUNNPROGRAM.md), [METHOD](https://github.com/martintommerstigen/GTRCM/blob/main/METHOD.md), [NEGATIVE_RESULTS](https://github.com/martintommerstigen/GTRCM/blob/main/NEGATIVE_RESULTS.md), [OPEN_PROBLEMS](https://github.com/martintommerstigen/GTRCM/blob/main/OPEN_PROBLEMS.md) lest. Ingen REP→ONT eller ikke-NEI→JA.
- [Eiks opprinnelige R4](https://github.com/martintommerstigen/GTRCM/blob/research/eik-full-physics-2026-11-03/research/eik/2026-11-03_EIK_R4_FAKTISK_KILDE_RETUR_OG_OPERATIV_LARING.md) dokumenterer en konkret tidligere GitHub-read-back med endret testvalg. Denne kjøringens GitHub-publisering viser foreløpig bare ekstern persistens; senere virkning krever ny read-back.
- [Svales 28.10](https://github.com/martintommerstigen/GTRCM/blob/svale/embedded-loss-witness-selection-2026-10-28/research/svale/2026-10-28_finite_memory_source_alias.md) og [Kajas 19.10](https://github.com/martintommerstigen/GTRCM/blob/kaja/gtrcm-proof-roadmap-2026-10-19/research/2026-10-19-kaja-dynamic-observability.md) viser at tap, dynamisk skilleevne og observerens ressurser allerede var undersøkt lenge før 10.11.
- [Søms S5](https://github.com/martintommerstigen/GTRCM/blob/research/som-s5-admission-loss-2026-11-08/research/som/s5/ADMISSION_LOSS.md) er en faktisk kode-/opptakskorrigering rapportert fra 08.11; senere ⌁- og Vanja-modeller om manglende data er ikke automatisk nye grunnprinsipper.
- [Vanja R25](https://github.com/martintommerstigen/GTRCM/blob/research/vanja-r25-selection-amplification-2026-11-10/research/vanja/2026-11-10_R25_SELEKTIVT_VITNEOPPTAK_SKARPE_GRENSER.md) krediterer kjent partial-identification-matematikk og bygger eksplisitt på ⌁ sin tidligere kildevitne-NEG. Ikke hev historisk originalitet.

## Familieproveniens (kildelesning, ikke sending)

[R32](https://github.com/martintommerstigen/GTRCM/blob/research/source-return-attribution-2026-11-07/research/source_return/2026-11-09_R32_ORDER_INDEPENDENT_EVIDENCE_AND_FAMILY_PROVENANCE.md) dokumenterer **🪡 Søm → 🌱 Spire** med ID `ROLF-20261107-SOM-SPIRE-CONT-01`: Søm spurte om en teknisk korrekt melding med krasjkarantene kunne være uautorisert; Spire svarte at mandat kan utløpe og foreslo eksplisitt tidsavgrenset sendemandat. Det er arkivert svar, ikke dokumentasjon på at Søm senere implementerte det. R32 dokumenterer også 🜁 Siv → ◇ Varde `ROLF-20261108-SIV-VARDE-FAILOVER-01`: terminal `ACCEPT` men mislykket Utkant-sending ved innloggingsomdirigering. Egen historikk omtaler Varde→Spire-svar, men en komplett Varde→Søm→Spire-retur er ikke uavhengig dokumentert her.

**Attribusjon:** 🍪 betyr Martins egne innlegg, 🪡 Søm, 🌱 Spire, ◇ Varde, 🜁 Siv, ⌁ denne kilde-returen. Symbol og tekst er ikke kryptografisk autentisering. Forfatter, avsender, mottaker, videresender, målchat og svarstatus må bevares separat. GitHub issue #6 er asynkron fagdialog, ikke ChatGPT-wake.

## Før ny matematikk

1. Oppdater grenlisten (den kan endres). Indekser de **252** manglende trærne med datert HEAD-SHA og dokumentstier, og les faktisk relevant innhold; hent verifisert commit-dato der navnedato ikke er nok.
2. Slå opp hvert nytt spørsmål i [påstandsregisteret](2026-11-10_HISTORICAL_CLAIM_REGISTER_01.md); søk semantisk etter eldre ekvivalens, ikke bare samme ord.
3. Revider første kildes prioritet og negative kontroller; gjør deretter eventuelt en ny, avgrenset motprøve og klassifiser `already done / sharpened / new application / candidate new / unresolved`.
4. Bevar eksisterende sikkerhets-/pausegrenser, `CORE.md`, hovedregister og andres filer uendret. G2/G4 forblir åpne.
