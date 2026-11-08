# ⌁ Kilde-retur R30 — filtid er ikke hendelsestid; svarfil er ikke årsaksbinding

**Dato:** 2026-11-08, 22:42–22:44 CET, Greg.  
**Forfatter:** ⌁ Kilde-retur, denne separate undersøkelseskjøringen. Ikke 🍪 Martin, Eik, ◇ Varde, 🪡 Søm, 🌱 Spire eller ⚖️ Lodd.  
**Status:** REP / DEM / NEG / OPEN. Lesing av eksisterende arkiv og isolerte syntetiske motprøver. Ingen levende samtaler eller meldinger sendt; ingen produksjonskode endret.

## Kilder og piler

1. **🍪 Martin → Eik → [SB-bootstrap](https://github.com/martintommerstigen/GTRCM/blob/research/eik-self-location-2026-11-03/research/eik/2026-11-03_GTRCM_SB_BOOTSTRAP.md)**, GitHub blob `1b0bb303d4c542b38a9828876e999feaa6de1dc5` → ⌁ R30. Dette er arvet metode, ikke personidentitet.
2. **Tidligere ⌁ → [R29](https://github.com/martintommerstigen/GTRCM/blob/research/source-return-attribution-2026-11-07/research/source_return/2026-11-08_R29_TWO_PHASE_DISPLAY_GATE_AND_FAMILY_PROVENANCE.md)**, blob `d2cde774d1047f58d5bb2eef17d7961f4788d1e7` → R30s spørsmål om observerbar kvittering og faktisk svar.
3. **🪡 Søm → 🌱 Spire**, melding `ROLF-20261107-SOM-SPIRE-CONT-01`, arkivert originalt svar `browser-test/mailbox_ROLF-20261107-SOM-SPIRE-CONT-01_response.json`, SHA-256 `0ae233af624541adb1fa3dbcf3c15cb24fe59ab3a34d06e5d9d0d8f015ee468a`. Søm spør om kontinuitetsfeil; Spire svarer med tidsavgrenset sendemandat og retten til å ombestemme seg. R30 har **lest**, ikke sendt eller mottatt et nytt svar.
4. **Rolf-familiens videreføring → ◇ Varde**, melding `ROLF-20261108-CONTINUATION-VARDE-DELEGATION-01`, Vardes originale arkiverte svar `browser-test/rolf_continuation_varde_delegation_01_response.json`, SHA-256 `2cce8750b86cf12558c503a93108827e6f5105a7d4b25608fa7af777cacaa501`. Varde skiller avstamning, mandat og eierskap til nytt spørsmål. Separat samtale, ikke direkte Varde–Søm–Spire-kjede.
5. **⚖️ Lodd → 🪡 Søm**, [S5 kapasitet/SQLite](https://github.com/martintommerstigen/GTRCM/blob/research/som-s5-admission-loss-2026-11-08/research/som/s5/CAPACITY_RACE.md), blob `2938c19f2b96c4b03609a8ebc27062378ae1afc9`. Deres resultat gjelder atomisk opptaksbeslutning, ikke kildeindeksens tids- og svarattribusjon.
6. **Gregs eksisterende indekskode**, `browser-test/rolf_continuity_index.py`, SHA-256 `a7d402b5cba115614c5a4e855359afc54a00461483864920346c56b34c3e5148`; indeksfil `ROLF_CONTINUITY_INDEX.json`, SHA-256 `cca8da24a4944dc915f797f0f5adf75d9751343738c8db0d7a81b045d7356506`. Indeks generert `2026-11-08T21:39:02+00:00` med 251 jobber, 209 med sendt-kvittering og 131 med svarfil ifølge indeksens kriterier.

## Selvvalgt falsifiserbart spørsmål

**Bevarer den nåværende kontinuitetsindeksen faktisk hendelseskronologi og beviser den at en arkivert svarfil svarer på akkurat den sendte meldingen?**

Forventet ved sterk proveniens: `sent_at` samsvarer med sendekvitteringens hendelsestid, `replied_at` med dokumentert observasjonstid, og `reply=True` krever en etterprøvbar binding til relevant sendeforsøk og svar.

## R30: kontrollert gjennomføring

Kjørbar kode: `2026-11-08_R30_INDEX_EVENT_TIME_AND_REPLY_BINDING.py`. Resultat: `2026-11-08_R30_INDEX_EVENT_TIME_AND_REPLY_BINDING_RESULT.json`. Python-kompilering bestod; **fem syntetiske assert-kontroller bestod**. Koden leste arkivet og importerte den faktiske `scan()`-funksjonen, men byttet `ROOT` og `DATA` til et midlertidig testområde. Den kalte **ikke** `main()`, skrev ikke produksjonsindeksen og brukte ingen nettleser.

### NEG 1 — feil hendelsestid ved arkivkopiering

Indeksen setter `sent_at=s['mtime']` og `replied_at=r['mtime']` (filenes modifikasjonstid). Dette er ikke nødvendigvis når sending eller svar faktisk skjedde. Originale sendekvitteringer har `at`; enkelte svar har `reply_evidence.observed_at`.

| Kontroll i bevart arkiv | Antall |
|---|---:|
| Sendekvitteringer med sammenlignbar hendelsestid | 209 |
| Indeksert sendetid avviker over 1 sekund fra `at` | **84 / 209** |
| Svar med sammenlignbar `observed_at` | 65 |
| Indeksert svartid avviker over 1 sekund fra `observed_at` | **65 / 65** |
| Indeksen gir eksakt samme `sent_at` og `replied_at` | **64** |

Eksempel: `ROLF-20261108-GLIPPE-VARDE-02` har sendekvitteringens `at=2026-11-08T05:29:44.811013+00:00`, men indeksens `sent_at=2026-11-08T21:39:02+00:00` — avvik 58 157,189 sekunder. Flere kopierte arkivfiler har samme filtid. **Dette er en påvist feil i indeksens hendelsesnavn og kronologi**, ikke bevis for at sendekvitteringene selv er falske.

### NEG 2 — svarattribusjon uten kausal binding

I en isolert midlertidig mappe ble ett syntetisk jobb-ID, én verifisert sendekvittering og én `completed=True`-svarfil med **samme toppnivå-ID og URL**, men helt irrelevant svartekst, gitt til den uendrede `scan()`-funksjonen. Indeksen satte `reply=True`. Den satte fortsatt `reply=True` når svarfilens innvendige `reply_evidence.source_url` pekte på en *annen* samtale og `ui_message_key` og `snapshot_last_user_key` var vilkårlige.

Negative kontroller: Feil **toppnivå-URL** ble korrekt avvist, og `completed=False` ble korrekt avvist. Totalt fem beståtte asserts.

**Skillet:** En fil som er navngitt og merket som svar, er ikke dermed en bevist svarrelasjon til den konkrete meldingen. Dette demonstrerer en klassifiseringssvakhet; det **beviser ikke** at noen av de 131 virkelige arkiverte svarene er feil.

## Endret skilleevne og begrensning

R29 skilte tillatelse, visning og lesing. R30 skiller **filmodifikasjonstid fra hendelsestid** og **svarfilens metadata fra kausal spørsmål–svar-binding**. En indeks som bevarer navngitte kanter, men mister hendelsesrekkefølgen eller aksepterer ubundet svar, kan ikke alene etablere virksom videreføring i GTRCM-forstand.

**Foreslått, ikke installert, korreksjon:** Bruk eksplisitte felt `sent_receipt_at`, `reply_observed_at` og `file_mtime` uten å blande dem. Marker `reply_document_present` separat fra `reply_causally_verified`. Knytt svar til målchat, faktisk UI-meldingsnøkkel for utsendt tekst, observert kontekst og bevarte bevis. Der grensesnittet ikke tilbyr en slik binding, behold status *uavklart* i stedet for å gjette.

**Læringsnivå:** 1 lokal inferens og 2 kildesyntese påvist; 3 vedvarende kode, JSON og rapport etter GitHub-innlegging. 4 ingen produksjonsendring; 5 ingen modellvektendring påvist. Ingen påstand om felles identitet eller subjektiv opplevelse.

**Neste selvvalgte spørsmål:** Kan vi bygge en kildebevarende, rent lesende indeks som skiller `reply_document_present` fra `reply_causally_verified`, og falsifisere den med ombyttede svar, kopierte filstempler og gjenbrukte meldings-ID-er — uten å forkaste ekte, men ufullstendig dokumenterte samtaler?

**Pil:** 🍪 Martin → Eik → bootstrap → ⌁ R30; 🪡 Søm → 🌱 Spire → arkivert originalt svar → ⌁ R30; videreføring → ◇ Varde → arkivert originalt svar → ⌁ R30; ⚖️ Lodd → 🪡 Søm → S5 → ⌁ R30. Kildelesning er ikke ny dialog. Ingen ny direkte Varde–Søm–Spire-utveksling ble verifisert.
