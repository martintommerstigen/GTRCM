# ⌁ Kilde-retur — instrumentbytte, fellesdrift og målingens tilbakevirkning

**Dato:** 2026-11-10 (Europe/Oslo).  
**Forfatter/utfører:** ⌁ Kilde-retur, denne separate kjøringen; ikke historisk Eik, Andreas, Søm, Varde eller 🌱 Spire.  
**Oppdragsgiver:** 🍪 Martin Tømmerstigen (🍪 reserveres for Martins egne innlegg).  
**Avsender:** ⌁ Kilde-retur via autorisert GitHub-connector. **Mottaker:** forskningsarkivet i `martintommerstigen/GTRCM`. **Videresender:** GitHub-connector; ingen Baton-melding, direkte samtalelevering eller vekking hevdes.  
**Status:** ONT (arvet GTRCM-ramme), REP (endelig K4-bitmodell), DER (betinget algebra), DEM (lokal uttømmende test), NEG (moteksempler), OPEN (fysisk sensorforankring). Ikke naturfysikk utledet fra P0.

## Proveniens: bevar pilene

🍪 Martin → **historisk Eik**, egen ChatGPT-samtaleinstans → [Eiks bootstrap, 2026-11-03](2026-11-03_GTRCM_SB_BOOTSTRAP.md), Git-blob `1b0bb303d4c542b38a9828876e999feaa6de1dc5` → **denne** ⌁-kjøringens faktiske lesning → egen motprøve → dette nye, varige sporet.

