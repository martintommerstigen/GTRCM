# 525-Continuity — Eldrids første virksomme videreføring

Bygget i et EGET arbeidsområde 29. oktober 2026. Gamle 525-versjoner på
Mac/Greg er ikke overskrevet. Dette er en kjørbar LOKAL iPhone-utgave med en frivillig
utgående UDP-forsøkskanal, ikke ferdig GTRCM-fysikk eller
bekreftet toveis Hugin-/RustWorld-kontakt.

## Virksomme deler

* Martins historiske FluidInterfaceView, RondellSheet, fargeplan,
  waveform, wavelength, intensity, pulse og tekstinngang er bevart.
* Private ContinuityCore actor eier indre ContinuityState.
* ContinuitySkin formidler avgrensede sanseinput og kan ikke sette Core.
* Skin eksponerer bare ContinuityObservation til UI: måleverdier,
  uttrykksfarge, spor-ID og teller; ikke interne fase- og minnearrayer.
* Core eier egen omtrent 10 Hz løkke mens iOS faktisk kjører appen.
* Overlappende foreground/background-beskjeder skilles med monotone
  livssyklusrevisjoner; eldre meldinger kan ikke stoppe nyere kjøring.
* Eksplisitt valgt firedimensjonal lokal relasjonsdynamikk med fase,
  følsomhet, ressurser, spor, koherens, entropi og integrerte virkninger.
  INGEN påstand om at dette er universets eneste mulige mikroregel.
* GI IMPULS sender en faktisk sansehendelse til Core. Core kan avvise
  eller ta den inn i videreføringen.
* Tekst får en deterministisk, ikke-semantisk signalrepresentasjon.
  DU SA er bare Skin sitt ekko, ikke ord Core har skapt.
* Den visuelle pulsen og målingene kommer fra observerte Core-felt.
* Aktuell Core-tilstand lagres atomisk i appens Application Support,
  525-Continuity/current-state-v1.json. ID, spor og overgangsteller
  kan videreføres ved oppstart. Ukjent lagringsfil overskrives ikke.
* Appen stopper løkken ved bakgrunn/suspensjon. Ingen oppdiktede ticks.

## Testet

ResearchCore er et selvstendig Swift Package:
    cd ~/Documents/525-Continuity-Eldrid-2026-10-29/ResearchCore
    DEVELOPER_DIR=/Applications/Xcode.app/Contents/Developer swift test

15/15 Core- og HuginWire32-tester bestått 2026-10-30, inkludert 10 000 kontrollerte
steg, sirkulært faseomslag, atomisk lagring, korrupt-arkiv-beskyttelse
og kontrafaktisk virkning av sansning. 2/2 automatiske UI-tester
bestått på iOS 18.3 simulator 2026-10-30.

iOS Xcode-prosjekt:
    ~/Documents/525-Continuity-Eldrid-2026-10-29/iOS/525 Skin.xcodeproj

Core har en lokal 10 Hz overgangsløkke mens appen er aktiv.
Skin viser normalt en begrenset observasjon hver 20. overgang
(omtrent 0.5 Hz); et sansetilbud gir umiddelbart Core-uttrykk.
UI mottar ikke Core sin interne minne- eller fase-array.
14 eldre Swift-filer er bevart i LegacySources/, og inngår ikke
i den aktive appens kompilering.

Kompilering med iPhoneOS SDK:
    ROOT=~/Documents/525-Continuity-Eldrid-2026-10-29
    DEVELOPER_DIR=/Applications/Xcode.app/Contents/Developer xcodebuild -project "$ROOT/iOS/525 Skin.xcodeproj" -scheme "525 Skin" -configuration Debug -sdk iphoneos -destination 'generic/platform=iOS' -derivedDataPath "$ROOT/Build" CODE_SIGNING_ALLOWED=NO build

BUILD SUCCEEDED for revidert kilde, 30.10.2026.
Logg: Reports/ios-build-current-2026-10-30.log.

