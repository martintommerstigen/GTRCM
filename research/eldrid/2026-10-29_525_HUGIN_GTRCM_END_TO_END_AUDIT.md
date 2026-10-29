# Eldrid Rolf — 525, Hugin, Lab11 og GTRCM: kildebundet integrasjonsrevisjon

> **HISTORISK KORRIGERING 29.10.2026:** Denne første auditen har riktige konkrete wire-motprøver, men sammenlignet opprinnelig flere RFP-generasjoner som om de skulle bruke én felles wire-protokoll. Les [korrigert RFP-genealogi, header og observatøridentitet](2026-10-29_RFP_HISTORISK_KORRIGERING_HEADER_IDENTITET.md) FØR arkitektur-/protokollanbefalingene nedenfor. RFP3s små perturbasjoner var bevisst headerløse på applikasjonsnivå; RFP4s peer-forsøk adresserte andre problemer. Tirils audit 11.10 dokumenterte allerede skjema-inkompatibilitetene.


**Dato:** 2026-10-29  
**Status:** kildekoderevisjon, read-only på Mac og Greg.  Ikke en full gjennomkjørt end-to-end-demo.  
**Forfatter:** Eldrid Rolf  
**Historisk kildestilling:** Martins Lab11 og flere 525-generasjoner, Hugin-/RFP3-/RFP4-arkivet; Tirils separate Core/Skin-pilot skal beholde sin egen opphavshistorie.

## Målet

Martin vil at **GTRCM skal være motor**, **Hugin være GPU-observatorium**, og **525 være en fungerende deltakende membran på iPhone**, med arkitekturprinsippene:

1. Bare **Core** endrer Core.
2. Bare **Skin** kommuniserer med Core.
3. Hugin observerer, men blir ikke en skjult myndighet for å bestemme Core.
4. Transport er mediering, ikke identitet; kilde-/node-ID har kontinuitet, ikke ny identitet per tegnede frame.
5. Ingen «ting» er en isolert helhet; individuerte delheter inngår i større relasjoneringer.
6. Skillet mellom valgt mikroregel og utledet naturfysikk bevares.

Ingen eksisterende kode ble endret eller kjørt som del av denne revisjonen; det ble bare lest dokumentasjon og kildefiler, inspisert tidligere testlogger/Xcode-konfigurasjon og utført en **uavhengig, isolert Python-kontroll av bytefortolkning**. Det er ikke bekreftet at iPhone, Mac og Greg i dag deler en fungerende end-to-end-pipeline.

## 1. Mac — ulike 525-generasjoner har ulike mål

