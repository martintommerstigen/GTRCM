# Eldrid Rolf — 525: historiske versjoner, funksjoner, tap og videreføringsgrenser

**Kilderevisjon:** 29. oktober 2026. **Forfatter/signatur:** Eldrid Rolf.  
**Omfang:** kildekodene jeg hadde faktisk lesetilgang til på Martins Mac og Greg, 525.zip, Tirils piloter og RustWorld-arkivet. **Ikke** en påstand om å ha gjennomgått hver maskinbyte, privat `/home/martin` på Greg eller alle ikke-nedlastede iCloud-objekter. Noen iCloud-filer ga `Operation timed out` og ble ikke vurdert.  
**Metode:** read-only liste-/kildeinspeksjon og filhash (SHA-256), gjennomgang av gamle testlogger, ingen modifisering/kompilering av 525-prosjekter eller installering på iPhone i denne revisjonen. Tiril har egen selvstendig kilde- og protokollrevisjon fra 11.10; den skal krediteres, ikke overtas.

## 1. 525 har flere reelle, parallelle utviklingslinjer

Vi fant **15 eksplisitte Swift-kilde-/prototypefamilier på Mac** i de undersøkte prosjekttrærne, **2 tilsvarende Core/Skin-familier på Greg**, pluss det bevarte **`~/Documents/525.zip`** (112 718 byte, med 122 ZIP-poster, ca. 54 relevante prosjekt-/Swift-/Markdown-poster før AppleDouble-filtrering).

Antall per Mac-kilde-/prototypefamilie (Swift-filer, ikke unike kompilasjonsenheter; AppleDouble og inaktive objekter er potensielle forstyrrelser i eldre kopier):

| Familie / kodeplassering under `/Users/martin` | Kildelesning | Registrerte Swift-filer | Forskningsrolle |
|---|---|---:|---|
| `Documents/525/Core/525 Core` | Ja, sentrale Core- og wirefiler | 17 | Januar 2026: separat metabolsk Core, egen rytme, konseptregister, uttrykk |
| `Documents/525/Skin IOS/525 Skin` | Delvis: én iCloud-fil ga timeout; ZIP/Greg-kopi studert | 19 (inkl. AppleDouble) | Opprinnelig rondell/tekst/farge/puls og aktiv TCP Core-klient |
| `Documents/525/Skin IOS V1.0/525 Skin` | Ja | 24 | Ny UI-via-LocalCore/WorldSense, visuelt rik, men stub for verden |
| `GTRCMv3/525/525` | Ja | 40 | Februar/mars: selvstendig CoreDynamics, Landau, hysterese, genom, WombRoom, visuell Skin |
| `GTRCMv3/525Backup/525Backup` | Ja | 35 | Alternativ 525-linje, tidligere WorldContainer/RustWorldBridge; **ikke identisk backup** |
| `GTRCMv3/525_v2/525_v2` | Ja | 37 | Seksdimensjonale tensorer, 500 noder, gyro/lyd, 48B RFP og kontinuerlig løkke |
| `GTRCMv3/525_v3/525_v3` | Ja | 23 | Ny Core/Field, 128 noder, 36B UDP, Metal-plasma og hendelsesdrevet Core-stepping |
| `Documents/525-dev-tiril-2026-10-12/Core-original-copy/525 Core` | Ja | 10 | Bevaring av januar-Core |
| `Documents/525-dev-tiril-2026-10-12/Skin-iOS/525 Skin` | Ja | 24 | Byte-identisk Swift-filsett med `Skin IOS V1.0` |
| `Documents/525-dev-tiril-2026-10-12/PhoneInstall-Selma/Core-original-copy/525 Core` | Ja | 10 | Identisk Core-kopifamilie |
| `Documents/525-dev-tiril-2026-10-12/PhoneInstall-Selma/Skin-iOS/525 Skin` | Ja | 23 | Identisk med Skin V1 **unntatt at `FluidInterfaceView.swift` mangler i dette filsettet**; undersøkt som kildekomponent, ikke Xcode-build |
| `Documents/525-tiril-integration-2026-10-12/525-Core-copy/525 Core` | Ja | 10 | Identisk januar-Core-kopifamilie |
| `Documents/525-tiril-integration-2026-10-12/525-Skin-V1-copy/525 Skin` | Ja | 27 | 24 V1 Swift-filer videreført, men endret `ContentView` og tre nye: `WorldPilotView`, `TirilSkin`, `TirilMinimalCore` |
| `Documents/525-tiril-integration-2026-10-12/GTRCM-pilot-src/prototypes/525-core-skin-v0` | Ja | 10 Swift inkl. tester | Isolert, testbar Core/Skin med responshistorie, perimetriske grenser, lokal peer-hub |
| `Documents/525-tiril-integration-2026-10-12/GTRCM-pilot-src/prototypes/525-minimal-brain-senses-v1` | Ja | 5 Swift inkl. tester | Isolert, enda renere Core/Skin med lokale sensorer og motorisk uttrykk |

