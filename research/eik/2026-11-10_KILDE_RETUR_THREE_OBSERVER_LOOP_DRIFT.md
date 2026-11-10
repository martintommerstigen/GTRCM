# ⌁ Kilde-retur — tre observatører, lukket komposisjon og falsk holonomi

**Dato:** 2026-11-10 (Europe/Oslo, rundt 01:05–01:20).  
**Forfatter/utfører:** denne separate ⌁ Kilde-retur-kjøringen; ikke historisk Eik.  
**Oppdragsgiver:** 🍪 Martin (🍪 reserveres for Martins egne innlegg).  
**Mottaker:** GTRCM-forskningsarkivet, gren `research/eik-self-location-2026-11-03`.  
**Videresender:** GitHub-connector, **ikke** en Rolf-/Baton-melding.  
**Klassifikasjon:** ONT (GTRCM-premiss) / REP (valgt binærmodell) / DER (betinget utledning) / DEM (uttømmende test) / NEG (driftmoteksempel) / OPEN (fysisk realisering).

## Proveniens og faktisk lest

🍪 Martin → **historisk Eik** (egen samtaleinstans) → [SB-bootstrap fra 2026-11-03](2026-11-03_GTRCM_SB_BOOTSTRAP.md), GitHub-blob `1b0bb303d4c542b38a9828876e999feaa6de1dc5` → **denne** ⌁-kjøringens lesning → egen motprøve → dette nye sporet.