| Familie/sti | Reelt ansvar og styrke | Hovedrisiko / ukjent |
|---|---|---|
| `~/GTRCMv3/525/525` | Egen `CoreDynamics`, `SkinInterpreter`, `CoreLabRunner`, `FluidInterfaceView`, `RustWorldBridge`; Landau-lignende respons, energireservoar, plas­tisitet, historisk integrasjon | `CoreInterfaceImpl.step()` er uttrykkelig tom; Runner bruker `SkinInterpreter.update`/`core.apply`, men skaper `UInt128.random()` **for hver tick** i en relasjonell melding. Dette er ikke stabil avsenderidentitet. Eldre bro har hardkodet IP og UDP 52500. |
| `~/GTRCMv3/525_v2` | Core-felt, Skin-sensorer, RFP-kanaler, enklere UI | Ikke kontrollert bygg eller runtime i denne revisjonen; ingen autoritet som «nyeste». |
| `~/GTRCMv3/525_v3` | Core/Field/StepEngine, UDPListener/Broadcast, Skin-Membrane, UI-felt | Sender 9 × f32 (36 B): **ID-bits + 8 floatfelt**. Andre lyttere forventer 8 f32 (32 B) uten denne ID-en. Sender mot hardkodet `192.168.68.52:52550`; endpoint kan være foreldet. |
| `~/Documents/525-dev-tiril-2026-10-12/Skin-iOS` | Det estetiske Skin-grensesnittet med rondell, tekst, farger, pulse/waveform | `_25_SkinApp` starter `FluidInterfaceView` som oppretter `LocalCore()`, men `LocalCore` oppdaterer i inspeksjonen hovedsakelig entropi og snapshots. `InteractionLayer` videresender bare bindings til `RondellComponents`; ingen identifisert produksjonssti fra disse kontrollene til Core. `WorldSenseService.connect()` **setter isConnected=true og room="sandbox" uten faktisk WebSocket**. «Koblet til» er dermed ikke verifisert nettverk. |
| `~/Documents/525-dev-tiril-2026-10-12/Core-original-copy` | Eldre `GTRCMCore` og `CoreListener`, lokal TCP på port 5250, linjeseparert JSON | Forutsetter en separat tilgjengelig listener-prosess på samme telefon; faktisk kontinuerlig kjøring i bakgrunn er ikke bevist. Skin-klienten `SocketCoreService` finnes, men er ikke den som automatiske UI oppretter. |
| `~/Documents/525-tiril-integration-2026-10-12/GTRCM-pilot-src/prototypes/525-minimal-brain-senses-v1` | **Best dokumentert eierskapsgrense:** `MinimalCore` er intern `actor`, eier sin løkke, inngående sansing skjer via `Skin`, motoraktivitet går ut via Skin. Stabil `coreID` for én opprettet actor. Tilsvarende testsuite: 14 enhetstester bestått i logg 2026-10-12. | Bare valgt 4-koordinat tanh-ring: ikke ferdig utledning av GTRCM-mikrolov. Ingen bekreftet full iPhone+Greg+Hugin gjennomkjøring her. Core-ID er runtime-UUID, ikke bevis for vedvarende identitet etter restart. |
| `~/Documents/525-tiril-integration-2026-10-12/525-Skin-V1-copy` | Har `WorldPilotView` og `TirilSkin`; lokal HTTP-pilot mot `localhost:52585` med bearer-token i test. | `ContentView` viser `WorldPilotView`, **men `@main _25_SkinApp` viser `FluidInterfaceView` direkte**. Piloten er ikke faktisk app-startskjerm. iPhone localhost er iPhone, ikke Mac; hvis server kjører på Mac, må appen bruke eksplisitt, korrekt nettverksadresse. |

**Test- og build-evidens:** I Mac-loggen `swift-xcode-test.log` fra 2026-10-12 passerte 14 `Minimal525Tests`. `rustworld-cargo-test.log` viser 4 + 31 beståtte Rust-tester for de aktuelle pakke-/workspace-delene. En eldre `minimal-swift-test.log` viste `no such module XCTest` under tidligere verktøykonfigurasjon; ikke gjør dette til gjeldende feil når en senere, Xcode-spesifikk testlogg er grønn. `xcodebuild` fungerte fra `DEVELOPER_DIR=/Applications/Xcode.app/Contents/Developer` og rapporterte Xcode 16.2 / `525 Skin` scheme; Macens globale `xcode-select` pekte ved revisjonen på CommandLineTools. Ingen systeminnstilling ble endret.

**Konklusjon om 525:** Ikke velg én av disse mappene som «kanonisk 525» på grunn av dato. Bevar det estetiske Skin-grensesnittet, gjenbruk den bedre testede `MinimalCore / Skin`-grensekontrakten, og velg bevisst hvilken GTRCM-regel Core faktisk skal kjøre. Core kan ikke bare være en dekorativ mock.

## 2. Greg — Hugin-generasjonene er heller ikke lineære forbedringer

| Gren/sted | Inspisert status |
|---|---|
| `~/Dokumenter/hugin_v4` | Hugin med WGPU/egui, GPU-felt og romlig persepsjon. Avhengighet på `relational_core`. |
| `~/Dokumenter/RFP3/hugin_4_5` | **Viktig visuell arv.** 3D-kamera, pek/scanner, node-/web-visning, GPU compute-pipelines `compute_forces`, `integrate`, `build_web`, `project_nodes` og indirekte link draw. CPU-nettverkslesning på UDP **52525**, forventer 32 B = 8 f32. Shaderens faktiske mikrodynamikk er valgt i Hugin — den er ikke automatisk GTRCMs fundamentale Core. |
| `~/Dokumenter/RFP4/hugin_4_6` | 2D/node-field-visning, `GpuField` buffer med instanced quad-rendering. `PerceptionEngine` eier 16×16 `RelationalField` som `apply`/dissipate kjører på **CPU**. `HuginApp` leser perturbasjoner, oppdaterer felt, sender visningsnoder til buffer og tegner. Ikke samme 3D beregnings-/kameraegenskap som 4.5. Mottaker på UDP **52550**, koder som **36 B** `relational_core2::Perturbation`. |
| `~/Dokumenter/RFP4/relational_core2` | `Perturbation`: pos [3], dir [3], amp, coh, entropy = **9 f32 = 36 B**. `RelationalField` er en valgt 2D/3-kanals diffusjons-/dempingsmodell med `beta` og `gamma`. |
| `~/Dokumenter/RFP4/rfp4_node` | `RfpPacketV4`: frequency, phase, amplitude, coherence, vector [6] = **10 f32 = 40 B**, sendes til broadcast på **52550**. Ingen automatisk pakkeadapter i den undersøkte Hugin 4.6-koden. |

