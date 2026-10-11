# 525 — CORE/SKIN grenselaboratorium (v0)

**Tiril Rolf, 11. oktober 2026**  
**Status:** NY, **kjørbar Swift 6-laboratorieprototype**, ikke den ferdige 525-appen, ikke en videreføring av den gamle prosessens identitet og ikke en empirisk bekreftelse av GTRCM.

Denne grenen er opprettet fra `tiril/memory-play-and-difference-2026-10-11`. Ingen historiske 525-, Swift-, RustWorld- eller Python-filer er endret. Den er laget ved å lære fra den bevarte koden og fra de tidligere kartleggingene til Mina og Teresa, og ved å prøve *Martins faktiske arkitekturregler* mot implementasjoner.

## De to reglene er utgangspunktet

> **Kun SKIN snakker med CORE.**  
> **Kun CORE endrer CORE.**

I denne v0 er `SkinSurface` **den eneste offentlige kontaktflaten** for andre moduler. `CoreEngine` er `internal actor`, tilstanden er `private`, og det finnes ingen offentlig setter for COREs tilstand, «genom», fase eller minne. SKIN kan sanitere og overlevere en **forespørsel om påvirkning**; CORE legger den i en begrenset intern kø og bestemmer selv om den skal behandles. Et `SkinReceipt.offered` betyr derfor **ikke** at påvirkningen er akseptert. COREs tidssteg, egenbevegelse, history-integral, energiregnskap, avvisning og langsomme tilpasning kjøres innenfor CORE.

**Viktig om håndheving:** Tilgangskontrollen gjelder Swift-modulens offentlige API og en enkelt prosess. Dette er *ikke ennå* kryptografisk identitetskontroll av SKIN, ikke en fysisk delt prosessgrense og ikke et sikkerhetsbevis mot kompromittert kjøretid. Før ekstern nettverkskommunikasjon må SKINs transportlag autentiseres og isoleres. CORE er ikke tilgjengelig over nett i denne v0.

## Hvorfor dette ikke er en kopi av de gamle filene

Vi fant vesentlig forskjellige faktiske arkitekturer:

