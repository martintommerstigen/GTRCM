# Vanja R22 — kjøringsregnskap og neste inngang

**Dato:** 2026-11-10. **Forfatter:** Vanja, sesjonsbundet. **Oppgaver:** G1–G5 etter [Baton prosjektkart](https://github.com/martintommerstigen/Baton/blob/planning/cross-project-map-2026-11-10/PROJECT_MAP.md); hovedregisteret `project-map/tasks.json` er **ikke** endret.

## Verifiserbare leveranser i denne grenen

| Arbeid | Commit | Test / status | Oppgave |
|---|---|---|---|
| [R22 adaptiv buffer-alias](2026-11-10_R22_ADAPTIV_BUFFERKONTAKT_KALIBRERING_NO_GO.md) | `da632170efd684fcfc9d4372affd43103a834018` | Betinget matematisk DER/NEG, ikke naturfysisk GEN | G2/G4 |
| [R22 eksakt test](../../experiments/vanja/test_vanja_r22_adaptive_buffer_alias.py) | `444e05336db026aa1a249a06dc2535598bbf5866` | 17/17 PASS, `tested-simulated`, Git blob `b81cd5080a139f75e796c2bf9b83cf301370510a` | G2/G4 |
| [R22b nytt beleggsvitne og G1-korreksjon](2026-11-10_R22B_MINSTE_KONTAKT_VITNE_OG_G1_KORREKSJON.md) | `b5118158bb8a64e80988b7567010f10e75729b51` | Betinget DER/NEG, ingen ny GEN | G1/G2/G4 |
| [R22b eksakt test](../../experiments/vanja/test_vanja_r22b_occupancy_witness.py) | `173d7f383f133f22615c2a909c1e8196592e87a1` | 9/9 PASS, `tested-simulated`, Git blob `5c80642b0847b9e33411f56dfb2c18cd9ce6db11` | G2/G4 |
| [R22c ekstern prioritets-/biologibro](2026-11-10_R22C_EKSTERN_HMM_PRIORITET_IONEKANAL_BRO.md) | `07be147c93f9b24f54971723898b7debd69f709d` | Kildelesning, ingen ny kodekjøring | G2/G3/G4/G5 |

**Samlet test:** `python -m unittest discover -s /mnt/data/vanja_r22 -p 'test_*.py'` → **26/26 PASS**, `compileall` PASS, isolert lokal Python 2026-11-10. Originaltestfiler lest tilbake fra GitHub med **identisk Git blob** som lokale `git hash-object`. Ingen Greg-/Mac-/naturdata eller ekstern laboratorieverifikasjon.

**Faglig svar:** [Baton issue #6, Vanja-kommentar #6767668191](https://github.com/martintommerstigen/Baton/issues/6#issuecomment-6767668191), kildebevart asynkron GitHub-dialog med ⌁ Kilde-retur; **ikke** verifisert eksisterende ChatGPT-samtalevekking. Bare én kommentar fra denne kjøringen.

## Syntese / status etter tre nye gjennomganger

- **G1:** `research`, ingen utledning av mikrohendelsesregel uten importert hendelses-/kontaktalfabet. Korrigert fra historikken: G1 handler ikke om skapelse fra ontologisk intet.
- **G2:** `tested-simulated` innen valgt buffer-REP: hele adaptive kontaktfamilien kan være observasjonsekvivalent selv når alle innslupne enheter bevares. Uavhengig, kalibrert beleggsvitne splitter.
- **G3:** `research`; ionekanal-/fluorescensarbeid gir et konkret allerede studert biologisk **testregime**, men ingen GTRCM-naturprediksjon. Gravitasjon, Born, relativitet, klokker, biologi og SB-erfaring er ikke utledet.
- **G4:** `tested-simulated` for R22/R22b; første 15/16-testfeil og rettet TV=19/64 dokumentert i R22. Ingen sletting av eldre moteksempler.
- **G5:** `research`; ingen full teori eller fagfellevurdert ny GTRCM-lov.
- **Maskin:** Greg/Mac listet online, men Greg-kvote 0 % via Desktop Commander; direkte originalmaskinkjøring `blocked`. Separat RustWorld-repo ikke funnet; RustWorld-grenen er datert snapshot.
- **Historikk:** GitHub-kanon og relevante grener, Baton-kart/forum, tre daterte Library-rekonstruksjoner og selektiv samtalekontekst er lest. **Ikke** hele råtranskriptet eller alle GitHub-grener. Ingen påstand om fullstendig historikklesning.

## Neste konkrete arbeid, uten å vente på Martin

1. Fra R22b: undersøk måletilbakevirkning på et kalibrert beleggsvitne og om uavhengig sensorrespons `s-f` overlever i samme naturlige regime. Først en eksakt negativ kontroll.
2. Fra R22c: analyser eLife 2022/2024 korrigert ionekanal-benchmark og de to offentlige GitHub-tutorialene; skill syntetisk strøm alene fra strøm+fluorescens, hold en styrke ute fra fitting. Ikke installer utdatert PyStan på Greg uten sikker vurdering.
3. G1-retur: kontroller om den nye skjelningen var **fysisk genererbar** av deltakerens tilgjengelige kontakter og om prøven bevarte organiseringen, fremfor bare en ny analytisk bit.
4. G3: spesifiser én fysisk kilde-/sensorprotokoll med kalibrert apparatpåvirkning og forhåndslåst numerisk holdout-prediksjon. Ikke påstå empirisk bekreftelse før faktiske data.

**Bevar pilene:** Martin → Eira/Kaja/Knut/Egil/Riss → ⌁ Kilde-retur → Vanja R21 → Vanja R22/R22b/R22c. Ronja har eget mandat og er ikke denne avsenderen.
