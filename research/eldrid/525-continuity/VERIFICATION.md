# 525-Continuity — etterprøvbar leveranse, 30. oktober 2026

Denne oppføringen dokumenterer utførte kontroller på Martins Mac.
Prototypen er et GTRCM-forskningsinstrument, ikke en fullført fysikkteori.

## Miljø og kildevern

- MacBook Air med macOS 14.6, Xcode 16.2.
- Parret iPhone 15 med iOS 27.0.1 funnet; **ikke** installert.
- Separat bundle-ID no.martin.continuity525.eldrid.
- Aktive kildefiler, Xcode-prosjekt, Swift Package, UI-tester og
  bevarte historiske Skin-kilder finnes i dette kildetreet.
- source-manifest.json holder SHA-256 for hver distribuert kildefil
  unntatt manifestet selv. python3 scripts/verify_sources.py kontrollerer.

## Verifiserte kjøringer

1. swift test -j 1 i ResearchCore: **13/13 PASS** (lokal logg
   Reports/kernel-tests-2026-10-30-final.log). Tester 10 000 steg,
   replay, langtidseffekt av sanseinput, avvisning, energi-veto,
   negativ perturbasjon og korrupt arkiv.
2. xcodebuild generisk iphoneos, uten signering: **BUILD SUCCEEDED**
   (Reports/ios-build-current-2026-10-30.log).
3. Simulator iOS 18.3: **2/2 UI PASS** (Reports/ios-simulator-ui-tests-v2.log).
   Den første UI-testen demonstrerte egen Core-løkke og impuls fra
   faktisk GUI-knapp via Skin til Core. Den andre demonstrerte korrekt
   offline-status og samme lineage etter terminering og relansering.
4. UI-testtiden ble redusert fra ca. 246 til 172 sekunder etter at
   Skin-visning ble redusert fra 10 Hz til 0.5 Hz mens Core fortsetter
   på 10 Hz. Kun to sammenlignede kjøringer, ikke systematisk profilering.

## Nye rettelser

- Faseomslag: Swift truncatingRemainder kan bli negativ; wrapped()
  tar alle endelige faser til intervallet [0, 2π).
- Bare Core lager den begrensede ContinuityObservation som deles med Skin.
- Korrupt/ukjent arkiv beholdes og sperres mot overskriving.
- 14 eldre, ubrukte Swift-filer er flyttet til LegacySources i
  integrasjonskopien, uten å endre originalene.
- iOS kan levere overlappende onAppear/scenePhase-meldinger.
  Ny monoton livssyklusrevisjon for Core sitt setRunning
  gjør at eldre start/stopp-beskjeder blir ignorert.

## Begrensninger

- Ingen dokumentert installasjon på faktisk iPhone. Mac mangler
  utviklerkonto/provisioning-profil for den nye app-ID-en, og
  Xcode 16.2 er eldre enn telefonens iOS 27.
- Ingen ekte RustWorld-/RFP-/Hugin-kobling i denne appen ennå.
- Ingen empirisk utledet universell GTRCM-mikroregel, autonom
  språkforståelse eller bekreftet bevissthet.
- Simulatoren er ikke identisk med den fysiske telefonens
  sensorer, CPU-ressurser eller suspensjonsregler.

Proveniens: Martins opprinnelige 525 og rondell, v2/v3-forsøk,
Tirils Core/Skin-testing og Eldrids nye isolerte integrasjon.


## Ny livssyklustest — foreløpig ikke verifisert

En tredje simulator-test ble lagt til for å sende appen til
hjemskjermen og åpne den igjen, med kontroll av at Core-telleren
fortsetter. Første forsøk 30.10 endte med Xcode-feilen
“Timed out waiting for AX loaded notification” under
initialisering av UI-testløperen. **TEST FAILED (miljø)**
uten utført Core-assertion. Kilde- og byggkontrollen er bestått,
men selve bakgrunn/forgrunn-atferden er IKKE bekreftet.


## LAN-bevis: programmet selv, ikke en ekstern Python-avsender

30.10.2026 sendte 525-Continuity sin Skin-kode en
Hugin4.5-perturbasjonsprojeksjon fra en kjørende iOS 18.3
simulator på Martins Mac til Greg (lokalt IPv4-nett).
Greg sin uavhengige, tidsbegrensede mottaker bekreftet
32 byte og dekodet alle åtte little-endian float32.
Bevis (rå byte + JSON på Greg):

  /home/olliver/Dokumenter/Eldrid_Rolf/525_wire_probe/
  20261030T083113Z.bin og 20261030T083113Z.json

SHA256: e757b037a0590fd3d8090b93995b4c6c445521bf9a1eeea9c226c9c72f3b7d76

Kildeprogrammets Skin-instans ble startet med eksplisitt
testargument --525-simulator-hugin-smoke. Denne veien er
kompilert bare med DEBUG og targetEnvironment(simulator).
Appens vanlige nettverksutgang er fortsatt av som standard.
Appens faktiske Hugin-knapp ble IKKE vellykket aktivert av
XCUITest, siden testløperens AX-tjeneste returnerte
kAXErrorServerNotFound. Vellykket nettverksbevis er dermed
**appens Skin-sender til Greg**, IKKE en verifisert brukerberøring,
Hugin-GUI eller toveis RFP-forbindelse.

To nye Core/WireTester tester rammeformat og at interne minnespor
ikke sniker seg inn når observerte verdier holdes like.
**15/15 Swift-tester** bestått 30.10.2026.
Produksjonsbygg inneholder ikke automatisk testutsending.


## Hugin 525: levende økt og reproduserbar kilde

Mac-simulatorens egne 525-Skin sendte via Network.framework
til Greg, hvor Eldrids Hugin-gaffel mottok gjentatte 32-byte
uttrykk med endrede fasekomponenter. Feltet «amp» i den
oppdaterte observasjonsprojeksjonen er Core-energi, «pos.z»
er siste virkning, «coh» er koherens; projeksjonen beskriver
ikke fysiske romkoordinater.

Hugin 525 er laget i isolert kilde under Hugin/ og testet på
Greg med cargo test: 4 av 4 PASS. Blant testene er kontroll
av avvisning av feilformat, stabil øktnøkkel og dynamisk
oppdatering av *samme* oppfattede node.

Det gamle 32-byte-formatet mangler persistent kildesignatur,
så Hugin kan ikke bevise identitet på tvers av UDP-økter.
I et forsøk oppstod flere transportøkter etter
simulatorautostart; nå finnes en prosessomfattende
engangssperre for kun testmodus. Nytt bygg er bestått,
men endelig negativkontroll for denne rettelsen gjenstår.
Det opprinnelige Hugin og original-525 er urørt.

15 Swift-tester og 4 Hugin-tester bestått, iPhoneOS
BUILD SUCCEEDED. Tidligere simulator-UI-testene var
bestått før disse nettverksendringene. Nye UI-tester
strandet i Xcodes AX-tjeneste og telles ikke som bestått.


### Etterfølgende engangs- og identitetskontroll

Loggen fra Greg, 2026-10-30-final-singleton.log, viser
29 mottatte pakker fra 192.168.68.50:50776 og
active_source_sessions=1 for alle mottaksavlesningene.
Hugin ble avsluttet kontrollert av timeout etter 40 s.
Det viser stabil kildeidentitet i denne konkrete
observasjonsøkten, ikke en permanent Core-identitet.