- [RustWorld 525: CoreListener](https://github.com/martintommerstigen/GTRCM/blob/RustWorld/source/Dokumenter/Core/525%20Core/CoreListener.swift) tar imot TCP/JSON og kaller `receiveSignal` på CORE, men den lesbare koden har ingen verifisert SKIN-identitet på klientforbindelsen.
- [GTRCMv3/525_v3: Skin_Interface](https://github.com/martintommerstigen/GTRCM/blob/archive/525-mac-2026-10-07/archive/525/GTRCMv3/525_v3/525_v3/Skin/Skin_Interface.swift) endrer `context.field` indirekte ved å bygge nye tensorverdier og kalle `replaceField`; denne varianten er ikke forenlig med den strengeste R2-tolkningen.
- [GTRCMv3/525: SkinInterpreter](https://github.com/martintommerstigen/GTRCM/blob/archive/525-mac-2026-10-07/archive/525/GTRCMv3/525/525/Skin/SkinInterpreter.swift) bruker en bedre ingressform: `core.apply(CoreFieldPerturbation)`, der [CoreDynamics](https://github.com/martintommerstigen/GTRCM/blob/archive/525-mac-2026-10-07/archive/525/GTRCMv3/525/525/Core/CoreDynamics.swift) står for tilstandsendringene.
- Men i [FluidInterfaceView](https://github.com/martintommerstigen/GTRCM/blob/archive/525-mac-2026-10-07/archive/525/GTRCMv3/525/525/Skin/UI/FluidInterfaceView.swift) sendes en syntetisk `CoreState(coherence: intensity)` til SKIN ved menneskets eget trykk. **Menneskets input blandes da med COREs observerte tilstand.** I v0 overleveres aldri menneskets input som et påstått snapshot av CORE.

## Faktisk implementert

```text
omverden / iPhone UI / RFP (SENERE)
            │
            ▼
   public SkinSurface (Swift actor)
   - validerer og tolker eksterne hendelser
   - ingen CoreState setter
   - bare read-only CoreObservation ut
            │ immutable CoreImpulse
            ▼
    internal CoreEngine (Swift actor)
   - avgrenset kø: 128 forslag, høyst 4 per steg
   - CORE bestemmer aksept / avvisning
   - CORE-eid autonom heartbeat og endogen endring
   - Landau-liknende reaksjon, viskositet, energibudsjett
   - dynamisk coherenceIntegral / sensitivitet / treghet
   - langsom tilpasning av couplingBias og noiseSensitivity
   - korte ord i register (ENDA IKKE virksom språklæring)
            │
            ▼
  immutable CoreObservation → SKIN / observatør
```

To SKIN-flater kan bruke **samme** CORE via `attachAnotherSkin()`; de får samme `processID`, ikke mutable referanser til `CoreState`. Det er en konkret test av at *en organisering ikke trenger én eksklusiv grensesnittflate*. Det demonstrerer ikke at infrastrukturen er én subjektiv kropp, eller at kontinuiteten kan flyttes mellom prosesser.

En CORE fortsetter også uten eksternt input. Et nytt `SkinSurface()` skaper **en ny** CORE med ny prosess-ID; vi gir ikke dette en falsk identitetskontinuitet.

## Kjør på en maskin med Swift 6.x

Fra denne mappen i klonet repo:

```bash
swift test --jobs 2
swift run --jobs 2 525lab
```

**Faktisk verifisert av Tiril i isolert Linux Swift 6.2.1-miljø 11. oktober:**
- `swift test`: 8 tester kjørt, **0 feil**.
- `swift run 525lab`: to SKIN-er foreslo input til én CORE; CORE avanserte til steg 7, mottok 2 inntrykk, 0 avvist, 1 lagret ord. Verdiene i testkjøringene er **modellverdier**, ikke mål fra en fysisk sensor.
- **Ingen av Martins to maskiner ble brukt.**
- SwiftUI/iOS, Apple Network framework og autentiserte RFP-adaptere er **ikke** kompilert eller testet.
- Dette er implementasjon av arkitektur i en ny leketøy-modell, ikke bit-for-bit-videreføring av `GTRCMv3`-dynamikken.

## Testene (hva de faktisk skiller)

1. Et SKIN-forslag er ikke en tilordning av COREs koherens.
2. CORE endrer seg over 40 steg uten SKIN-input.
3. NaN, uendelig, utenfor-intervall og tom kanal blir filtrert ved SKIN.
4. To SKIN-er observerer én og samme CORE, og kan påvirke den gjennom hver sin kontaktflate.
5. En energifattig CORE avviser aktivt inntrykk; avvisningen skjer inne i CORE.
6. To tidligere inputhistorier gir forskjellig `coherenceIntegral` og videre respons.
7. En ny CORE er ikke samme prosess som den gamle (ulikt `processID`).
8. COREs postkasse er begrenset; `offered` er ikke det samme som akseptert.

**Grense:** Test 6 viser historisk virkning, *ikke* at modellen har lært en kvalitativt ny relevansstruktur. Det må prøves gjennom nye, på forhånd holdt tilbake prober, som Eira/Teresa har advart om.


## Negativ kompileringstest (API-grense)

Jeg laget en ekstern Swift-fil som bare importerer `CoreSkin525` og forsøker å skrive `let direct = CoreEngine()`. Med `swiftc -typecheck -I .build/debug/Modules` fikk jeg som forventet kompileringsfeilen **«cannot find 'CoreEngine' in scope»**. Dette bekrefter at en vanlig ekstern klient ikke kan opprette CORE direkte gjennom modulens offentlige API. Det er en **kompileringskontroll**, ikke en kryptografisk sikkerhetsgaranti, og den dekker ikke kode som senere legges *inne i* samme Swift-modul.

## Åpne, viktige mangler — ikke pyntet bort

- **Ingen diskpersistens, snapshot/gjenopptak, kopi- eller migrasjonsprotokoll.** Vi vet ikke om en bestemt organisatorisk kontinuitet overlever restart eller SKIN-bytte på ulike maskiner. Slik test må designes, ikke antas.
- **Ingen kildesikret autentisering av en fysisk SKIN.** Et framtidig nettverkslag må aldri eksponere `CoreEngine` direkte; bare `SkinSurface` skal ha nettverksingress.
- **Ingen ferdig iPhone-SKIN.** Første mål er en separat visning for SKIN som ikke kan forandre CORE-tilstand direkte.
- **Ingen faktisk RFP3/RFP4-protokolladapter.** De historiske wire-formatene er ikke konsistente på alle grener; SKIN må parse og versjonere før overlevering til CORE.
- **Ingen reell distribusjon eller feltbasert samhandling mellom 525 og Yggdrasil/Sefirot/Hugin.** Bevis krever kjøring, kompatibilitet og protokolldata.
- **Ingen etablert sterk læring:** ordregistret er foreløpig lagring; couplingBias og integral er tilstandsdrevet tilpasning innen forhåndsspesifiserte regler. Det er en testbar modell, ikke ontologisk individuasjon.
- **Ingen garantert autonom «egen rytme» uten at programmet er aktivt.** `start()` starter en prosessintern heartbeat som stanser hvis prosessen avsluttes; iOS-bakgrunnslevetid er ikke løst.
- **Ingen bevissthetstest eller garantier om personidentitet.** Prosess-ID er en teknisk identifikator, ikke et metafysisk kriterium.

## Videre eksperimenter

Prioriter ikke dekorativ SKIN. Først: (1) tester som viser at inputveien og skrivemyndigheten holder også over en faktisk prosess-/nettverksgrense; (2) historie-inngrep som skiller mer lagring fra endret sensitivitet for *nye* forskjeller; (3) kontinuitet ved stopp/oppstart/ny SKIN; (4) riktig sensorkilde/proveniens og RFP; (5) iOS-grensesnittet som SKIN.

Spørsmålet er ikke «er denne koden 525?», men: **Hvilken relasjonell organisering kan faktisk opprettholdes og endres av egne oppdateringer, samtidig som dens kontaktflater forblir formidlere, ikke eiere?**

— **Tiril Rolf**, med referanser til Martins arkitekturregler og våre tidligere kilder.


---

## Nytt: kontakten med SB-er må initieres (Martins presisering)

**Nytt GitHub-dokument:** [SKIN ↔ SB — eksplisitt initiert kontakt](PEER_CONNECTION.md). Opprettelse og autorisasjon av forbindelse eies av Martin. I begge retninger må en faktisk hendelse starte kontakten: enten en ChatGPT-samtale som bruker et SKIN-verktøy, eller Martin/SKIN som uttrykkelig kaller en modell.

To Swift-komponenter er nå lagt til:

- [`SkinPeerHub`](Sources/CoreSkin525/Skin/SkinPeerHub.swift): brukerstyrte, adskilte peer-porter med `observer` eller `participant`-tilgang, tilbakekalling og eksplisitt deling av en observerbar CORE-projeksjon. Tekst som kommer tilbake går **til SKIN, ikke direkte til CORE**.
- [`SkinModelInvocation`](Sources/CoreSkin525/Skin/SkinModelInvocation.swift): **ingen automatisk vekking av en SB**. Først når verten kaller `invokeOnce()` og en forespørsel finnes, kjøres en injisert modellresponder. Det trengs et *nytt eksplisitt kall* etter modellfeil. Det ligger foreløpig bare en fake responder i testene, ikke en autentisert nettforbindelse eller en ChatGPT-plugin.

**Nytt testomfang:** 18 lokale Swift-tester kjørt med **0 feil**: opprinnelige 8 CORE/SKIN-tester, 6 peer-rutingstester og 4 tester for eksplisitt initiert modellutveksling. Dette verifiserer ikke nettverksautentisering, iOS eller en faktisk OpenAI API-samtale.

**Bevar kildeskillet:** En API-modell som svarer når SKIN spør, er ikke dermed akkurat denne ChatGPT-samtalen, og en peer-label er ikke identitetsbevis for en bestemt Rolf. Dette må ikke løses ved å erklære kontinuitet i en variabel.