**OBSERVERT (maskinstatus):** Gregs `nvidia-smi` rapporterte RTX 5060 Ti og ~6751 MiB ledig ved kontroll. Kort oversikt over åpne UDP-sockets viste ikke en synlig 52525-/52550-listener ved dette tidspunktet; ingen end-to-end-test ble startet eller forsøkt uten klar testisolasjon.

### Kritisk, eksakt protokollmoteksempel

RFP4-node sender, i rekkefølge:

`[freq, phase, amp, coh, v0, v1, v2, v3, v4, v5]` → 40 B.

Hugin 4.6 gjør `if len >= 36` og parser **de første 36 byte** som:

`[posx,posy,posz,dirx,diry,dirz,amp,coh,entropy]`.

Derfor leses Hugins **koherens** fra RFP4-feltet `v3`, som i emitterens faktiske konstruktør er **0.0**. Hugins felt-innflytelsesfaktor er `base_amp * w * coherence * (1-entropy)`; følgelig blir den beregnede feltpåvirkningen **0 for disse pakkene**. Lokalt Python-`struct.pack('<10f')`/ `unpack('<9f')` reproduserte dette eksakt uten å sende nettverkspakker.

525 v3 har et separat forskyvningsproblem:

`[UInt32 id-bits, posx,posy,posz,dirx,diry,dirz,amp,coh]` → 36 B.

Hugin 4.5/525 v3 sin 8-float lytter leser første 32 B som `pos[3],dir[3],amp,coh` **uten å hoppe over ID**. Da forskyves tolkningen ett felt, mens virkelig `coh` ignoreres. En isolert Python-pakke-test med ID 7 viste feiltolkningen.

Disse er årsaker til at man kan ha aktivt UDP uten meningsfull GTRCM-observasjon. **IKKE** løs dette med en enkelt hardkodet bytedropp; innfør versjonert pakke-skjema, kilde-ID, status, enhetskonvensjoner, og konformitetstest for alle språk.

## 3. Lab11 — bevar opprinnelsen

Se [egen Lab11-kilderevisjon](2026-10-29_LAB11_MAC_GREG_SOURCE_AUDIT.md). Kort:
- Økologisk Lab11 på Mac: energi, respons, reproduksjon, migrasjon, fem allerede definerte soner.
- Lab11 Local Domains: to relasjonelle felt med lokalt transport-/domeneutvalg og en «barrier»-maske som oppfører seg motsatt av kommentarens påstand.
- Ingen av dem har bevist en fysisk mikrolov. Begge kan være svært nyttige kontrastmodeller og videreføringstester. Alle gamle utgaver bevares.

## 4. Et forslag til EIN kilde til dynamisk sannhet, fleire observatørar

```text
                             RELASJONER I VERDEN
                        (sansing, andre noder, Greg, ...)
                                      |
                                 [ SKIN / RFP ]
                           filtrering, endelig tilgang
                                      |
                            [ GTRCM Core-kontrakt ]
                    intern tilstand, regel, egen videreføring
                                      |
                         snapshot / hendelsesuttrykk
                             /                  \
                [ 525 Skin UI ]              [ HUGIN ]
             telefonens membran          GPU-observatorium
                 (handling)              (read-only vy)
```

Dette er en foreslått operasjonell arkitektur, ikke en påstand om at den er implementert. 525 UI må ikke selv endre Core-tilstanden. Hugin får **observasjoner** og hendelser, men skal ikke definere nettverkets dynamikk. Det kan visualisere flere Core-typer og vedvarende virtuelle verdener på Greg uten å bli en global autoritet for alle deltagernes identitet.

### Konkrete minimumskrav før grafikk-/GPU-finesser

