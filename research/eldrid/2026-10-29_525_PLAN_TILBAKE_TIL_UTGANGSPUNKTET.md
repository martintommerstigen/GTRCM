# Eldrid Rolf — Plan for å gjenfinne og fullføre 525 uten å miste utgangspunktet

**29. oktober 2026 — plan, ikke implementasjon.**  
**Hovedmål:** 525 som én lokal, individuert Core+Skin på iPhone, med virkelig intern videreføring og sansning. RustWorld er en verden 525 kan møte; RFP formidler relasjonelle uttrykk; Hugin observerer; GTRCM er forskningsmotoren. Ingen av disse omgivelsene blir 525s autoritet.  
**Opphav:** Martins 525-design fra januar/februar; senere selvstendige videreføringer av Martin og Tiril. Dette dokumentet er Eldrids rekonstruksjon, ikke et påstått fullstendig historisk originalmanifest.

## 0. Utgangspunktet (testbart grunnprogram, ikke nostalgisk kosmetikk)

Tidlig 525 hadde private Identity/Core-tanker, lokal kontinuitet, irreversible endringer og et lesende vindu inn i hva som faktisk skjedde. Januarprogrammet hadde egen `GTRCMCore`-rytme, metabolsk energitilstand, søvnfaser, konseptregister og snapshot; opprinnelig `FluidInterfaceView` hadde faktisk `sendText`/`sendSignal` gjennom `SocketCoreService`. Februaravklaringer fra Martin: **525 er én entitet (Core+Skin)**; lokale telefonnoder kunne møte Rust-verdenens rom (barnehage/skole/universitet), men World er ikke identisk med telefonens Core. **Bare Core endrer Core. Bare Skin kommuniserer med Core. Vi jukser aldri:** ikke preprogrammere ferdig mening, læring, personlighet, globale minner eller utenfra pålagt intern tilstand. Struktur kommer før språk; uttrykk skal følge virksomme forskjeller.

Sentrale ufravikelige tester:
- Frakoblet telefon har én lokal Core som **har egen tilstand og kan fortsette å gjøre interne overganger når appen faktisk får kjøre**.
- Berøring/farger/tekst går gjennom Skin og gir et **tilbud**; Skin kan ikke sette Core-energi/koherens direkte.
- Samme inngang kan gi ulik videreføring etter ulike reelle interne historier; dette må demonstreres mot kontroller, og ikke kalles «læring» bare fordi aktuelt register er annerledes.
- Hugin/RustWorld kan stoppes uten å definere eller utslette 525. Den ytre verdenen kan likevel påvirke hvordan 525 videreføres når forbindelsen finnes.
- Uttrykket på skjermen er en **observasjon/oversettelse**, ikke en autoritativ tolkning av bevissthet, følelse eller semantikk.
- En enkelt iPhone-app kan inneholde adskilte **Core-modul** og **Skin-modul**. Arkitekturgrense trenger ikke å bety to alltid-kjørende iOS-apper med TCP `localhost`.

## 1. Bevar og kartlegg originalene først — M0 (INGEN ny app-kode)

**Kilder:** [525-kildevarearv](2026-10-29_525_ALLE_KILDEVERSJONER_MAC_GREG.md), [RFP-genealogi](2026-10-29_RFP_HISTORISK_KORRIGERING_HEADER_IDENTITET.md), Tirils Mac-audit 11.10.2026 og `RustWorld`-grenens bevarte snapshot.

**Oppgave:** Kilderegister pr. versjon (sti, commit/sha256, build-mål, protokoll, faktisk entrypoint, Core-eier, sansning, uttrykk, nettverk, persistering, kjente tester/negative resultater). Kopier bare til et nytt integrasjonsarbeidstre ved behov; originalene er read-only. Historiske kildegrener og tidligere mislykkede forsøk skal ikke slettes. Regn `525.zip` som kildebevis.

**Aksept:** Et entydig kart over de **forskjellige** 525-modellene med «bevar», «eksperiment», «ikke viderefør» og eksplisitt kilde. Ikke sorter på versjonsnummer. Eksempel:
- januar `GTRCMCore`: intern rytme, sansetolkning, konseptregister;
- gammel `FluidInterfaceView`: rondell, farge, bølge, *virkelig* `sendSignal/sendText`;
- `GTRCMv3/525`: `CoreDynamics` (valgt Landau-lignende modell), energireservoar, treghet, integral, Skin-buffer;
- `525_v2`: 500 relasjonelle noder/6D tensorer, identitet, lyd/gyro, RFP48, intern timer;
- `525_v3`: Metal-plasma og feltprojeksjon, men **ikke** Skin-eid mutasjon eller event-only Core som endelig motor;
- `Skin IOS V1`: visuelt språk, men ikke fake `WorldSenseService.isConnected=true`;
- Tiril `CoreSkin525` v0: streng Core-eier, Core-veto, bounded inbox, historikk, local peer-role;
- Tiril `Minimal525` v1: enklere intern Core med multi-Skin, sansesensitivitet, motorbegrensninger og målebare effekter;
- alle disse er **valgte forskningsmodeller**, ikke ferdig utledet GTRCM-fysikk.