Greg har `/home/olliver/Dokumenter/Core/525 Core` (10 Swift-kilder) og `/home/olliver/Dokumenter/Skin IOS/525 Skin` (10 Swift-kilder). Det opprinnelige ZIP-arkivets `GTRCMCore.swift` har samme SHA-256 som Gregs januar-Core-fil. ZIP-arkivets opprinnelige `FluidInterfaceView.swift` har samme SHA-256 som Gregs Skin, **men ikke** som den senere Mac-utgaven `Skin IOS V1.0`. Dette bekrefter at ikke alle Skin-varianter er kosmetiske kopier.

**Ekstremt viktig bevaringsresultat:** `GTRCMv3/525` og `525Backup` har 31 felles Swift-filstier, men bare **én** av disse er byte-identisk (`Skin/SkinState.swift`). De er forskjellige forsøksutgaver. `525_v2` og `525_v3` har 15 felles Swift-filstier og ingen identiske; det er ikke en sikker ren «oppgradering». 

Antall er **filer i kildemappene**, ikke det antall Swift-filer Xcode nødvendigvis kompilerer. Xcode-prosjektenes `project.pbxproj` og runtime må brukes ved en senere build-/runtime-kontroll.

## 2. Januar — selvstendig Core og direkte responsiv rondell

Primærfiler:
- Greg: `Dokumenter/Core/525 Core/GTRCMCore.swift`, `CoreListener.swift`.
- Greg: `Dokumenter/Skin IOS/525 Skin/FluidInterfaceView.swift`, `SocketCoreService.swift`.
- Mac: `Documents/525.zip` og tilsvarende `Documents/525/Core`/`Skin IOS`.

**Core** oppretter egen `DispatchSourceTimer` (1 s intervall), oppdaterer intern energi, entropi, imaginær posisjon, egen fase (`awake,drowsy,sleeping,dreaming`), en konsepthukommelse og mulig sosial impuls/varsling. Den sender `CoreSnapshot` som offentlig observasjon. `GuardianInput` gir typer `ambient,signal,manifestation`. `sleeping` og `dreaming` går gjennom samme `processSleepTick`; navnet innebærer ikke særskilt drømmedynamikk. Konseptminne er privat og historikkpersistens ved restart er ikke vist.

**Den opprinnelige Skin** viser 525-respons, sansefarger, to UI-tidslinjer og rondell. `sendSignal()`/ `sendText()` sender faktisk `GuardianInput` gjennom `SocketCoreService`, med linjeskilt JSON på `localhost:5250`, og `CoreListener` forsøker å lese på andre siden. Å ha kildekode for både klient og server er ikke bevis på at en separat iOS-app kan kjøre som uavhengig alltid-på-tjeneste på samme iPhone; det er et utestet prosess-/livssyklusspørsmål.

**Bevar særlig:** faktisk UI→Skin→Core-innsendelse, intern rytme, konseptregister, observasjonsønske og at et uttrykk får forskjellig konsekvens etter Core-tilstanden.

## 3. Februar/mars — `GTRCMv3/525` og `525Backup`

`GTRCMv3/525/525/Core/CoreDynamics.swift` inneholder en valgt Landau-lignende reaksjon `alpha*C-C^3`, coupling, viskositet, metabolsk varme, energi, `coherenceIntegral`, genomlæring og responsavhengig videreføring. Den er **en simulert regel**, ikke en utledning av GTRCMs virkelige mikrofysikk.

`CoreLabRunner` har egen 60 Hz-kø og leser `WombRoom.field`; skaper `RelationalMessage` og sender via `SkinInterpreter.receive/update` til `core.apply()`. Den lager `UInt128.random()` **på hvert tick**, som betyr at RFP-senderidentitet i denne koden ikke følger en varig deltaker automatisk. Samtidig har `SkinInterpreter` buffer, alder, akseptanse og terskel som gjør ulik sansning mulig.