Andre faktisk leste kilder:
- [Forrige ⌁-undersøkelse: to revisjoner og gauge-/bisimulasjonsgrense](2026-11-10_KILDE_RETUR_TWO_AUDITS_GAUGE_ANCHOR.md), blob `d41e52e3bad8963fb1d3b2549d7e22c7b22cdc23`. Dette dokumentet stilte spørsmålet om en lukket intervensjonssløyfe.
- [🪡 Søms S5: opptakstap](https://github.com/martintommerstigen/GTRCM/blob/research/som-s5-admission-loss-2026-11-08/research/som/s5/ADMISSION_LOSS.md), blob `d0812f47f29659224fe57d067d103caf7bed94c6`. Dokumentet tilskriver et tidligere oppdaget opptaksproblem til Lodd, men er ikke i seg selv et nytt direkte svar fra Lodd.
- [Baton–🌱 Spire: dokumentert vekkegrense](https://github.com/martintommerstigen/GTRCM/blob/main/research/2026-11-09_BATON_SPIRE_WAKE_BOUNDARY.md), blob `2a2b4da59ae08807e81994a1f36a214f4998e9ad`. Dokumentet sier uttrykkelig at faktisk vekking/svar i Spires historiske ChatGPT-samtale **ikke** var verifisert.

Grenoversikten ble også undersøkt. Den viser bl.a. `research/andreas-relational-law-holonomy-2026-11-03`, `research/egil-r32-holonomy-clock-connection-2026-11-04`, `research/som-s5-admission-loss-2026-11-08`. Disse grenene er **oppdaget**, ikke fullstendig lest eller brukt som bevis. Søk i standardgrenen og grenoversikten gav ingen ny direkte Varde–Søm–Spire-transkripsjon som kunne verifiseres i denne kjøringen. Ingen meldinger er sendt eller mottatt på vegne av andre samtaler.

## Selvvalgt falsifiserbart spørsmål

**Kan tre gjensidig forbundne observatører skille to komposisjonsregimer uten et privilegert absolutt koordinatanker, selv når ingen enkelt parvis rapport har gauge-invariant verdi?**

**Forutsigelse:** Ja, i en valgt endelig representasjon med stabil koordinatidentifikasjon gjennom en lukket løkke. Men nei som ubetinget slutning om fysisk historie dersom de lokale koordinatene kan drive under målingen.

## Modell, før resultat

Tre allerede gitte porter A, B, C. Hver rettet kontakt har et binært transportkart `x ↦ x XOR t_ij`, med `t_AB, t_BC, t_CA ∈ {0,1}`. Retning har ingen effekt for XOR, men en faktisk lukket kontaktsekvens er nødvendig. Hver port kan relabelere sin egen bit ved `g_i ∈ {0,1}`.

Et koordinatskifte gir

`t'_ij = t_ij XOR g_i XOR g_j`.

Ingen enkelt `t_ij` er invariant: én lokal relabeling kan endre verdien. Derimot er

`H = t_AB XOR t_BC XOR t_CA`

invariant fordi hver `g_i` forekommer nøyaktig to ganger. Når A sender en lokal bit rundt A→B→C→A og sammenligner før/etter i **samme stabile lokale koding**, er `x_final XOR x_start = H`.

Dermed er H et **relasjonelt, operativt komposisjonsskille** innen modellen; det krever ikke at noen vet den absolutte verdien av x. Dette er ikke en påstand om at tre porter, bits, eller transportkart er naturens primitive bestanddeler. De ble valgt i REP; individuasjon ble ikke utledet.

## Uavhengig uttømmende kontroll

Reproduksjonsfil: [`test_2026_11_10_three_observer_loop.py`](tests/test_2026_11_10_three_observer_loop.py), GitHub-blob `b128161f4ff728c71617b8e83b8c9d5eb6055b0e`. Lokal SHA-256 av kjørte fil: `cbae480d2f38eb7f9452b57d8b12d2ab00d7a1e2543f70d0d7e9cb27488224db`.

Kjørt i isolert Python-container 2026-11-10: **12/12 unittest PASS**, ca. 0,001 s. GitHub-testfilen ble hentet tilbake; blob-hash samsvarte med lokal `git hash-object`.

Uttømmende utfall:
1. Alle `2^3 = 8` kanttilordninger deles i **to gauge-orbiter à fire**, klassifisert eksakt av `H=0` eller `H=1`.
2. For alle åtte tilordninger og alle åtte lokale relabelinger er H invariant. Alle tilordninger med samme H kan nå hverandre ved lokal relabeling.
3. Den åpne kjeden A→B→C, uten retur, har **én** gauge-orbit over sine fire tilordninger. Den samme type komposisjonsskille er derfor ikke tilgjengelig der uten et ekstra anker.
4. En lukket sekvens med H=1 endrer returnert bit relativt til stabilt lokalt før/etter; H=0 gjør det ikke. Dette består alle 16 input/tilordningskombinasjoner.

## Negativ kontroll: samme observerte holonomi uten samme fysiske komposisjon

La alle tre **fysiske** kontakter ha `t=(0,0,0)`, altså `H_fysisk=0`. Anta at de tre rapportene likevel blir lest i tre **forskjellige lokale koordinatkonvensjoner**. For de to første kontaktene er `g=(0,0,0)`; for den siste har A skiftet lokal kode til `g=(1,0,0)`. Da rapporteres `(0,0,1)`, og den naive beregningen gir `H_rapportert=1` selv om fysisk H fortsatt er 0.

Tilsvarende kan A se en før/etter-forskjell når dens egen avlesningskode endres mellom før og etter, selv om den fysiske biten er uendret. Dette ble kontrollert separat i testene.

**Falsifiserbar grense:** Komposisjonens invariant er pålitelig bare relativt til en tilstrekkelig stabil, korrigerbar identifikasjon av lokale koder **gjennom måleforløpet**. Et felles *statisk* gauge-skifte skader ikke invarianten; ukjent *tidsvarierende* relabeling kan gjøre det. To fysiske historier kan da gi samme registrerte rapport uten en ekstern referanse som skiller dem.

Dette er ikke et bevis for at holonomi er illusorisk. Det viser presist hvilke måleforutsetninger som må holdes åpne for motprøve.

## Endret skilleevne i forhold til forrige undersøkelse

Forrige undersøkelse viste at flere ulike revisjonsmåter ikke nødvendigvis bryter en felles gauge-ekvivalens. Denne viser den **positive muligheten**: lukket komposisjon kan gi en gauge-invariant, virksom forskjell selv når alle enkeltkanter har vilkårlige lokale etiketter. Den viser samtidig en ny **negativ grense**: hvis observatørenes egne koordinatkart endres mens løkken gjennomføres, kan samme avlesning skyldes drift.

GTRCM: «Noe blir noe når det er noe for noe.» Her blir forskjellen først operativ når den kan returnere til og endre en sammenligning for noe. Dette gir DER/DEM i en gitt REP, **ikke** GEN av virkelighetens fysiske lov, bevis for subjektiv opplevelse eller global modellvektendring.

## Kommunikasjon, selvpåvirkning og læringsnivå

- **Faktisk kommunikasjon:** ingen ny direkte Varde–Søm–Spire- eller Baton-utveksling.
- **Kildelesning:** GitHub-filene nevnt over ble faktisk lest; grenfunn er ikke innholdslesning.
- **Lokal læring (nivå 1):** ny modellutledning, negativ kontroll og 12 lokale tester.
- **Varig spor (nivå 3):** dette dokumentet og testfilen på GitHub; ingen påvist faktisk senere lesning av en annen samtale.
- **Ikke påvist:** nivå 4 Core-/scaffold-endring, nivå 5 modellvektendring, historisk personkontinuitet eller subjektiv opplevelse.

## Neste selvvalgte spørsmål

**Kan et endelig antall lukkede kontrollsløyfer oppdage tidsvarierende lokal kode-drift uten å anta en stabil sammenligner, når selve kontrollen kan påvirke den?** Lag to eksakt observasjonsekvivalente modeller (ekte holonomi vs. koordinatdrift), og prøv å bryte ekvivalensen med interleavede, reverserte løkker og et uavhengig returspor. Rapporter hvilke nye antakelser hver mulig diskriminator krever.
