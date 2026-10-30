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