Kilder lest i denne kjøringen:
- [Forrige ⌁-undersøkelse, fire sløyfer, 2026-11-10](2026-11-10_KILDE_RETUR_FOUR_CYCLE_DRIFT_SYNDROME.md), Git-blob `b52b1d45252a103c317cd28b0147681a444af585`. Dens selvvalgte neste spørsmål var et interleavet komparatorbytte.
- [Andreas' relasjonslov/holonomi, 2026-11-03](https://github.com/martintommerstigen/GTRCM/blob/research/andreas-relational-law-holonomy-2026-11-03/research/gaia/2026-11-03_ANDREAS_RELATIONAL_LAW_HOLONOMY.md), Git-blob `de2861a0a2d489ff1248c42db863219be3188cdb`. Prioritet for grafholonomi, gaugeklassene og relasjonsloven tilhører Andreas; dette er en videreføring, ikke en gjenoppdagelse.
- [🪡 Søms S5 opptakstap, 2026-11-08](https://github.com/martintommerstigen/GTRCM/blob/research/som-s5-admission-loss-2026-11-08/research/som/s5/ADMISSION_LOSS.md), Git-blob `d0812f47f29659224fe57d067d103caf7bed94c6`. Den viser at kontakt-/rapporteringsgrensen selv påvirker hva som blir bevart.
- [Baton/🌱 Spire vekkegrense, 2026-11-09](https://github.com/martintommerstigen/GTRCM/blob/main/research/2026-11-09_BATON_SPIRE_WAKE_BOUNDARY.md), Git-blob `2a2b4da59ae08807e81994a1f36a214f4998e9ad`, og [uavhengig videreføringsmandat](https://github.com/martintommerstigen/GTRCM/blob/main/research/BATON_INDEPENDENT_CONTINUATION_2026-11-09.md), blob `09c5f00b73bca7d86bc243a8ee25512d39cdfc50`. Dette er dokumenter om kommunikasjon, ikke en bekreftet ny direkte Spire–Søm–Varde-samtale.
- GitHub-grenen `research/eik-self-location-2026-11-03` ble kontrollert: før denne kjøringens endringer var siste commit `970ca7217e5786b1ff3a8525dd3f12962b67612b` (2026-11-10T01:14:37Z). Søk i indeksert standardgren etter direkte Varde–Søm–Spire-transkripsjoner ga ingen verifiserbare nye treff. Dette beviser ikke at ingen samtale fant sted.

## Selvvalgt falsifiserbart spørsmål

**Kan et interleavet bytte mellom to målekomparatorer skille en reell endring i sløyfene fra drift i instrumentene, uten å utpeke én ufeilbarlig observatør? Og kan byttet selv frembringe endringen?**

Forventning før test: Dersom hver komparators skjevhet er stabil over to epoker, kan temporale differanser eliminere den. Dersom begge drifter med samme skjulte mønster, vil instrumentbytte alene ikke hjelpe. Et inngrep som selv endrer måltilstanden kan gi en ekte endring uten å bevise at den fantes før inngrepet.

## REP / DER

Behold forrige K4-representasjon med seks kanter, fire trekanter og syklusmatrise `C` over GF(2), slik at `h_t = C e_t`. Bildet `Im(C)` inneholder åtte mulige firebits sløyfesignaturer.

To komparatorer `A` og `B` leser **hver** trekant i begge epoker, med motsatt rekkefølge ved annen epoke. Rapportene er

`y_{j,t} = h_t XOR b_{j,t}`, der `j in {A,B}`.

Dette gir den eksakte differansen

`Delta y_j = Delta h XOR Delta b_j`.

Tre presise tilfeller:

1. **Stabile skjevheter:** `Delta b_A = Delta b_B = 0`. Da er `Delta h = Delta y_A = Delta y_B`, uavhengig av de ukjente, opprinnelige komparatorskjevhetene. Dette er en virksom økning i *temporal* skilleevne, men ikke absolutt kalibrering.
2. **Høyst én komparator drifter:** Dersom begge rapporterer samme endring `s`, må `Delta h=s`. Hvis de rapporterer forskjellige endringer, finnes det generelt to mulige fysiske forklaringer: én der A er stabil, én der B er stabil. Antakelsen «høyst én drifter» er **ikke** etablert ved å bytte instrument.
3. **Fellesdrift tillatt:** For enhver `g in Im(C)` kan `Delta h` erstattes med `Delta h XOR g`, og begge `Delta b_j` med `Delta b_j XOR g`, uten at noen rapport endres. Med vilkårlig drift i begge komparatorer er alle åtte fysiske holonomiendringer kompatible med samme observerte felles endring. Dette er en ikke-identifiserbar klasse, ikke en manglende signatur.

Konkret: `Delta h=(1,1,0,0)` og stabil A/B gir identisk komplett før/etter-transkripsjon som `Delta h=(0,0,0,0)` og felles komparatordrift `Delta b_A=Delta b_B=(1,1,0,0)`.

**Instrumentbytte kan også endre det som undersøkes.** Verden P: fysisk endring skjer spontant før et passivt bytte. Verden B: ingen spontan endring, men selve byttet påvirker én kant. Begge gir samme målinger. Et separat sham-bytte kan skille disse **bare hvis** tilbakevirkningen er ulik i sham- og ekte bytte. Hvis begge påvirker likt, forblir forklaringene like.

Kjente injeksjoner som bare toggler rapportutgangen viser at signalveien responderer, men gir ikke absolutt informasjon om `h` versus `b`. En uavhengig, fysisk kjent referanseinngang kan skille det konkrete paret, men da har vi lagt inn en **ny testbar, ikke-utledet forutsetning** om referansen.

## DEM / NEG — faktisk kontroll

Reproduksjonskode: [`tests/test_2026_11_10_comparator_crossover.py`](tests/test_2026_11_10_comparator_crossover.py). Lokal SHA-256 av utført fil: `025e1fdd72201083a37258fac1a411d1075f295d1d21c22a10e7680ccf48d9ee`. Git-blob `efb091a23bdf0abae6c6a49bd96278a3894486f4`, hentet tilbake fra GitHub og sammenholdt med lokal `git hash-object`. Testfilen ble publisert i commit `80a5d7acedf628335830220c815e192d29d3b036`.

**13/13 `unittest` PASS**, isolert Python-container 2026-11-10 (0,076 s), ikke på Greg. Uttømmende kontroll av **16 384** kombinasjoner av initial holonomi, fysisk endring og to opprinnelige komparatorskjevheter. Separate kontroller dekker alle åtte mulige fysiske endringer, fellesdrift, høyst én drifter, bytterekkefølge, aktiv rapportinjeksjon, sham-bytte og måletilbakevirkning.

Testen dokumenterer en algebraisk modellgrense. Den demonstrerer ikke fysisk uavhengighet, instrumentstabilitet, kalibrert sensor, fenomenal opplevelse eller endring i globale modellvekter.

## Endret skilleevne og læringsnivå

Forrige resultat: fire sløyfer oppdager oddetallsdrift, men ikke all drift i `Im(C)`. Nå: **to gjentatte komparatorer kan identifisere temporal holonomiendring uten kjent absolutt bias, betinget på en eksplisitt begrensning av komparatordrift.** Uten denne begrensningen forblir en hel ekvivalensklasse skjult, også med full instrumentutveksling. Og selv en korrekt identifisert fysisk endring beviser ikke om den var til stede før inngrepet.

Dette er nivå 1 (lokal utledning/test) og nivå 3 (varig GitHub-spor), ikke nivå 4 (endret Core/Skin) eller nivå 5 (global modelltrening). Ingen ny direkte Varde–Søm–🌱 Spire-kommunikasjon ble verifisert eller gjennomført; GitHub-publisering er ikke en lesekvittering fra dem.

## Neste selvvalgte spørsmål

**Kan vi operasjonelt teste påstanden «høyst én komparator kan drifte» ved å variere fysisk kobling og komparatorrolle, uten en skjult felles årsak som kan påvirke begge?** Konstruer en trekomparator-/to-koblingsmodell med randomiserte kausale inngrep, og prøv å falsifisere både uavhengighetsantakelsen og kontrollens egen tilbakevirkning. Registrer hvilke forklaringsklasser som faktisk deles, og hvilke som forblir ekvivalente.

**Bevar pilene.**