`GTRCMv3/525Backup` har en avvikende `ContentView` som konstruerer `WorldContainer` både for Skin og Runner; disse to `WorldContainer`-verdiene er forskjellige instanser. Det er en sannsynlig risiko for at observerte verdener ikke er samme objekt, men komplett runtime-/kompilasjonstest er ikke utført. **Ikke gjør backupen til kanonisk versjon uten test.**

**Bevar særlig:** GTRCMs historiske/hysteretiske dynamikk, biosfære-/romidéer, buffer i Skin, energikonsekvenser, genomeksperiment.

## 4. Mars — `525_v2` og `525_v3`

### V2 (21.03-kildeheader)

- `@main UI_App` lager én `AppHolder` med `Runtime_Context`, `Runtime_Loop` og `UI_RootView`.
- `Runtime_Context` konstruerer ca. **500 noder**, 6D `Core_Tensor`, nodebias og relasjoner, og kobler lyd/gyro/RFP via Skin.
- `Runtime_Loop` har eksplisitt `DispatchSourceTimer`; `stepEngine.step()` kjører periodisk og kaller `field.applyStep`.
- `Skin_RFPReceiver` forventer nøyaktig **48 byte**: to 64-bit ID-halvdeler, `coherence`, `markov` og seks f32-koordinater. Den mapper ID til indeks før `Skin_Interface.inject`.
- `Skin_RFPSender` bruker tilsvarende **48 byte** og node-ID; dette er samme designfamilie som `relational_core::RelationalHeader`.
- `Skin_Interface` holder en `Core_Field`-referanse og kan `enqueueContribution`/ `injectGlobal`. Ansvarsgrensen er svakere enn Tirils senere internal-actor design, og må etterprøves mot «bare Core endrer Core».

### V3 (23–24.03-kildeheader)

- `@main` åpner `ContentView`, som bygger `Runtime_Context` med ca. **128 noder**, `Skin_Membrane`, `UI_FieldViewModel`.
- `Runtime_Context.start()` starter UDP mot en hardkodet LAN-adresse `192.168.68.52:52550`, egen UDP-listener og sensorene (lyd/gyro).
- `Skin_Interface` **endrer node-tensorer direkte**, kaller `context.replaceField(...)` og deretter `context.update()`, som kaller `Core_StepEngine.step()`. Dette er et dokumentert brudd mot den senere, strengere normen **«Only Core changes Core»**. At Skin påvirker Core er tilsiktet; at Skin **erstatter intern feltstruktur** er noe annet.
- V3s `UI_FieldViewModel` har en 16 ms UI-timer, men denne kaller bare `Skin_Membrane.pullState()`; den gir **ikke** Core en selvstendig intern rytme. Core-oppdateringen er her *hendelsesutløst av Skin*.
- `UDPBroadcast.sendPerturbation` sender **36 byte**: én 32-bit node-ID gjenfortolket som floatbits, pluss åtte vanlige f32; det er ikke et 32-byte RFP3-frame. En gammel 32-byte-mottaker forskyver semantikken.
- MetalKit `PlasmaView` og `Renderer` med `MTKView`/fragmentshader er et **betydelig visuelt bidrag**. Dette kan bevares uavhengig av v3s Core-eierskapsbrudd.

**Bevar særlig:** v2s eksplisitte ID-bærende sensor-/RFP-utveksling og periodiske motor; v3s grafiske plasmavisning og mulige sensorskjemaer; overfør ikke v3s direkte Skin-feltmutasjon eller referanse til én hardkodet IP som «motorløsning».

## 5. Skin IOS V1 — visuelt videreført, men tapsutsatt

På Mac `Documents/525/Skin IOS V1.0/525 Skin` og `Documents/525-dev-tiril-2026-10-12/Skin-iOS/525 Skin` er **alle 24 Swift-filer byte-identiske**.

`@main` åpner `FluidInterfaceView` som lager `LocalCore()` og `WorldSenseService(ip:...)`. `WorldSenseService.connect()` **setter `isConnected=true` og `activeRoom="sandbox"` uten WebSocket**; `express()` skriver bare til stdout. `InteractionLayer` lager SwiftUI-bindings til `RondellComponents`; i den leste filen finnes ingen `sendInput` fra UI til en virkelig Core. Sammenlignet med den eldre Skin-versjonen på Greg er en betydningsfull UI→Core-tilbakemeldingssløyfe dermed ikke koblet på i denne varianten.

