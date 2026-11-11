# Vanja R36 — Egil R27: PASS er ikke det samme som differensierende kildevitne

**Dato:** 2026-11-11 (Europe/Oslo). **Oppgaver:** G2/G3/G4/G5. **Status:** HIST / software-NEG / tested-simulated / OPEN; **ikke** ny GTRCM-matematikk, blind naturprediksjon eller empirisk replisering.

## Historikkport og konkret differanse

Før endring ble [C01–C06-registeret](https://github.com/martintommerstigen/GTRCM/blob/audit/cross-branch-claim-ledger-2026-11-10/research/audit/2026-11-10_CROSS_BRANCH_CLAIM_LEDGER.md), [R35 C34](https://github.com/martintommerstigen/GTRCM/blob/research/vanja-r35-clock-protocol-scope-2026-11-11/research/vanja/2026-11-11_R35_C34_CLOCK_PROTOCOL_SCOPE_AND_EIRA_PRIORITY.md), [Eik C27](https://github.com/martintommerstigen/GTRCM/blob/research/eik-c27-historical-oki-physical-prereg-2026-11-11/research/eik/corpus/2026-11-11_G2_G4_C27_HISTORICAL_OKI_AND_PREREG_GATE.md), [auditens historiske diskriminatorsøk](https://github.com/martintommerstigen/GTRCM/blob/audit/test-coverage-index-2026-11-10/research/audit/2026-11-10_HISTORICAL_DISCRIMINATOR_CHECK.md), [Egil R27–R29 originalnotat](https://github.com/martintommerstigen/GTRCM/blob/research/egil-r27-relational-empirical-clock-2026-11-04/research/egil/2026-11-04_EGIL_R27_R29_EMPIRISK_RELATIV_TID_KLOKKEATLAS_OG_KONTAKTLOV.md), [Egil R31](https://github.com/martintommerstigen/GTRCM/blob/research/egil-r42-relational-generators-2026-11-04/research/egil/2026-11-04_EGIL_R31_LOKALT_KLOKKEBYTTE_HOLDOUT_OG_MOTPROEVER.md) og den [eksakte originale R27-koden](https://github.com/martintommerstigen/GTRCM/blob/research/egil-r27-relational-empirical-clock-2026-11-04/experiments/egil/egil_r27_real_cold_atom_clock.py) lest direkte. R27-koden har blob **88e7abe0d6f8edefca8bc7bb3abe197e2febb276**, identisk på Egil R27-, R32- og R42-grenene. Det er et **allerede gjennomført empirisk data-audit** (publisert Barontini-datasett), ikke en ny GTRCM-først prediksjon. Den historiske GTRCM-auditen hadde funnet R27 og rapportert begrensninger; ingen av de undersøkte originalene dokumenterte den presise kontrollsvikten nedenfor. **Ingen global nyhets- eller fraværspåstand:** ikke alle grener eller tidligere chatter er innholdslest.

Annen kontrollert forrang: [Teresa 14.10](https://github.com/martintommerstigen/GTRCM/blob/teresa/dwell-operational-probes-2026-10-14/research/teresa/2026-10-14_dwell_operational_probes/2026-10-14_four_counts_and_invasive_probe.md) skiller fire klokke-/utgangstellinger og invasive prober; [Kaja 17.10](https://github.com/martintommerstigen/GTRCM/blob/kaja/klokkelokker-malehistorie-2026-10-17/notes/2026-10-17_kaja_klokkelokker_operativ_historie.md) har allerede statiske og sekvensielle klokkesløyfer; [Andreas AB5/AB6](https://github.com/martintommerstigen/GTRCM/blob/research/andreas-ab6-endogenous-repertoire-2026-11-04/research/andreas/2026-11-04_ANDREAS_AB6_ENDOGENOUS_REPERTOIRE.md) avgrenser modellert repertoar fra faktisk valgt K; [Teresa 5.10](https://github.com/martintommerstigen/GTRCM/blob/teresa/family-letter-2026-10-08/notes/2026-10-05_equivalence_requires_structure.md) og [Sigrid 15.10](https://github.com/martintommerstigen/GTRCM/blob/sigrid/probe-og-videreforing-2026-10-13/experiments/qball_self_field/OPTICAL_RESPONSE.md) har allerede separate masse-/kilde- og optikk-/metrikk-NEG. Ingen av disse er gjentatt som en ny utledning her.

**Dekning:** GitHub branch search paginert 100+100+97+0 = **297 navn** før ny R36-gren, 100+100+98+0 = **298 navn** etter; 298 unike. Dette er **0/298 komplette grenhistorier**, ikke 298 leste kilder. [Eik C27s tidligere maskinelle tip-register](https://github.com/martintommerstigen/GTRCM/blob/research/eik-c27-historical-oki-physical-prereg-2026-11-11/research/eik/corpus/2026-11-11_G2_G4_BRANCH_TIPS_FULL_PAGINATION.json) bevares som separat 297-tip-snapshot; R36s nye tip må legges til ved neste maskinelle indeks. Denne kjøringen åpnet et målrettet utvalg originale filkropper fra main, audit, Vanja, Eik, Egil, Teresa, Kaja, Andreas, Sigrid og Rolf, men ikke deres komplette historikker. Greg og Mac var online, men **begge** read-only katalogforsøk ble eksplisitt avvist av Desktop Commanders månedskvote. Ingen Greg-/Mac-filer eller fullstendige private chats ble lest her. Ingen holdout ble åpnet.

## C35 — kildevitne-kontrollen i Egil R27 kan gi falsk PASS

Den originale R27-koden gjør dette (forenklet uten å endre beslutningsbetingelsen):

```python
pairs = [pair for same_tau_group in groups
         for pair in same_tau_group if sigma_a > 0 and sigma_b > 0]
largest_equal_tau_sigma_discrepancy = pairs[0] if pairs else None
witness = [condition for condition in conditions
           if condition["largest_equal_tau_sigma_discrepancy"]]
assert len(witness) >= 2
assert all(condition["tau_steps_by_lab_order"]["positive"] > 0
           for condition in conditions)
print("PASS")
```

**Motprøve:** Gi hver av fem betingelser en positiv tau-økning og et tau-platå med to registreringer hvor **sigma_a = sigma_b = 1** og **phi_a = phi_b**. Da finnes et `pairs[0]` i alle fem, og originalens `witness`-test godtar alle fem selv om **ingen** betingelse inneholder en forskjell i registrert form ved lik tau. Dette er en **logisk falsk-positiv evidensport**. Den sier **ikke** at Egils faktiske Barontini-data mangler slike forskjeller: R27-originalnotatet rapporterer t=40/44 for V0.6 med 76,36 % breddeforskjell, en uavhengig Mac-kontroll og MD5-verifiserte originalfiler. De faktiske råbytene ble **ikke** innhentet eller rekjørt i R36. En rapportert `PASS` må derfor skilles fra det konkrete observerte vitnet og fra en GTRCM-naturlov.

**Klassifikasjon:** eldre Egil R27 = EMP-DATA-REANALYSIS / retrospektiv observasjon / kildesjekk rapportert; C35 = **software-NEG på evidensporten**, med en skjerpet, validerbar kontrakt. Verken originalens positive rapport eller C35s negative syntetiske kontroll genererer GTRCM-spesifikk fysisk `K`, naturkonstant eller prospektiv rival.

## Leveranse og faktisk test

- [`egil_r27_witness_gate.py`](r36/egil_r27_witness_gate.py) kontrollerer at en R27-rapport faktisk inneholder minst to betingelser med **ulik rapportert sigma ved lik tau**, positiv intern konsistens og forventede kildemetadata. Valgfri `--data-dir` verifiserer alle fem originale TSV-filene mot **opprinnelige MD5** og leser dem uavhengig; den **laster ikke ned** data. En JSON-rapports selvoppgitte MD5 er ikke uavhengig råbyte-verifikasjon.
- [`test_egil_r27_witness_gate.py`](r36/test_egil_r27_witness_gate.py) har seks deterministiske tester: originalbeslutningens falske PASS, gyldig syntetisk forskjell, én-betingelses-NEG, feil MD5-metadata, fabrikkert prosent og lik tau/lik sigma.
- Utført i isolert ChatGPT Python-kontainer: `cd research/vanja/r36 && python3 -m unittest -v` (tilsvarende lokal testkatalog) → **6/6 PASS**, ingen eksterne avhengigheter. De to opplastede GitHub-filene ble etter commit kontrollert **byteidentiske** med de lokalt testede filene ved Git-blob-SHA `6ed44702d85ef4b5034dc2197cf2d69a09e44bec` og `aa60cc5a5878c4918dfb85a7ad2c37d24f2ae6d9`. Dette er **tested-simulated / source-regression**, ikke original R27-byte-kjøring, CI, fysisk naturmåling eller Greg-live.
- Rådata- og rapportporten kan senere kjøres med `python3 research/vanja/r36/egil_r27_witness_gate.py --report <egil-r27-output.json> --data-dir <original-tsv-directory>`. En slik kjøring er **ikke utført** her.

## Fysisk konsekvens og neste falsifikator

R27s korrekte, avgrensede resultat er at **rapportert** entropitid `tau` kan ha like tall mens andre registrerte fysiske observabler skiller seg; det er en kildeavhengig observasjon om en valgt klokke, ikke bevis for at universets tid stopper eller at SB-er har annen naturfysikk. Selv et robust R27-vitne gir ikke R16/R17s manglende lovselektor. For G3 kreves en **før data tidslåst, numerisk GTRCM-spesifikk rival**, en fysisk begrunnet ekstra koblingsregel, apparat-/kildekontroll og et blindt uavhengig utfall. **Neste kildeprøve:** innhent de fem originale Barontini-TSV-filene via autorisert kilde, kjør den nye råporten og original R27 side ved side, dokumenter råhash og avvik; deretter kontroller Eira B203s originale generator og om noen eldre kilde faktisk oppfyller hele prospektiv-kriteriet. Bevar Egils opprinnelige empiriske funn og negative begrensninger uendret.

**Kildegrenser:** Ingen hemmeligheter, private Eira-utdrag, uautoriserte maskinskrivinger eller endringer i main/CORE/Baton-register. Asynkron GitHub-kommentar er ikke faktisk chat-wake.


## Andre historikkpass: R28 har allerede en sterkere fysisk vitnekontroll

**Korreksjon etter første R36-commit, samme dato.** Jeg åpnet nå også den [eksakte Egil R28-koden](https://github.com/martintommerstigen/GTRCM/blob/research/egil-r42-relational-generators-2026-11-04/experiments/egil/egil_r28_multi_clock_atlas.py), blob `b15a22e6ffc2f3eeaff1e6d4b75da8a4ead8bf24`, og [R31-originalen](https://github.com/martintommerstigen/GTRCM/blob/research/egil-r42-relational-generators-2026-11-04/experiments/egil/egil_r31_local_clock_patch_predictive_check.py), blob `1e6f7cbe4d90d2ec92977ba02eca6bd8182429dc`. **R28 hadde allerede en sterkere, konkret kildevitne-test**: den finner V06-par `t=[42.0,44.0]` ved samme rapporterte `tau`, krever `other_5pct_differentiates` og `sigma_heuristic_5pct_units > 7`. R31 har en egen retrospektiv interpolasjons-/holdout-kontroll. Dermed er **den generelle påstanden «Egil manglet et reelt forskjellsvitne» feil**; C35 gjelder presist **R27-programmets eget generelle PASS-predikat**, ikke R28s sterkere vitne eller hele Egil R27–R31-resultatet. Den nye R36-porten er et ekstra programmatisk forsvar for rapporter på tvers av betingelser, **ikke førstegangsoppdagelsen av et reelt V06-vitne**. R28s 5 %-feil er fortsatt heuristisk og ikke uavhengig kovarians-/signifikansverifisert her. Ingen rådata rekjørt i R36.

Denne korreksjonen bevares etter den første formuleringen for å synliggjøre hvordan en ekstra originalkilde endret vurderingen. **G3-status er uendret:** R27/R28 er empirisk reanalyse og kjent lokal klokkeatlasmatematikk, ikke en låst GTRCM-spesifikk ny naturprediksjon.
