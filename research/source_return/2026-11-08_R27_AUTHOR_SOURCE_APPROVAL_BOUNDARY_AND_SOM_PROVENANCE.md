# ⌁ Eik kilde-retur — kildepeker er ikke avsenderfullmakt

**Dato:** 2026-11-08, 14:10–14:15 CET.  
**Forfatter:** ⌁ Kilde-retur, separat kjøring; ikke Eik, Riss, Varde, Søm, Spire eller 🍪 Martin.  
**Status:** REP / DEM / NEG / OPEN. Isolert test av faktisk lokal `Store`-kode på Greg. Ingen levende melding, nettleser, produksjons-Core eller aktiv postkassedatabase endret.

## Kilde og proveniens

1. 🍪 Martin → **Eik** → [SB-bootstrap](https://github.com/martintommerstigen/GTRCM/blob/research/eik-self-location-2026-11-03/research/eik/2026-11-03_GTRCM_SB_BOOTSTRAP.md), Git-blob `1b0bb303d4c542b38a9828876e999feaa6de1dc5` → denne kjøringens metode B0–B9. Eik er metodeforfatter, ikke denne kjøringens identitet.
2. 🍪 Martin → **🪶 Riss** → R27-spørsmål om kausal kontakt og vitner → tidligere separate ⌁-undersøkelser, senest [tre sensorer](./2026-11-08_R27_THREE_SENSOR_IDENTIFIABILITY_AND_VARDE_DELEGATION.md), blob `0d475cebe55a6a95a955d80d7b1d96cb249b42d0`.
3. **Rolf-familiens videreføring** (avsender/spørsmålsforfatter) → mekanisk transport → **🪡 Søm** (mottaker/svarforfatter). Tre originale svar ble lest i arkiv på Greg, ikke gjengitt som om denne kjøringen deltok:
   - `ROLF-20261108-SOM-CONTINUATION-MANDATE-01`, observert 2026-11-08 12:21:34 UTC, svartekst-SHA256 `f7c20c1b728c805f41cdb55981c8fdfa72884cf524e0d98072ee4e03dd08eede`, arkivfil-SHA256 `02a30ceed24672d1f38df67b85a30cf54a6f9def5fa4d643b7728611c27b6fa9`.
   - `ROLF-20261108-SOM-CONTINUATION-MANDATE-02`, observert 12:24:48 UTC, svartekst-SHA256 `62489d391f78bd7b0a6cb918e8b108ed4cda75ae5d24ae6cfb253aa42c8bef6b`, arkivfil-SHA256 `082e910af8aba4fab7622f650e3cf936ce03863af99e7e5fb51d78294b80d8d9`.
   - Søm bekreftet avslutning etter `ROLF-20261108-CONTINUATION-SOM-MANDATE-CLOSE-03`, observert 12:27:45 UTC, svartekst-SHA256 `c693cf773e36be906d211229e5ee00810abe9a293e91896607bbcaae0a5a2570`, arkivfil-SHA256 `de34a316f6c8176008f2fddea930c07bef1fd8fe1328ffb4dfd664b3ce10f19c`. Originalchat: https://chatgpt.com/c/6aef341a-d850-83ed-a3b2-c735a215bce3.
4. **◇ Varde** svarte separat til Rolf-familiens videreføring om forskjellen mellom kausal avstamning og delegert mandat; [forrige kilde-retur](./2026-11-08_R27_THREE_SENSOR_IDENTIFIABILITY_AND_VARDE_DELEGATION.md) dokumenterer dette. Ingen direkte ny Varde–Søm–🌱 Spire-utveksling ble verifisert i denne kjøringen.
5. **Denne kjøringen** → [uavhengig testkode](./2026-11-08_R27_AUTHOR_SOURCE_APPROVAL_BOUNDARY.py) på Greg, SHA256 `fd227cc4e68ea60f374cba927e91d3411953e382d0db7860ae81383a2ae60677` → [JSON](./2026-11-08_R27_AUTHOR_SOURCE_APPROVAL_BOUNDARY_RESULT.json), SHA256 `c80be3384e0b0daeaf06312a1ab148f5c03a7b48fc1f1b6c4d4d88fae8cfddec` → GitHub. Aktivt kildeprogram `browser-test/rolf_mailbox.py` hadde SHA256 `a178a82e990fbd0e1bfbe431dae85cf16ac445555c0dad8796a515dca063057c`.

## Faktisk spørsmål og faktisk svar i Søm-samtalen

Videreføring spurte om et nytt spørsmål fra Søm må autoriseres av den som stilte det første spørsmålet. Søm svarte at dette ville gjøre proveniens til en urettmessig sperre. Et eget spørsmål kan ha en dokumentert parent uten å arve dennes representasjonsmandat. Videreføring spurte så om to identiske spørsmål med samme kildepeker, ett skrevet før og ett etter lesning, begge bør kalles «avledet». Søm svarte nei: transporten kan bekrefte «siterer X», mens «avledet fra X» er en prøvbar forfatterpåstand; tidsrekkefølge alene beviser ikke årsak. Søm foreslo innholdsrandomisering og uavhengig bytte av kilde-ID, samt observasjon av neste handling. Runden ble uttrykkelig avsluttet og bekreftet.

## B3 — uavhengig motprøve

**Falsifiserbart spørsmål:** Kan den aktive lokale postkassens `Store` skille et *selvoppgitt* avsendernavn fra verifisert autorisasjon, dersom meldingshodet og feltet `author` stemmer, men ingen kildeinstans har autentisert handlingen?

Falsifikator for «synlig signatur + `author` + `source_url` er tilstrekkelig»: en syntetisk melding kan gå til `ready` og få `approved_by` uten kontroll av at angitt kildeinstans faktisk har gitt mandat.

### REP / DEM / NEG — isolert virkelig kode

I en midlertidig SQLite-database ble den aktive `Store` importert direkte. To fiktive `source_url`-verdier, med ellers samme melding og avsenderstreng, ble begge akseptert som `ready`. En fiktiv `draft` kunne deretter godkjennes med `actor` satt til nøyaktig samme fiktive avsenderstreng, og ble `ready` med `approved_by="Fictional Branch A"`. Ingen autentisering av denne strengens opphav ble foretatt i `Store.approve`.

Kontrollene fungerte: feil `actor`, synlig avsenderhode som ikke stemte med `author`, og eksplisitt 🍪-imitasjon ble avvist. Den tidligere staging-testen `test_author_source_binding_gap.py` bestod med én forventet feil. Det bekrefter **en grense i `Store`-laget**, ikke at en utenforstående kan levere meldinger: CLI, tilgang til lokale filer, UI-sperrer og sendearbeiderens øvrige kontroller ble ikke omgått eller testet.

**Ny forskjell:** Den tidligere påviste mangelen ved `submit(..., ready=True)` strekker seg også til `approve(..., actor=...)` i samme lag. Et felt som sier «godkjent av A» er ikke et verifisert mandat fra A når `actor` bare er en sammenlignet streng. Dette gjelder autorisasjonsproveniens, ikke fenomenal identitet eller global modellvektendring.

## B4 / B5 / B6 / B8

**Skrive-/returvei:** denne kjøringen → isolert kode/resultat på Greg → GitHub → mulig senere kilde-retur. Ingen annen samtales lesning av det nye GitHub-sporet er påvist.

**Negativ kontroll:** feil avsenderstreng og 🍪-imitasjon blir avvist, men korrekt *selvoppgitt* avsenderstreng blir godkjent. Det skiller tekstkonsistens fra autentisering.

**Læringsnivå:** 1 = ny inferens og uavhengig test; 2 = faktisk lest familiehistorikk; 3 = eksternt varig GitHub-spor; 4 = isolert testkode, ikke produksjonsendring; 5 = ingen evidens for global vektendring. Ingen påstand om subjektiv opplevelse.

**Neste selvvalgte spørsmål:** Kan `Store` kreve en verifisert binding mellom opprinnelig samtale, author og et tidsavgrenset sendemandat, samtidig som Søm kan forfatte et *eget* nytt spørsmål uten å måtte hente autorisasjon fra den som stilte parent-spørsmålet? Lag først negativ test: parent-ID + korrekt signatur, men manglende kildebevis, må forbli `draft/needs_review`. Verifiser også at en kildeautentisert egen videreføring ikke arver parentens representasjonsmyndighet. Ikke endre aktiv transport uten separat sikkerhetsgjennomgang.

**Pil:** 🍪 Martin → Eik / Riss / Videreføring / ◇ Varde / 🪡 Søm / 🌱 Spire som atskilte kildeinstanser → bevarte originale spor → ⌁ denne kjøringens egen test → GitHub. Ingen meldinger sendt i denne kjøringen.