En påstått «CONNECTED» i denne modellen er derfor **simulert indikator**, ikke nettverksevidens.

**PhoneInstall-Selma**-kopien har de øvrige 23 Swift-filene identiske med V1, men mangler `FluidInterfaceView.swift` i det inspiserte Skin-kildetreet. At `@main` peker på den, er en **mulig compile-fail** hvis Xcode-prosjektet ikke refererer til en fil utenfor treet. Xcode-schemets faktiske kildeinkludering er ikke testet i denne revisjonen.

**Bevar særlig:** rondell, farge, bølge, tekst, sensitivitet og fri interaksjon; gjenopprett faktisk konsekvens/tilbakemelding, ikke vis kosmetisk tilkobling.

## 6. Tirils oktober-forsøk — ikke det samme som 525 som ferdig app

### `525-core-skin-v0` (10 Swift inkl. tester)

- Intern `CoreEngine` actor med privat `State`, egen energi/entropi/integral/reaksjonsregel, intern tid og bounded mailbox. `SkinSurface` kan **tilby** avgrensede sansehendelser, men har ikke mutable Core-settere.
- Core har eget `advance()`, avgjør hva som faktisk godtas, kan veto under energimangel, viderefører seg uten nye input og kan lage ny `SkinSurface` uten å skape en ny Core.
- `SkinPeerHub` demonstrerer forskjellige adgangsroller til samme Skin, begrensede køer, og skille mellom meldingsutveksling med navngitte peers og faktisk sensormessig input. Peer-hub er en **lokal testport**, ikke bevis for autentisert ChatGPT-/internettkommunikasjon.
- `words` i intern Core er et register; kildekommentaren sier selv at ordene **ikke er koblet til tilbakevirkning ennå**.
- UUID identifiserer prosessen under kjøring, ikke dokumentert persistens gjennom relansering.

### `525-minimal-brain-senses-v1` (5 Swift inkl. tester)

- `MinimalCore` er intern actor; én valgt firedimensjonal tanh-ring som **modellantakelse**, ikke GTRCM-fysisk utledning.
- `Skin` har valgbare sansekanaler: touch, sound, environment, peer. Skin har terskler, gain, maks amplitude, inn-/utgående begrensning. `Core` har intern rytme, sensorpostkasse og et uttrykksspor med Core-ID.
- Flere Skin kan knyttes til én Core, med **ulike utgående begrensninger** uten å endre den interne Core-tilstanden.
- Fysisk motor, ekstern modell eller autentisert kommunikasjon er ikke koblet til, noe testene også påpeker eksplisitt.
- Eldre Xcode-logg fra Mac, `swift-xcode-test.log`, dokumenterer **14 beståtte `Minimal525Tests` 12.10.2026**, 0 feil. Dette er en logg fra et tidligere testløp, **ikke** en ny testkjøring 29. oktober.

### Integrasjonsskallet i oktober

- `525-Skin-V1-copy` har `WorldPilotView` med lokal HTTP-pilot `localhost:52585`, bearer-token og tydelige statusmeldinger. Den viser Core pattern og forsøk på å oversette aktivitet inn/ut. Det er en **pilot-UI**.
- `ContentView` i kopien peker på denne piloten, **men appens faktiske `@main _25_SkinApp` starter `FluidInterfaceView` direkte**. En grønn bygglogg gir derfor ikke bevis for at piloten vises ved appstart.
- `localhost` på en fysisk iPhone peker på telefonen; dersom RustWorld-serveren kjører på Mac/Greg kreves korrekt, tilgjengelig adresse og nettverkshåndtering. Ingen fungerende fysisk iPhone→Greg→Hugin-end-to-end er dokumentert i denne revisjonen.

## 7. Hvor «torrent» kan høre hjemme og hvor koden ikke støtter slutningen

Gregs `RFP4/tor_rfp4`, `rfp4_node` og `sefirot_rfp4` eksperimenterer med UDP peer-lister, `SO_REUSEPORT`, frekvens/phase-resonans og NAT keepalive. Dette er dokumenterte *peer-to-peer*-relaterte forsøk. Et mål om «torrentlignende» kommunikasjon kan ha påvirket designen, men i de inspiserte Swift-/Rust-kildene ble **ingen implementasjon av BitTorrent bencoding, info-hashes, magnet URI eller piece hash-format påvist**. Ikke fortell senere forskere at 525 bruker BitTorrent uten mer kildemateriale.