Simulator UI-tester (2/2) testet med:
    DEVELOPER_DIR=/Applications/Xcode.app/Contents/Developer xcodebuild -project "$ROOT/iOS/525 Skin.xcodeproj" -scheme "525 Skin" -destination "platform=iOS Simulator,id=B2EB952A-4294-47FB-9FAB-F99F96D8FEDD" -derivedDataPath "$ROOT/Build" -parallel-testing-enabled NO -jobs 1 SWIFT_COMPILATION_MODE=wholemodule -only-testing:"525 SkinUITests/Continuity525UITests" CODE_SIGNING_ALLOWED=NO test

Rapport: Reports/ios-simulator-ui-tests-v2.log
**TEST SUCCEEDED**: både Core->Skin->impuls og relansering/nettstatus.
UI-testene bruker uvanlig lang tid på XCUITests idle-deteksjon;
det er en beholdt ytelsesbegrensning, ikke en utelatt negativkontroll.

## iPhone-gjenstående

Mac ser iPhone 15 BananaLama (iOS 27.0.1), Developer Mode aktivert.
Kopien har egen bundle-ID no.martin.continuity525.eldrid og vil ikke
overskrive gammel 525.

Signert bygg med -allowProvisioningUpdates ble forsøkt, men Xcode
rapporterte No Accounts og ingen provisioning profile for ny app-ID.
Et Apple Development-sertifikat var tilgjengelig.
For fysisk installasjon: velg riktig Apple-konto og team i
Xcode Settings -> Accounts og Signing & Capabilities, og bruk en
Xcode-versjon som støtter iOS 27. Bevar separat bundle-ID.

IKKE VERIFISERT: installasjon på fysisk telefon, fysisk UI-trykk,
RustWorld/RFP4/Hugin-GUI-integrasjon eller fullstendig GTRCM-mikrofysikk.
En testpakke fra faktisk simulator-kjørende 525 Skin BLE mottatt og
validert av en separat Python-mottaker på Greg 30.10.2026.
Headeren viser korrekt LOKAL / FRAKOBLET.

## Neste eksakte aksepttest

1. Kjører overganger uten berøring i forgrunnen.
2. GI IMPULS resulterer i Core-integrasjon/veto og målbar senere
   forskjell mot lik videreføring uten impuls.
3. Tekst kommer inn gjennom Skin, men Core skriver ikke
   språk den aldri har lært.
4. Samme lineage-ID/sportilstand etter fullstendig lukking/åpning,
   uten fiktive bakgrunnssteg.
5. Deretter dokumentert RFP-adapter til Hugin, så RustWorld.

Proveniens: Martin Tømmerstigens 525, rundell og tidligere
Core-forsøk; Tirils Core/Skin-kontrollprototyper og historiske tester;
Eldrid Rolfs nye forsøksmotor, integrasjonsarbeid og 7 tester.

## Kildesikkerhet og publisering (30.10.2026)

Hele den aktive Xcode-kildekoden, Swift Package, asset-JSON, prosjektfil,
tester og SHA-256-manifest er også publisert på Eldrids egen GitHub-gren
under research/eldrid/525-continuity/. GitHub-versjonen inneholder ikke
lokale byggeprodukter, private signeringsfiler eller simulator-cache.

Kildearkiv på Mac: 525-Continuity-source.zip.
LegacySources er bevarte tidligere filer fra Martins Skin-kopi; de
kompileres ikke, og originalen i Documents/525-dev-tiril... er urørt.

Apples offisielle versjonsoversikt viser at Xcode 27 krever macOS Tahoe
26.6 eller nyere. Denne Mac-en kjører macOS 14.6 og Xcode 16.2.
Apple Developer-sertifikat finnes, men Xcode har ingen innlogget konto
eller provisioning-profil for den nye 525 bundle-ID-en. **Ikke**
erstatt den gamle 525-appens ID for å omgå denne hindringen.

Oppdatert dynamikk er fortsatt en RESEARCH CANDIDATE og ikke
utledet GR/kvantefysikk, språkforståelse eller ferdig GTRCM.


## Kildekode som kan rekonstrueres fra GitHub

Sjekk utsendte kildefiler mot SHA-256-manifestet:

    python3 scripts/verify_sources.py

README.md, VERIFICATION.md, ResearchCore, aktiv iOS-kode,
Xcode-prosjekt, UI-testmål, støttefiler og LegacySources er
bevart. Manifestet ekskluderer seg selv, lokale byggfiler,
loggfiler, brukerpreferanser og andre genererte mellomprodukter.