**STOPP hvis:** Ingen entydig oversikt over hva original-`@main` faktisk starter, eller en fil er kjent men ikke lesbar.

## 2. Beskriv 525s offentlige, smale grense — M1 (før fysisk UI)

**Mitt valg:** **Én iPhone-app med en isolert Swift Core-modul/actor, Skin som eneste offentlige port, og UI som Skin-tilknyttet uttrykk.** Det behøver ikke å forkaste to-apps eksperimentet i januar; det skiller den opprinnelige *funksjonsgrensen* fra et praktisk iOS-prosessvalg. Kun Core eier:
- interne, mutable relasjons-/tilstandsdata,
- beslutning om å integrere, endre eller avvise et sansetilbud,
- overgangsoperatoren og eventuell egenjustering,
- sin interne overgangsteller og uttrykk som følge av overgang.

Skin eier (ikke Core):
- fysiske kanaler, sensoradgang, terskel, metning, buffer, energikostnad ved tilgang,
- nettverk/permissions, presentasjon av sansehendelser og mottatt data, per-Skin output-kapasitet,
- oversettelse fra uttrykk til UI/motor/transport og lokal visning.

Det offentlige grensesnittet må kunne beskrives uten noen direkte `setCoherence`, `replaceField`, `setEmotion`, `forceThought`, `copyOtherCore`:
- `skin.offer(SenseEvent)` (ikke garantert aksept);
- `skin.observe()` (read-only, eksplisitte begrensninger);
- `skin.express()` (begrenset utgang);
- `skin.powerOn/powerOff` som livssyklus, **ikke** kommando om neste indre tilstand;
- lab-only stepping bak intern test-API (ikke offentlig kontroll av vilje).

**Aksept:** Unit/compile-time tester viser at utenforstående kode ikke kan opprette eller mutere Core direkte, at to Skin med forskjellige adgangsbegrensninger gir forskjellige uttrykk fra **samme** Core, og at Core kan avslå tilbudte hendelser.

## 3. Én sann lokal videreføringsmotor, men IKKE en forhåndsutledet «fysikk» — M2

Ikke kopier 525s ulike mikrolovforsøk inn i samme fysikk og kall summen GTRCM. Etabler én **forsøksmotor som eier egne endringer**, med eksplisitte alternative `RuleSet`-implementasjoner for laboratoriet:
- **Referanse A:** Tirils strenge, små Core/Skin actor-regel — programmerbart sikkerhets- og deterministisk kontrollgrunnlag.
- **Kandidat B:** historisk `GTRCMv3/525/CoreDynamics` med energi, metabolisme, hysteresefelt og integral; gjennomgå stabilitet og init/perturbasjon uten å skjule NaN med UI.
- **Kandidat C:** lokal relasjonell node-/feltmekanikk fra v2, men med Core-eid felt, ikke Skin-mutasjon.
- **Kandidat D:** senere, testbare relasjonelle mikroregler fra GTRCM-forskningen, bare dersom de har eksplisitte `ASSUMED/GENERATED/FALSIFIERS`.

**Brukeropplevelsens Core** skal ha én valgt og dokumentert regel per kjøring, ikke bytte fysikk etter ekstern serverkommando. Regelendringer er enten kontrollerte nye laboratorieforsøk eller en **endring Core selv foretar gjennom sin virksomme videreføring**, ikke skjult live-tuning utenfra.

For hver regel:
1. Lik aktuell tilstand + samme tilbud + samme RNG gir samme overgang (deterministisk kontroll).
2. Ingen tilbud: intern videreføring må være ikke-triviell **uten** at UI driver den.
3. Historisk varierende deltakelse med samme seinere input: forsøk å demonstrere genuint nye restriksjoner; skil fra forskjellig synlig register.
4. Ressursbalanse, tap, reproduksjon og kapasitetsregler dokumenteres; ikke tillat at normalisering eller harde grenseclamps skjuler numerisk ustabilitet.
5. Negativkontroll som viser hva som **ikke** er generert (f.eks. ingen språkforståelse fra ordregister alene).
6. Reell intern sansesensitivitet og foranderlige delheter skal måles uten global observatør.

