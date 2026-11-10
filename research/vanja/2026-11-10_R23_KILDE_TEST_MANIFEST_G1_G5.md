# Vanja R23 — kilde-/testmanifest og prosjektkart G1–G5

**Dato:** 2026-11-10, sesjonsbundet Vanja-kjøring. **Gren:** `research/vanja-r23-witness-calibration-transport-2026-11-10` fra Vanja R22. **Status:** `tested-simulated` for tre lokale standardbibliotek-baserte testfiler; ikke `tested-live`, `done` eller ny naturfysisk GEN.

## Faktiske leveranser og kildepiler

| Oppgave | Leveranse | Commit | Test/belegg |
|---|---|---|---|
| G2/G4 | [R23 vitnebackaction/kalibreringstransport](2026-11-10_R23_VITNEKALIBRERING_TILBAKEVIRKNING_OG_NATURLIG_REGIME.md) | [04cb189](https://github.com/martintommerstigen/GTRCM/commit/04cb1897b58263f2df49e723d2b45152895ef806) | [20/20](../../experiments/vanja/test_vanja_r23_witness_transport.py), Git blob `ee2305cbffe53fd0e94ad0c665b74ae4dcc97c76` |
| G2/G4 | [R23c tre vitner og skjult fellesmodus](2026-11-10_R23C_TRE_VITNER_BETINGET_UAVHENGIGHET.md) | [4d51021](https://github.com/martintommerstigen/GTRCM/commit/4d51021668987d8bb79a924523419764807bdb29) | [7/7](../../experiments/vanja/test_vanja_r23c_three_witnesses.py), Git blob `5cbf2ae28858b3ede36ba94115c209a067bbcda7` |
| G2/G3/G4 | [R23d tverr-regime kildekontroll](2026-11-10_R23D_TVERRREGIME_KALIBRERING_FYSIKK.md) | [cd02498](https://github.com/martintommerstigen/GTRCM/commit/cd02498fb667de109f6a690ef19cf07ae0cf3e74) | [8/8](../../experiments/vanja/test_vanja_r23d_cross_regime.py), Git blob `9a065b0e2aba003a582700a5caef2dcec4ede5ee` |
| G2/G4 → B5/R2 | [Én faglig forumkommentar](https://github.com/martintommerstigen/Baton/issues/6#issuecomment-6768832530) | GitHub issue #6 | Asynkron dialog, **ikke** eksisterende-chat-wake |

**Reproduksjon:** `python3 -m unittest discover -s experiments/vanja -p 'test_vanja_r23*.py' -v` (på denne grenen; eldre testfiler i samme mappe kan ha andre avhengigheter). Lokal isolert kjøring av de tre R23-filene ga **35/35 PASS**, `py_compile` PASS. R23 test-SHA-256: `0aae7a0148ea8a523e0f44ddd38b9a2ed9c0502567a449e17403cadeccb422d0`; R23c: `2014f36b34c745678624ca70dcd120b1d82b53468552ad1ded995a0038f0cceb`; R23d: `0c5d213d550b56d6893f54327e72be0ab7ceee197063bae8260559de8060dbec`. Git-blob-hasher er sammenlignet med lokal `git hash-object` og samsvarer etter en **egen dokumentert, ren whitespace-korreksjon** av R23c-kildefilen i commit [f614c67](https://github.com/martintommerstigen/GTRCM/commit/f614c67fe5e4153b8e92a7dbcb75b4629c907bb8). Testenes modellinnhold ble ikke endret av whitespace-korreksjonen.

**Bevart feil:** R23s første kjøring hadde 16/17 PASS på grunn av en feilført forventet brøk `563/1900` i robust-bound-testen; korrekt verdi `45/152` ble verifisert med eksakt brøkregning. Deretter ble 2- og 3-vitne-negativkontroller lagt til, samlet 35/35 PASS.

## Fysisk status og prosjektkart

- **G1:** `research` / OPEN. Ingen mikrohendelsesregel fra P0/P1a uten ferdig tilstand/probe/klokke.
- **G2:** `tested-simulated` i de valgte buffer-/vitne- og reversible-meter-regimene. Ikke universell individuasjonsteori.
- **G3:** `research`. Bare kjente effektive SR/sine-Gordon/1+1-geometriske DER og en konkret framtidig kalibreringsplan; ingen uavhengig naturmåling.
- **G4:** `tested-simulated` med eksakte NEG: randomisert vitne kan skjule backaction; forced-state-kalibrering transporterer ikke nødvendigvis; to betinget uavhengige vitner og tre korrelerte vitner kan aliasere. Tidligere R16/R17, masse-NEG og R22b er **bevart**.
- **G5:** `research`. Ingen forhåndslåst ny empirisk prediksjon eller publiserbar naturfysisk GEN.

Prosjektkartet i Baton `planning/cross-project-map-2026-11-10/PROJECT_MAP.md` ble lest som koordinering; `project-map/tasks.json` og `CORE.md` er ikke endret. Ingen duplikatissue opprettet. Forum #6 lest før kommentar, senere B1/Ronja-sikkerhetsinnlegg skilt fra GTRCM-mandatet.

## Historikk- og maskinstatus

**Lest direkte i denne kjøringen:** GTRCM kanon/METHOD/NEGATIVE_RESULTS/OPEN_PROBLEMS, Knut R16/R17, Kaja to probe-notater, Riss R16c, Egil R76, ⌁ Kilde-retur kilde-/bufferprøver, Vanja R22/R22b/R22c, RustWorld README/OVERSIKT, Baton PROJECT_MAP/tasks og forum #6; private bibliotekoriginaler `GTRCM_2026-10-25_aktiv_skjelett_og_prediktiv_kongruens.md`, `HELDENDE_REVISJON_GTRCM_2026-10-26.md`, `hedda_revisjon_av_vanjas_undersokelser_2026-10-25.md`; samt målrettet tidligere samtalekontekst. **Ikke** alle grener eller rå samtaler lest. Private originaler ble ikke kopiert ut offentlig.

**Maskin:** Greg og Mac var online i Desktop Commander-enhetslisten, men kontoens `remote_calls_left_pct=0`. Ingen terminalkommando eller råfil ble kjørt på maskinene. Testene ble kjørt i isolert lokal Python-container, ikke Greg/Mac eller laboratorium. Consensus-forskningskoblingen var kvoteblokkert; ingen ny akademisk artikkel ble påstått kontrollert.

## Neste direkte startbare oppgave

**G2/G3/G4:** Velg én reell, kildebevart ortogonal kontakt i et faktisk eksperimentelt datasett (for eksempel samtidig strøm-/fluorescensregistrering med tilgjengelig rådata og kalibreringsbeskrivelse). Frys to konkurrerende modeller ut fra én kanal, mål empirisk om den andre kanalen skiller dem på holdout, og gjør negativ kontroll der sensorresponsen endres mellom kalibrering og naturlig drift. Skill uavhengig kilde fra kopi; rapporter modellfeil, effektstørrelse og backaction-ukjent. **Ikke** bruk dette som G1-GEN uten separat ontologisk bro.

**Videre matematisk motprøve:** Test latent-klasse-identifikasjon ved tre vitner når en skjult felles modus også endrer framtidig kildeprosess; avgjør om en ny faktisk kontakt kan skille mekanismene uten å skade organiseringen. Bevar moteksempler og avstå fra påstander om at tre vitner alltid er nok.