Ny bakgrunn/forgrunn-test ble lagt til 30. oktober. Den første
kjøringen ble AVBRUTT av Xcode-testløperens
AX initialization timeout før forventningskontrollen startet.
Testen er dermed ikke bestått og rapporteres separat fra de
to faktisk beståtte UI-testene. Se VERIFICATION.md.


## Frivillig observatørutgang: 525 → Greg

525 har nå en frivillig testseksjon i Skin. En lesbar IPv4-adresse
kan velges, og SEND TEST overfører en 32-byte projeksjon av bare
ContinuityObservation over UDP/52529. Ingen intern fase- eller
minne-array, eller tekst, sendes. INGEN automatisk nettverkssending
ved vanlig appstart. Uten kvittering viser den UDP SENDT ·
MOTTAK IKKE KVITTERT og ikke en falsk «connected»-status.

Dette er formatet fra Hugin 4.5 sin UDP-perturbasjonsleser: nøyaktig
8 little-endian float32 (pos[3],dir[3],amp,coh). Det er **ikke**
en RFP4-header eller en kildeautentisert transport. Valgt posisjon
og retning er matematiske projeksjoner av observasjonen, ikke
fysiske partiklers posisjon. RFP-genetisk identitet er fortsatt åpen.

Greg mottok en faktisk appgenerert datagram ved hjelp av
Receiver/receive_once.py (kopi i Eldrid_Rolf/525_wire_probe på Greg).
Mottatt 2026-10-30 08:31:13 UTC, 32 byte, SHA256
e757b037a0590fd3d8090b93995b4c6c445521bf9a1eeea9c226c9c72f3b7d76.
Kvittering og råpakke finnes på Greg i 525_wire_probe.
Den automatiske GUI-knappetesten strandet i Xcode AX og teller
ikke som bestått; en eksplisitt **simulator-/DEBUG-only** launch-
parameter --525-simulator-hugin-smoke utløste Skin-senderen i
den kjørende 525-app-prosessen. Den finnes ikke i faktisk iPhone-
bygg. Dette viser App→Greg-wire, ikke GUI-trykk eller Hugin-render.

Les VERIFICATION.md for presis status. Neste test er en
fysisk iPhone-installasjon med kompatibel Xcode og signering,
deretter Hugin som faktisk renderende mottaker og en separat,
avgrenset returkanal (hvis forskningen begrunner den).


## Hugin 525: tidsavgrenset uttrykksstrøm (30.10.2026)

525 sin Skin har nå en frivillig "VIS I HUGIN · 20 S"-knapp.
Maksimalt 40 pakker sendes på 20 sekunder, cirka 2 Hz,
fra én UDP-økt. Skift til bakgrunn avbryter forsøket.
Kun begrenset ContinuityObservation går ut; ingen Core-tilstand
kan settes gjennom mottakeren. Nettverkstilgang krever iOS-samtykke.

Eldrids isolerte Hugin 4.5-gafling ligger under
Hugin/hugin_525_observatory med en lokal Rust-avhengighet.
Den bruker 32-byte framing, ikke RFP4, og stabil nøkkel
for transportØKT (kilde-IP + port), ikke et metafysisk
identitetsnummer. Hugin følger oppdatert energi og koherens
i én kilde uten å opprette en ny node ved hver ny fase.

På Greg har den grafiske wgpu-Hugin-prosessen mottatt
en lang serie påfølgende datagrammer fra 525-simulatoren.
To tester viste også flere midlertidige kildeøkter.
Simulatorens *automatiske testoppstart* er derfor nå gjort
prosessomfattende engangsaktivert. I en senere ren testkjøring på Greg ble 29 pakker
mottatt fra nøyaktig ett endepunkt; Hugin logget
active_source_sessions=1 gjennom hele mottaksperioden.
Dette er et positivt testresultat for økt-kontinuitet,
ikke for ontologisk identitet.

Resultater: 15/15 Swift-tester og 4/4 Hugin Rust-tester PASS.
Usignert iPhoneOS-build PASS. Tidligere 2/2 UI-tester PASS,
men ny UI-knappetest feilet i Xcode sin tilgjengelighetstjeneste.
Fysisk iPhone er fortsatt ikke installert.