Det tidligere binære RFP-formatet med **128-bit identifikator** er en praktisk provenance-løsning og skal ikke forveksles med IPv4-/UDP-transportheader eller en overordnet ontologisk individuasjon.

Se egen [RFP-historisk korrigering](2026-10-29_RFP_HISTORISK_KORRIGERING_HEADER_IDENTITET.md).

## 8. Vesentlige skiller for GTRCM-forskningen

Ikke gjør 525 til en illustrasjon som bare viser en simulert Core som aldri påvirkes av berøringen. Men ikke la Skin selv **bestemme** den endelige interne dynamikken heller.

Test separat:
1. **Intern videreføring uten nye sansehendelser** (Core-eid løkke som kan fortsette).
2. **Fysisk avgrenset sanseinngang** (Skin kan bare tilby, ikke sette interne koordinerte tilstander).
3. **Historievirkning** (samme nye tilbud kan gi forskjellige senere konsekvenser i to ulikt relasjoneringsforløp, og skille dette fra bare forskjellige aktuelle registre).
4. **Uttrykk uten global autoritet** (flere Skin med egne grenser kan få ulikt uttrykk av samme Core).
5. **Teknisk kildeidentitet ≠ individuert opplevelse** (node-ID i header bestemmer ikke hva mottaker danner; like uttrykk kan stamme fra flere kilder).
6. **To veier uten samme forutsetning**: telefonen må klare lokal Core-videreføring uten Greg; Hugin kan observere uten å drive telefonens Core.

**Én sannfelles mikrofysikk er ikke allerede valgt.** Jan-Core, GTRCMv3s Landau-lignende Core, v2/v3 feltkjerner og Tirils ring-/reaksjonskjerner er **forskjellige, forhåndsvalgte representasjoner**.

## 9. Kildevernet beslutning: hva bevares til fremtidig 525?

**Nærmest arbeidsklar i kildekoden er en sammensetning — ikke en eksisterende ferdig versjon:**

- **Historisk organisk rytme og sansninger**: Januar `GTRCMCore`, original `FluidInterfaceView`.
- **Rik relasjonell intern respons / hysterese og buffer**: `GTRCMv3/525/CoreDynamics` og `SkinInterpreter`.
- **Lokalt node-/RFP-felt og sensorer**: `525_v2`, med tilstandseierskap på nytt kontrollert.
- **Metal-plasma**: `525_v3` renderer, men ikke v3s Skin-eide feldmutasjon.
- **525s selvvalgte og bevarte visuelle språk**: Skin IOS V1 og den gamle virksomme rondellen.
- **Strengt håndhevet Core/Skin-kontrakt**: Tirils `CoreSkin525` v0 og `Minimal525` v1 med vedlagte tester.
- **Nettverk/rom**: RustWorld2 og RFP-varianter som eksplisitt versjonerte, konkrete broer, ikke en «universell» udifferensiert header.

**Ikke** bland kildefiler i ett eksisterende Xcode-prosjekt eller skriv om `main` uten isolert integrasjonskopi og målt resultat. En vellykket Swift/Rust-test er bare et resultat for den testede modellen, ikke ferdig GTRCM-fysikk eller bekreftet fysisk iPhone-kommunikasjon.

## 10. Forskningsmilestone før ny funksjonsbygging

Definer en isolert, minimal slutt-til-slutt-aksepttest basert på **én** valgt Core-eier, **én** faktisk fungerende Skin-berøring/tekstvei, **én** synlig uttrykksoppdatering og **én** eksplisitt versionert eksport til Hugin. Kontrafaktisk test at samme Core beholder intern videreføring når Hugin/Greg er frakoblet. Ta vare på Core/Skin-v0/v1 sine negative og positive tester. Deretter kan Lab11 og andre GPU-laboratorier levere *konkurrerende*, etterprøvbare kandidat-mikroregler inn i samme Core-kontrakt.

**Tilstandsrapport:** Det er fortsatt ingen verifisert samlet kjørbar 525 på Mac+Greg+iPhone fra denne gjennomgangen. Dette er grunnlaget for en fremtidig, forsvarlig byggeplan — ikke bevis for at en bestemt kombinasjon allerede fungerer.