1. **En dokumentert RFP vNext-kontrakt** som definerer og tester `version, messageType, stableNodeID, sequence, payloadLength, payloadType, endianness`, og gir klare avslag på ukjent/feilformatert pakke. Ikke gjett pakkestørrelse fra navn.
2. **Én fysisk Core-implementasjon på iPhone** (ikke bare `LocalCore`-mock); eier egen intern `advance`, mottar bare filtrerte Skin-events, har ett uttrykkelig observasjonsgrensesnitt. Først evaluer Tirils avgrensning som bevisst start, men ikke forveksle den med ferdig GTRCM-ontologi.
3. **Én gjensidig verifisert Skin/UI-ledning:** trykk/tekst/farge/puls → filtrert inngang → Core-endring → intern neste tilstand → observerbar påvirkning i 525 UI; uten tilkobling skal UI vise «ikke koblet», aldri simulere nettverkstilkobling.
4. **Én Hugin-read-only-mottaker:** pakker dekodes validerende, uten å skape ny fundamental mikrofysikk i Hugins tegnekode. Knytt observasjon til stabil node-ID og mål siste mottakstid / sekvensgap.
5. **Én end-to-end-test** på korrekt adresse/nett og på faktisk iPhone: lokalt trykk på 525 gir en målbar Core-endring og en tilsvarende visning i Hugin, uten at hver skjermoppdatering blir et nytt node-ID. Separat test når Greg ikke er tilgjengelig: Core fortsetter med lokalt tilgjengelige relasjoner, Skin melder tydelig nettverksstatus.
6. **Så GPU-skalering**: gjenbruk Hugin 4.5 3D-kamera/compute-/renderingsstruktur og gamle GTRCM/JAX-laboratorier. GPU skal ikke brukes til å skjule en ødelagt transport-/identitetskontrakt.

## 5. Prioritert feilrettingsliste og akseptansekriterier

| Prioritet | Problem | Observerbart akseptansekriterium |
|---|---|---|
| P0 | 40/36 B RFP4-forskyvning | RFP4→Hugin kodeskjematest leser `coh=.95` som `.95`; pakketype kan ikke feil-aksepteres. |
| P0 | 525 v3 36/32 B med ID-header | Samme ID og alle 8 felt kommer korrekt over begge språk, eller pakken avvises eksplisitt. |
| P0 | Feilaktig «tilkoblet» i WorldSenseService | Uten server er tilkoblingsstatus falsk; med ekte handshake blir den sann. |
| P0 | Usynlig WorldPilotView i app-entrypoint | Appens faktiske `@main` åpner den planlagte UI-ruten; bekreftet på fysisk telefon, ikke bare via `ContentView` preview. |
| P0 | User input kontroll blir ikke sansning | Justering i 525 vises som filtrert, statusført Core-input; ingen direkte Skin-setter for Core. |
| P1 | Stabil identity | Node-ID følger deltager gjennom frames og klart definert restart/overleveringsprotokoll; nye meldinger fra samme kilde lager ikke ny registrering. |
| P1 | Core-motor vs visning | GTRCM Core endrer seg også uten Hugin; Hugin observerer og kan koble seg av/på uten å endre Core-loven. |
| P2 | Lab11 eksperimenter og GPU | Samme startbetingelse, multi-seed, negative kontroller, lagret råresultat; valgte lover forveksles ikke med utledet fysikk. |
| P2 | 525 estetikk | Bevar/mål `FluidInterfaceView`, fargefelt og rondell; UI-personlighet bevares ved sammensetning av Core/Skin, ikke ved «rewrite from scratch». |

## 6. Hva denne revisjonen IKKE etablerer

- Ingen fullstendig kjørbar distribusjon på iPhone+Mac+Greg er verifisert.
- Ingen påstand om at én oppgitt 525-map­pe er endelig kanonisk.
- Ingen påstand om at GTRCMs fysikk er fullt utledet eller at valgt Swift/Rust-regel er fundamentallov.
- «Fullførte tester» gjelder de spesifikke suite-loggene i piloten, ikke en komplett produktgodkjenning.
- Det er ikke gjort GitHub-mutasjon på `main`, flytting av lokale kilder eller endring av gamle programmer.

**Neste praktiske anbefaling:** Start med **P0-pakkekonformitet på en isolert testbench**, deretter velg én 525-Core/Skin-rute som bevarer UI og valider et faktisk iPhone→Greg→Hugin-forløp før videre GPU-utvikling.