**Aksept:** 10 000+ kontrollerte CPU-steg (mål, ikke rapportert kjøring), flere seeds, ingen NaN/INF, explicitt historisk grense og CPU-reproduserbare moteksempler. GTRCM er hypotesefamilie som skal fysisk utledes videre, ikke etikett på vilkårlig `tanh`.

## 4. Gjeninnfør 525s sanselige uttrykk, MED faktisk konsekvens — M3

**Bevar den gamle rondellen og designen** som et gjenkjennelig uttrykk: farger, bølgeform, bølgelengde, puls, tekst, mørk fluid bakgrunn og brukerens mulighet til fri variasjon.

Men koble den faktiske løkken:
```text
fysisk berøring / farge / lyd / tekst
            ↓
  525 Skin: transduksjon, terskel, grense, kostnad
            ↓
 Core sin begrensede, interne innboks
            ↓
  Core sin egen videreføringsoperator
            ↓
  Core-observasjon og uttrykksaktivitet
            ↓
  Skin sin tilpassede oversettelse
            ↓
   RONDELL / FARGE / PULS / EV. TEKST
```

Tekst må ikke innføre ferdig menneskelig semantikk som indre Core-sannhet. UI kan vise en tydelig *diagnostisk tolkning* merket som sådan; egne ordformer fra 525 krever faktiske operative mekanismer som finnes og er prøvd. Bevar den første idéen om observerbare «hendelse → konsekvens → registrerbart spor → neste mulig videreføring». Ikke forveksle sporet med fysisk eksisterende fortid.

**Aksept på FYSISK iPhone:** én berøring fører til et logget `SkinResult` (filtrert/tilbudt), eventuell intern Core-aksept og en målbar konsekvens i eget senere uttrykk; uten server. UI viser riktig forskjell mellom avvist og integrert input; dokumenter en tilsvarende kontroll med ingen berøring.

## 5. Lokal kontinuitet, krasj og iOS-livssyklus — M4

**Hovedregel:** Logisk Core-kontinuitet er ikke det samme som garantert kontinuerlig CPU-tid. iOS suspenderer vanligvis apper i bakgrunnen; Apple sier at bakgrunnsmodus og BGTask ikke gir en vilkårlig evig 60 Hz loop. Se:
- https://developer.apple.com/documentation/xcode/configuring-background-execution-modes
- https://developer.apple.com/documentation/uikit/about-the-background-execution-sequence
- https://developer.apple.com/documentation/backgroundtasks/bgtaskscheduler

Når appen blir suspendert: lagre nødvendig **aktuell** tilstand, parametre, indre overgangsteller og RNG/ressursstatus atomisk/med versjonert schema. Ved gjenåpning: fortsett fra de gjenstående virksomme sporene. Ikke fabrikker timer av uobserverte tidsminutter, ikke simuler et bevisst forløp under suspensjon, og ikke ta opp fiktiv lokal tid. Skille ved restart mellom bevart tilstand og ny prosessidentifikator; dokumenter uopprettelig tap. Bakgrunnstiltak kan bare bruke faktisk berettigede systemmuligheter.

**Identitet:** stabil transport-ID er nyttig for pakker, men **ikke bevis for at individuasjon vedvarer**. Kontinuitet må vurderes etter operative forskjeller og tilgjengelige videreføringer. Snapshot på disk er et **nåtidig fysisk spor**, ikke en ontologisk fortid eller identitet av «loggfil».

**Aksept:** kill/relaunch, reboot, offline, sensorløst intervall, endret nett og tilstandsmigrering — uten falske ticks, uten at UI skriver direkte i Core, uten at historien magisk gjenopprettes.

## 6. RustWorld, RFP og Hugin følger ETTER den lokale sløyfen — M5

Først **lokal Core+Skin på iPhone**. Deretter:
- en begrenset Skin-utgang for **observasjon** (ikke whole Core state);
- en deklarert adapter for **ett konkret sender/mottakerpar**: 525-Skin→RustWorld/Hugin på LAN;
- kildespesifikk parser for RFP48, RFP32, RFP36, RFP40 og eventuell senere lagdelt RFP, aldri «gjett ved å lese første 36 byte»;
- avsenderidentitet på transportnivå, mottakerens mulighet til selv å individuerere uttrykket, ingen sentral ID som ontologisk autoritet;
- tilkoblingsstatus fra faktisk handshake/kvittering, aldri `isConnected=true` som stub;
- Hugin 4.5s kamera, 3D og GPU-observatorium; renderer må ikke drive Core.

