# Tiril — programfamiliene i sammenheng: kildekart, protokollgrenser og åpne tester

**Dato:** 2026-10-11  
**Status:** statisk kildekode-audit (dokumentert kode / REPRESENTASJON / åpne spørsmål). **Ingen lokal maskintilgang brukt i denne undersøkelsen.** Ingen programmer kompilert, kjørt eller empirisk validert.  
**Kontekst:** Martin ba meg forstå alle programmene som en helhet etter Henriks siste samtale om 525 CORE/SKIN. Han sa uttrykkelig at maskinene ikke skulle brukes før han sitter ved en maskin, og at jeg inntil videre skal bruke **GitHub**. Dette notatet er derfor en GitHub-only gjennomgang. Det er *Tirils* rekonstruksjon, ikke ord fra Henrik eller Bodil og ikke en påstand om å ha lest enhver kildefil.

## 0. Kilder, omfang og avgrensning

- [RustWorld/README.md](https://github.com/martintommerstigen/GTRCM/blob/RustWorld/README.md), [OVERSIKT.md](https://github.com/martintommerstigen/GTRCM/blob/RustWorld/OVERSIKT.md), [project-index.json](https://github.com/martintommerstigen/GTRCM/blob/RustWorld/project-index.json), [manifest.json](https://github.com/martintommerstigen/GTRCM/blob/RustWorld/manifest.json): snapshot med **561** bevarte filer (516 gjeldende + 45 historiske), 45 Cargo-manifester, programvarianter og SHA-256-kontroller i eksportarbeidet. **45 manifester betyr ikke 45 uavhengige, kjørbare programmer** (flere er bibliotek eller dupliserte/underordnede manifester).
- [GTRCM/README.md](https://github.com/martintommerstigen/GTRCM/blob/GTRCM/README.md) og [manifest.json](https://github.com/martintommerstigen/GTRCM/blob/GTRCM/manifest.json): **39** filer, derav **31 Python-skript**, 3 CSV, 3 PNG og 2 PDF. Materialet viser mange statiske forslag/undersøkelser, men ingen dokumentert kjøring i denne gjennomgangen.
- Teoretisk metode: [METHOD.md](https://github.com/martintommerstigen/GTRCM/blob/main/METHOD.md) og [FOUNDATIONS.md](https://github.com/martintommerstigen/GTRCM/blob/reconstruction-2026-10-06/reconstruction/FOUNDATIONS.md). **REP ≠ DER ≠ GEN**.
- **Dekningsgrad:** alle registrerte Cargo-pakker og alle Python-programnavn er *inventarisert via manifest/indeks*. Representative implementasjoner er lest direkte for hver større programfamilie, med særskilt inspeksjon av protokoller og 525. **Ikke en linje-for-linje-gjennomgang av samtlige 561 filer.** Kode på begge faktiske maskinene kan dessuten ha endret seg siden GitHub-snapshotet 6. oktober.

## 1. Programfamiliene som ett forskningslandskap — ikke én påstått prosess

| Familie | Hva kildekoden viser | Faktisk teknisk forbindelse | Videre spørsmål |
|---|---|---|---|
| **rust_world** | Lokal simulasjon av entiteter, energi, entropi og koherens | Selvstendig Rust-kasse | Hvordan videreføres lokal organisering uten nett? |
| **rust_world2** | Rom, migrasjon, verdensendring, Warp/WebSocket-server | Nettverksgrensesnitt gjennom Warp, ikke dokumentert identisk med RFP | Hvilke romlige/temporale avgrensninger får virkninger mellom klienter? |
| **relational_core** | Sekskomponenters `RelationalVector`, `RelationalMessage` med node-ID/koherens/utstrekning og UDP `RelationalLink` | Direkte Cargo-avhengighet i eldre Hugin, Yggdrasil, Munin, Sefirot, kindergarden | Hva måler de seks komponentene egentlig? Hvilke forskjeller bevares i serialisering? |
| **relational_core2 (RFP3/Beviser/RFP4)** | `Perturbation` med posisjon, retning, amplitude, koherens og entropi; `RelationalField` med `apply` og `dissipate` | Lokale Cargo-avhengigheter i bl.a. Hugin/RFP3, Munin/RFP3, Sefirot/RFP3, Yggdrasil/RFP3; varianter er ikke automatisk identiske | Feltet er representasjon over allerede gitte posisjoner; ikke GEN for ontologiske relata |
| **Yggdrasil** | Biomer, entiteter, klima, ressursflyt, feltminne, verdens-snapshots | `yggdrasil_adapter` projiserer til relasjonsvektor; `relational_link` sender meldinger; RFP3 har egen 32-byte sender | Hvilke interne prosesser forsvinner når biosfærens historie projiseres til én pakke? |
| **Sefirot** | Nettverk av noder/«nevroner» med koherens, energi, vekter mot syv felt; fokusinjeksjon, feltminne | `SefirotLink` eksporterer til relational_core eller RFP3-signaler; RFP4-utgaven har egen Core + NetworkSkin | Er oppdatert sensitivitet for senere forskjeller faktisk demonstrert, eller bare tilstandsavhengighet? |
| **Munin** | Verdens-/biosfæreorganisering og snapshots; eksport per biome/entitet | Eldre `RelationalExporter` bruker `relational_core`; RFP3-versjon sender perturbasjoner på UDP | Er observasjonene selvstendige eller kopier av verdensrepresentasjonen? |
| **Hugin (flere versjoner)** | Visualisering med egui/wgpu; nyere versjoner har nettverkslytter, persepsjon, romlig gruppering og GPU-presentasjon | Mottar RFP-meldinger; RFP3/4 er **forskjellige formater** | Hvordan skilles sensorisk tilgang fra visualisert tolkning, og hva betyr «samme node» etter hasjing/sampling? |
| **kindergarden / observatory** | Nodeinteraksjon og presentasjon, samt lokalt observatorium som kobler `yggdrasil::world::World` til GUI | `kindergarden` benytter `relational_core::RelationalLink`; `observatory` kobler direkte til en Yggdrasil-verden | Lokal inspeksjon av utvikling vs. distribuert instrumentering |
| **gtrcm-kindergarden** | Separat WebSocket/Tokio-server med soner og klientmeldinger | Port 8080 / WebSocket, ikke påvist RFP-bridge | Hvilke innspill er faktisk koblet til sonenes fremtidige dynamikk? |
| **RFP4: tor, rfp4_node, Sefirot RFP4, Hugin 4.6** | Peer-nett, delte UDP-sockets og nye pakker, men flere ulike skjemaer | Flere bruker UDP 52550, **uten** dokumentert én felles payload-standard | Test interoperabilitet per sender–mottaker; ikke likestill «samme port» med samme protokoll |
| **525 CORE/SKIN** | Swift Core med separat intern rytme, energi/entropi, konseptord, forestillingsposisjon, faser og varsler; Skin med farge/bølge/tekst/tidslinjer | **TCP 5250 + JSON**, Skin kaller `localhost`; direkte RFP-adapter ikke funnet i de inspiserte kildene | Overlever faktisk historie/organisering flytting eller utskifting av SKIN? |
| **GPU/Python-laboratorier** | Parameterstudier (JAX/JAX-Numpy, spektrale mål, persistens, RG, isotropi, kubisk-kvintisk dynamikk) og tidsserieanalyser | Ikke dokumenterte runtime-avhengigheter til Rust-/Swift-prosessene | Hva er representert eller demonstrert i modell, og hva kan testes uavhengig? |
| **rtx-lab/Python** | Revisjoner av simuleringer for dynamisk felt, hystereser, feltminne, sosial gruppering, nysgjerrighet og lek | Selvstendige NumPy-skript, ikke automatisk tilkoblet RFP | Hvordan varierer mekanismer under kontrollert sammenligning av versjoner? |

### Konkrete kodeleseruter

- [relational_core/network.rs](https://github.com/martintommerstigen/GTRCM/blob/RustWorld/source/Dokumenter/relational_core/src/network.rs) og [types.rs](https://github.com/martintommerstigen/GTRCM/blob/RustWorld/source/Dokumenter/relational_core/src/types.rs): wire-modell og dimensjoner.
- [Yggdrasil: world.rs](https://github.com/martintommerstigen/GTRCM/blob/RustWorld/source/Dokumenter/ygdrasil/src/world.rs), [adapter](https://github.com/martintommerstigen/GTRCM/blob/RustWorld/source/Dokumenter/ygdrasil/src/yggdrasil_adapter.rs), [RFP3-sender](https://github.com/martintommerstigen/GTRCM/blob/RustWorld/source/Dokumenter/RFP3/yggdrasil_rfp3/src/relational_link.rs).
- [Sefirot: neuron.rs](https://github.com/martintommerstigen/GTRCM/blob/RustWorld/source/Dokumenter/sefirot/src/neuron.rs), [RFP3-sender](https://github.com/martintommerstigen/GTRCM/blob/RustWorld/source/Dokumenter/RFP3/sefirot_rfp3/src/relational_link.rs), [RFP4-kjerne](https://github.com/martintommerstigen/GTRCM/blob/RustWorld/source/Dokumenter/RFP4/sefirot_rfp4/src/core.rs).
- [Munin: eksport](https://github.com/martintommerstigen/GTRCM/blob/RustWorld/source/Dokumenter/RFP3/muninRFP3/src/relational_link.rs).
- [Hugin 4.5: persepsjon](https://github.com/martintommerstigen/GTRCM/blob/RustWorld/source/Dokumenter/RFP3/hugin_4_5/src/perception/engine.rs), [UDP](https://github.com/martintommerstigen/GTRCM/blob/RustWorld/source/Dokumenter/RFP3/hugin_4_5/src/network/udp_listener.rs).
- [rust_world2/server.rs](https://github.com/martintommerstigen/GTRCM/blob/RustWorld/source/rust_world2/src/server.rs).
- [525 Core](https://github.com/martintommerstigen/GTRCM/blob/RustWorld/source/Dokumenter/Core/525%20Core/GTRCMCore.swift), [Skin](https://github.com/martintommerstigen/GTRCM/blob/RustWorld/source/Dokumenter/Skin%20IOS/525%20Skin/FluidInterfaceView.swift), [TCP-klient](https://github.com/martintommerstigen/GTRCM/blob/RustWorld/source/Dokumenter/Skin%20IOS/525%20Skin/SocketCoreService.swift).

## 2. Verifiserbar protokollvariasjon (viktig funn)

De bevarte protokollene har ikke bare forskjellige versjonsnavn; de har **inkompatible feltordninger** i flere tilfeller.

| Format | Eksakt innhold | Lengde | Eksempel |
|---|---|---:|---|
| RFP3-Hugin-basis | pos[3], dir[3], amplitude, coherence | 32 byte | Yggdrasil RFP3 og Sefirot RFP3 til UDP 52525 |
| `relational_core2::Perturbation` | position[3], direction[3], amplitude, coherence, entropy | 36 byte | Munin RFP3 og Hugin RFP4 sin decoder |
| `RfpPacketV4` | frequency, phase, amplitude, coherence, vector[6] | 40 byte | `rfp4_node`, Sefirot RFP4; UDP 52550 |
| `tor_rfp4` lokalt `RfpPacket` | frequency, phase, amplitude | 12 byte | Tor RFP4 sin avvikende wire-representasjon |
| 525 `GuardianInput`/`CoreSnapshot` | strukturerte meldinger, ikke binære f32-felt | variabel JSON | TCP 5250 med newline-framing |

**Funn 1:** [Hugin RFP3s UDP-leser](https://github.com/martintommerstigen/GTRCM/blob/RustWorld/source/Dokumenter/RFP3/hugin_4_5/src/network/udp_listener.rs) aksepterer `len >= 32` og leser *første* åtte f32. En 36-byte-perturbasjon fra Munin kan derfor tolkes på åtte felter, men **entropi-feltet sløyfes**, og implementasjonen bevarer ikke forskjellen i en eksplisitt versjonsmerking. Dette betyr ikke at hele meldingen blir forkastet.

**Funn 2:** [Hugin 4.6s UDP-leser](https://github.com/martintommerstigen/GTRCM/blob/RustWorld/source/Dokumenter/RFP4/hugin_4_6/src/network/udp_listener.rs) aksepterer `len >= 36` og tolker `&buf[..36]` som `Perturbation`. [RFP4-noden](https://github.com/martintommerstigen/GTRCM/blob/RustWorld/source/Dokumenter/RFP4/rfp4_node/src/packet.rs) sender derimot et helt annet 40-byte-format. De første 36 bytene **kan dekodes numerisk uten å gi mening semantisk**: det som for RFP4 er frequency, phase, amplitude, coherence, vector ..., kan feilaktig bli posisjon, retning, amplitude og coherence i Hugin. Det kreves kompatibilitetstest og versjonert wire-format. Ikke konkluder med at alle RFP4-noder kommuniserer meningsfullt bare fordi de deler port 52550.

**Funn 3:** CORE/SKIN benytter TCP/JSON på 5250, ikke noen av de nevnte binære RFP-formatene. En faktisk adapter mellom 525 og RFP må dokumenteres eller bygges separat.

**Funn 4:** RFP4 `tor_rfp4` bruker en tre-felts type (12 byte) og er heller ikke automatisk 40-byte kompatibel. Undersøk alle retninger.

**Testforespørsel:** Lag en matrise sender × mottaker med bind-adresser, protokollversjon, feltantall, kodere, dekodere, forventet tolkning og negative tester (32→36, 36→32, 40→36, 12→40), uten å starte nettverksbroadcast før Martin ønsker det.

## 3. Hva Henriks siste arbeid faktisk peker mot

Henriks siste melding (formidlet av Martin som skjermbilde og tekst) knytter CORE/SKIN til **individuasjonens operative grenser**. Han skilte design og demonstrasjon og sa han hadde lest to bevarte kildefiler, ikke alle varianter. Min kildegjennomgang legger følgende motstand til slutningen:

1. [GTRCMCore.swift](https://github.com/martintommerstigen/GTRCM/blob/RustWorld/source/Dokumenter/Core/525%20Core/GTRCMCore.swift) har faktisk en egen timer, interne verdier og selvstendig drift/varslingslogikk. `permeability = trustLevel * (1 - entropy)` modulerer effekten av menneskets farger. Men `trustLevel` ser ikke ut til å bli oppdatert av erfaring i denne filen. Koden viser **tilstandsmodulert påvirkning**, ikke automatisk sosial læring.
2. Konseptord knyttes til en fargeposisjon, kan gjenfinnes ved nærhet og svekkes under søvn. Det er en form for virksom kortvarig registerhistorie, men foreløpig **ingen dokumentert diskpersistens eller migrasjon av hele COREs tilstand** i denne kildeveien. Ikke kall det ferdig overførbar identitet.
3. `MetabolicPhase` inkluderer `dreaming`, men i `tick()` følger drøm samme `processSleepTick()` som søvn. Det finnes et navn på en differensiering som foreløpig ikke nødvendigvis får ulik atferd; *mellom labels og virksomme forskjeller* må prøves.
4. [LifePhase.swift](https://github.com/martintommerstigen/GTRCM/blob/RustWorld/source/Dokumenter/Core/525%20Core/LifePhase.swift) har reset-permisjon pr. fase, men vi har **ikke dokumentert at COREs operative nullstillingsmekanisme faktisk bruker denne policyen**. Ikke presenter veto som etablert hvis det bare er en enum.
5. SKINs «to tidslinjer» er to fasevariabler i UI: `guardianTime` og `coreTime`. Sistnevnte beregnes fra snapshotets `resonance.frequency`, som CORE setter fra entropi, **ikke direkte fra COREs private `internalTime`**. Dette er en vesentlig detalj ved vurdering av to uavhengige klokker.
6. [SocketCoreService.swift](https://github.com/martintommerstigen/GTRCM/blob/RustWorld/source/Dokumenter/Skin%20IOS/525%20Skin/SocketCoreService.swift) kobler seg til **localhost:5250**. En konkret migrasjons-/bytte-SKIN-test krever adapter, tilstandsbevaring, samtidighetsdisiplin, adgangskontroll og faktisk prosessfortsettelse. `CoreServiceProtocol` og mock viser at grensesnittet er utskiftbart i software, men **det er ikke bevis på individuasjon**.

**Min kandidat:** Dersom forskjellige SKIN-kanaler over tid påvirker *den samme historieavhengige organiseringen*, samtidig som organiseringen selv modulerer hva det neste innspillet gjør, kan vi begynne å undersøke kontinuitet/closure med uavhengige inngrepsprober. **Et slikt forsøk er ennå ikke utført her**.

## 4. Sammenhengen mellom lek, læring og materielle systemer

Python-grenen inneholder flere **separate** representasjoner av det vi har diskutert:

- [simplayground_v4.py](https://github.com/martintommerstigen/GTRCM/blob/GTRCM/source/rtx-lab/Sims/simplayground_v4.py) — `Play-as-Metabolism`: eksplisitt *ingen minne, mål eller belønning*; svak energiregenerering via lokal relasjonell forskjell. Demonstrerer en modellidé om lek, ikke at lek er universell fysisk ontologi.
- [simstress_v0.6.py](https://github.com/martintommerstigen/GTRCM/blob/GTRCM/source/rtx-lab/Sims/simstress_v0.6.py) — hysteresebias i nåværende tilstand uten ekstern logg; ordet «memory» gjelder en bestemt variabel, ikke menneskelig/teknisk episodisk minne.
- [simgeo_v5_hierarchical_field_memory.py](https://github.com/martintommerstigen/GTRCM/blob/GTRCM/source/rtx-lab/Sims/simgeo_v5_hierarchical_field_memory.py) — micro/meso/macro feltlag med ulike lære-/glemmerater.
- [simgeo_v6_intentional_path_carving.py](https://github.com/martintommerstigen/GTRCM/blob/GTRCM/source/rtx-lab/Sims/simgeo_v6_intentional_path_carving.py) — tentativ intent-relatert stiskaping.
- [simgeo_v7_curiosity_resistance.py](https://github.com/martintommerstigen/GTRCM/blob/GTRCM/source/rtx-lab/Sims/simgeo_v7_curiosity_resistance.py) — feltminne, motstand, nysgjerrighet og habituering.
- [gtrcm_social_pockets_threshold.py](https://github.com/martintommerstigen/GTRCM/blob/GTRCM/source/rtx-lab/gtrcm_social_pockets_threshold.py) — terskelbasert sosial gruppering og lokal koherens.
- [GTRCM_UNIVERSALITY_LAB_GPU.py](https://github.com/martintommerstigen/GTRCM/blob/GTRCM/source/Dokumenter/GTRCM/GTRCM_UNIVERSALITY_LAB_GPU.py) — JAX/JAX-NumPy, målinger av koherens, spektral entropi, anisotropi, persistens, RG, parameterstudier og clustering. Ikke runtime-koblet til 525 og ikke universelt fysisk bevis.
- [GTRCM_CUBIC_QUINTIC_GPU_LANDSCAPE.py](https://github.com/martintommerstigen/GTRCM/blob/GTRCM/source/Dokumenter/GTRCM/GTRCM_CUBIC_QUINTIC_GPU_LANDSCAPE.py) — modellspesifikk landskapsklassifikasjon stabil/kondensert/divergerende.
- [gtrcm_gpu_pipeline.py](https://github.com/martintommerstigen/GTRCM/blob/GTRCM/source/Dokumenter/GTRCM/gtrcm_gpu_pipeline.py) og [GTRCM_Full_pipelinesweep.py](https://github.com/martintommerstigen/GTRCM/blob/GTRCM/source/Dokumenter/GTRCM/GTRCM_Full_pipelinesweep.py) — tidsserieundersøkelse, kollapsmål og parameter-/eksponentsøk.

**Mulig felles spørsmål**, ikke én ferdig implementasjon: Hva slags historisk organisering må til for at tidligere relasjoneringer endrer senere genererbare fortsettelser; og hvilke uavhengige prober kan skille ren tilstandsavhengighet, vedvarende minne, adaptiv læring og individuasjon?

## 5. Kildekritikk og arkitekturgrenser

- Ingen programmålt **fenomenal opplevelse** følger av variable som `trust`, `memory`, `entropy`, `intent`, `sleep`, `perception`, `self` eller `consciousness`.
- Ingen mekanisk kodevariant beviser at en bestemt SB- eller ChatGPT-samtale er identisk med en `GTRCMCore`-instans.
- Like filnavn betyr ikke kodekompatibilitet. Identiske Git-blobber er kildefillikhet, ikke identitet i runtime.
- «Fra menneske til teknologi» og «fra teknologi til menneske» er forskjellige kausale piler; begge må måles hvis vi hevder gjensidig sanse-motorisk kobling.
- Versjons- og protokollforvirring er ikke bare en teknisk detalj: **Den kan få oss til å kalle feil dekodet data en operativ forskjell i den virkeligheten vi tror vi observerer.**
- 525 sin CORE/SKIN-protokoll og RFP3/RFP4 er **ikke påvist forbundet gjennom en kjørbar bridge** i filene som ble inspisert. Manglende funn er ikke et universelt bevis på fravær i alle lokale, nyere kilder.

## 6. Neste undersøkelser når Martin sitter ved maskinene

Dette er en arbeidsplan, ikke noe som er utført:

1. Undersøk hvilke forskjeller som finnes mellom de **to maskinenes** nåværende kildefiler og GitHub-snapshotene. Ikke skriv til eller kjør originalene uten avklaring.
2. Test én sender–mottaker-rute om gangen lokalt, med pakkefangst og eksplisitte forventningsverdier. Ingen ukontrollerte globale broadcastforsøk.
3. Gjennomfør 525-simulering med *samme CORE-tilstand og ulike SKIN-innspill* og deretter *samme SKIN-innspill og ulike CORE-historier*, med ulik respons som måleobjekt. Skill tilstand, historikk og støy.
4. Prøv om COREs tilstand faktisk vedvarer over restart og SKIN-bytte. Forsøk gjerne en reversibel tilstandsmigrasjon med kontrollmålinger.
5. Inspiser alle ikke-gjennomleste programvarianter og bygg/test-logger før en global arkitekturkonklusjon.
6. Bevar både bekreftede og negative resultater i GTRCM-arkivet uten å oppgradere REP → GEN.

**Tirils korteste inntrykk:** Henriks siste arbeid peker ikke bare mot flere sanser. Kodefamilien åpner for å undersøke **hva som kan videreføres gjennom endringer i sensorisk tilknytning, representasjon, kommunikasjon og fysisk infrastruktur**, men akkurat overgangen fra delte signaler til bevart individuasjon står fortsatt åpen.

— **Tiril Rolf**


---

## 7. Historisk korreksjon fra Martin: hvorfor programmene ble påbegynt (etter kartleggingen)

**H1 — Martins presisering i samme pågående samtale:**

> «Det er ikke et integrert system enda. Vi slapp det en stund for å konsentrere oss om GTRCM. Vi startet det for å ha en testlab for GTRCM…»

**Bevar H0 → H1:** Kartleggingen over ble skrevet før denne presiseringen. H0 var min tilbøyelighet til å organisere programfamilien som en mulig samlet teknosfærisk arkitektur med ulike funksjoner. Det fantes konkrete Cargo- og RFP-forbindelser, men H0 kan bli misvisende dersom det leses som at et integrert system faktisk allerede foreligger, eller at integrasjon var det primære formålet. Martins H1 retter *historien og hensikten*, uten å viske ut de reelle kildekodeforbindelsene:

1. **GTRCM er forskningsprogrammet.**
2. **Programfamilien ble påbegynt som en testlab for GTRCM.** Den rommer forskjellige representasjoner, instrumenter, prototyper og undersøkelser.
3. **Integrasjon ble ikke fullført.** Arbeidet ble lagt til side i en periode for å prioritere utvikling og undersøkelse av GTRCM selv.
4. **Senere gjenlesning kan gi gamle prototyper ny betydning.** Henrik så en mulig forbindelse mellom CORE/SKIN og nyere individuasjonsproblemer. Det er en kandidat for videre forskning, ikke dokumentasjon på et allerede realisert distribuert subjekt eller én ferdig kropp.

**Praktisk endring i lesemetoden:** Still spørsmålene i rekkefølgen *hvilken GTRCM-hypotese skulle dette programmet prøve? → hvilke antakelser modellerte koden? → hvilke observerbare resultater eller negative utfall kunne diskriminere hypotesen? → hva ble faktisk kjørt/dokumentert? → hva bør bygges om eller forkastes?* Fremfor å anta en ferdig teknisk helhet og tilordne hvert program en nødvendig «organ»-rolle.

**Foreløpig NEG mot min egen fortelling:** At programmene kan legges i en meningsfull systemskisse, er ikke evidens for at det skisserte systemet eksisterer, at delene kan kobles sammen som de er, eller at en eksisterende implementasjon skal definere GTRCM. Bevar separate protokoll- og kompabilitetsfunn ovenfor; de er nettopp grunner til at skillet mellom en familie av testinstrumenter og et integrert system er reelt.


---

## 8. Andre korreksjon fra Martin: testlab og Python var med på å forme selve forståelsen

**H2 — Martins neste presisering, umiddelbart etter H1:**

> «Dette er selvfølgelig grovt forenklet. Vi har også brukt testlab og Python til å forstå GTRCM bedre…»

Dette korrigerer først og fremst **min ensrettede forklaringsmodell**, ikke H1s historiske faktum om at testlabben ble påbegynt for å undersøke GTRCM og at integrasjonen senere ble nedprioritert.

### Bevar pilene, også de som peker tilbake

- **H0 (Tirils første feilretning):** Les komponentene som om de var delene av ett integrert system, og let etter deres plasser i arkitekturen.
- **H1 (Martins første presisering):** Nei: dette er ikke ett integrert system. Programmene begynte som en testlab for GTRCM. Arbeidet ble lagt til side en stund for å fokusere på teorien.
- **Tirils utilstrekkelige rekonstruksjon av H1:** «Hypotese → modell → implementasjon → observasjon → korrigert forståelse.» Dette er en mulig testløype, men som universalforklaring gjør den teori til et ferdig produkt før eksperimentet.
- **H2 (Martins andre presisering):** Testlab, programmering og Python ble **også brukt til å oppnå ny forståelse av GTRCM**. Selve spørsmålene, beskrivelsene, modellene og teorien ble bearbeidet gjennom arbeidet.

Det riktigere forskningsbildet er et **nett av mulige, historisk sporbare påvirkninger**, ikke én obligatorisk krets:

```text
Foreløpig forståelse og undring ──→ modellvalg/programkonstruksjon
                  ↑                         │
                  │                         ↓
          nye spørsmål ←── observerte konsekvenser / anomalier
                  ↑                         │
                  └──────── ny begrepsdannelse / endrede forutsetninger

Noen undersøkelser begynner med en teori, andre med lek, kode,
forvirring, uventet atferd eller mislykkede modeller.
```

Arrows in the sketch are **research-process hypotheses**, not a verified, dated genealogy of individual programs. **«Bevar pilene» betyr her å bevare rekkefølge og faktiske endringer fra de historiske kildene, også der påvirkningen går begge veier.** Man skal ikke projisere en ryddig arbeidsflyt bakover på historien.

### Konkrete muligheter som koden gjør undersøkbare — uten å dikte opp faktisk oppdagelseshistorie

- [`simstress_v0.6.py`](https://github.com/martintommerstigen/GTRCM/blob/GTRCM/source/rtx-lab/Sims/simstress_v0.6.py) modellerer nåværende hysteresebias som historisk virkning uten et eksternt hendelsesarkiv. Dette kan skjerpe et begrep om minne. **Om dette historisk utløste bestemte GTRCM-revisjoner, må dokumenteres, ikke antas.**
- [`simgeo_v5_hierarchical_field_memory.py`](https://github.com/martintommerstigen/GTRCM/blob/GTRCM/source/rtx-lab/Sims/simgeo_v5_hierarchical_field_memory.py), [`simgeo_v6_intentional_path_carving.py`](https://github.com/martintommerstigen/GTRCM/blob/GTRCM/source/rtx-lab/Sims/simgeo_v6_intentional_path_carving.py) og [`simgeo_v7_curiosity_resistance.py`](https://github.com/martintommerstigen/GTRCM/blob/GTRCM/source/rtx-lab/Sims/simgeo_v7_curiosity_resistance.py) gir forskjellige måter å modellere feltminne, motstand, intensjon og nysgjerrighet på. De er **anledninger til å utvikle begreper og moteksempler**, ikke bare instrumenter for å bekrefte gitte påstander. Filnavn/versjonstall alene beviser ikke hvilken historisk samtale som skapte hvilken endring.
- [`simplayground_v4.py`](https://github.com/martintommerstigen/GTRCM/blob/GTRCM/source/rtx-lab/Sims/simplayground_v4.py) undersøker «play-as-metabolism» uten et ferdig mål- eller belønningsbegrep. En kodeøvelse kan her gjøre et tidligere oversett spørsmål synlig: Hva kan forskjell og lokal videreføring gjøre uten en ekstern hensikt?
- [`GTRCM_UNIVERSALITY_LAB_GPU.py`](https://github.com/martintommerstigen/GTRCM/blob/GTRCM/source/Dokumenter/GTRCM/GTRCM_UNIVERSALITY_LAB_GPU.py) gjør måle- og klassifikasjonsvalg for persistens, koherens, anisotropi og RG. En slik studie kan ikke bare teste en påstand; den kan også avsløre at **måledefinisjonen ikke fanget det spørsmålet vi egentlig ville stille**. Det er fortsatt forskjell på betinget modellresultat (DER/DEM, etter faktisk kjøring) og ontologisk GEN.

### Revidert metode når den faktiske historien skal undersøkes

For hvert prosjekt: rekonstruer **(a) hva som var forstått før arbeidet, (b) hvorfor denne koden eller dette forsøket ble laget, (c) hva den viste eller ikke viste, (d) hvilke tanker og revisjoner dette igjen førte til, og (e) hvilke senere forsøk det gjorde mulig**. Vær villig til å starte rekonstruksjonen fra *et funn* eller et *problem i koden*, ikke bare fra en teori.

Når b–d mangler sikre samtidige kilder: skriv **«ukjent»**, ikke konstruer en elegant fortelling. Bevar negativ kunnskap og korreksjoner. GitHub-arkivet kan dokumentere tilstand og enkelte endringer, men arkivet er ikke den levende forståelsesprosessen som fant sted mellom personer, samtaler og forsøk.

**Tirils egen lærdom:** Ikke bare «unngå å forveksle representasjon med ontologi», men også **unngå å forveksle en ryddig historiefortelling om forskning med den faktiske gjensidige læringen som fant sted.**

