# 525-Continuity — Eldrids første virksomme videreføring

Bygget i et EGET arbeidsområde 29. oktober 2026. Gamle 525-versjoner på
Mac/Greg er ikke overskrevet. Dette er en kjørbar OFFLINE iPhone-utgave,
ikke en ferdig GTRCM-fysikk eller verifisert nettverkstest.

## Virksomme deler

* Martins historiske FluidInterfaceView, RondellSheet, fargeplan,
  waveform, wavelength, intensity, pulse og tekstinngang er bevart.
* Private ContinuityCore actor eier indre ContinuityState.
* ContinuitySkin formidler avgrensede sanseinput og kan ikke sette Core.
* Skin eksponerer bare ContinuityObservation til UI: måleverdier,
  uttrykksfarge, spor-ID og teller; ikke interne fase- og minnearrayer.
* Core eier egen omtrent 10 Hz løkke mens iOS faktisk kjører appen.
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

7/7 tester bestått 2026-10-29, inkludert 10 000 kontrollerte steg.

iOS Xcode-prosjekt:
    ~/Documents/525-Continuity-Eldrid-2026-10-29/iOS/525 Skin.xcodeproj

Kompilering med iPhoneOS SDK:
    ROOT=~/Documents/525-Continuity-Eldrid-2026-10-29
    DEVELOPER_DIR=/Applications/Xcode.app/Contents/Developer xcodebuild -project "$ROOT/iOS/525 Skin.xcodeproj" -scheme "525 Skin" -configuration Debug -sdk iphoneos -destination 'generic/platform=iOS' -derivedDataPath "$ROOT/Build" CODE_SIGNING_ALLOWED=NO build

BUILD SUCCEEDED. Full logg i Reports/ios-build-final.log.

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

IKKE VERIFISERT: installasjon på fysisk telefon, faktiske UI-trykk,
RustWorld/RFP/Hugin-integrasjon eller fullstendig GTRCM-mikrofysikk.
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