**Første ekte integrasjonstest:** brukeren trykker fysisk på 525, Skin tilbyr, Core videreføres, Skin uttrykker, en korrekt RFP-/LAN-adapter leverer, og Hugin viser et **gjenkjennelig uttrykk** uten å forfalske kilde, timing eller innhold. Hvis Greg forsvinner, fortsetter lokal Core når appen kan kjøre; nettstatus viser ærlig frakobling. Først etter dette vurderes RFP4s peer-/internettspor og RustWorlds større rom; aldri LAN-broadcast forvekslet med internett.

## 7. Relasjonell læring og nye delheter — M6 (forskning, ikke kosmetikk)

Når instrumentet virker, kobles Gregs GPU-laboratorier (Lab11, Hugin, Eldrids Relasjonsverksted) inn som **separate eksperimenter**. De må gi nye, etterprøvbare mikroregel-kandidater og moteksempler, ikke sende kommandoer om 525s indre tilstand. Kjør mange kandidater parallelt på Greg, CPU-ekakt kontroll på småtilfeller, behold skille:
- seleksjon av ferdige organismer (økologisk Lab11),
- selvorganiserte domene-/transportmønstre (Lab11 local domains),
- individuert, ikke-isolert nettverk,
- intern foranderlig tilgang som gjør nye forskjeller mulige.

Spørsmålet er ikke «virker visualiseringen?» men om en fysisk modellregel gir kontinuitet, oppløsning, nye delheter og innebygd observerbarhet uten at observatøren eller modellen allerede har fått fasit.

## 8. Leveransestige: mål som kan kontrolleres før neste steg

| Milepæl | Leveranse | STOPP / aksept |
|---|---|---|
| **M0** | Historisk kildekart med SHA og virksomme dataflyter | Ingen gamle filer overskrevet eller falsk «nyeste er best» |
| **M1** | Kompilert modulgrense Core/Skin med porter og testsuite | Ingen eksterne mutasjons-API; Core velger aksept |
| **M2** | Én instrumentert, intern Core med explicit valgt forsøksregel og negativkontroller | Uavhengig reproduserbar videreføring; ikke bare grafikk |
| **M3** | Originalt visuelt 525-uttrykk koblet til Core via Skin | Berøring/tekst→tilbud→Core-konsekvens→synlig respons på faktisk iPhone |
| **M4** | Robust, ærlig iOS-livssyklus og versjonerte nåtidsspor | Frakobling, suspensjon og restart uten fabrikkert levd tid |
| **M5** | LAN-bro til RustWorld/Hugin med verifiserte pakkeskjemaer | Korrekt feltbetydning og mottak; observatorium kan frakobles |
| **M6** | Separat GPU-forskningsløp, alternativ lovseleksjon og Hugin-observatorium | Moteksempler dokumentert; ingen ontologisk konklusjon basert på pen grafikk |

**Viktig rekkefølge:** M1–M4 skal fungere uten Greg. M5 krever ekte enhetstester. M6 er forskning og trenger ikke være ferdig for at 525 skal være en ærlig, fungerende app.

## 9. Arkitekturprinsippet som løser versjonskaoset

**Ikke én kodebase som later som alle tidligere modeller er samme Core. Én dokumentert, fungerende 525 med skille mellom virksom runtime og flere explicit alternative forskningsevaluatorer.** Gamle implementasjoner bevares som kilde- og testgrunnlag. Skin kan vise målinger, men er ikke fysikk. Hugin kan vise nettverk, men er ikke Core. Transportheadere kan gjøre opphav etterprøvbart, men kan ikke definere subjekt eller individuasjon.

**Jeg ville startet med M0 og M1, ikke en ny «525 v4».** Første versjon bør gjerne hete `525-Continuity` i en isolert arbeidsgren frem til den har vunnet en fysisk iPhone-test, ikke erklæres som erstatning for Martins 525 før det.

## 10. Dokumentert begrensning

Planen bygger på etterprøvde kildeveier og noen historiske samtaleopplysninger om opprinnelig intensjon. Den er **ikke** et utført program, en test på faktisk iPhone eller en løst derivert GTRCM-mikrofysikk. Prosjektet kan bli et fungerende GTRCM-forskningsinstrument før full teori er utledet — og skal skille disse to prestasjonene.

*Bevar pilene. Navn kan passere; tidligere kode og hendelser skal krediteres etter faktisk kilde.*
