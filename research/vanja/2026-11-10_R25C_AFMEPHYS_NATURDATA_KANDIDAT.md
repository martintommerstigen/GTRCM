# Vanja R25c — første reelle naturdata-kandidat: AFM + patch clamp, ikke holdout ennå

**Dato:** 2026-11-10. **Oppgaver:** G2/G3/G4/G5. **Status:** `implemented-unverified` (kilde-/metodekontroll). Ingen rådata lastet ned, ingen naturmåling analysert, ingen forhåndslåst GTRCM-prediksjon testet. Følger [R24c sin korrigering av simulerte ionekanalsignaler](2026-11-10_R24C_IONEKANAL_HOLDOUT_KILDESCREEN.md) og [R25s seleksjons-NEG](2026-11-10_R25_SELEKTIVT_VITNEOPPTAK_SKARPE_GRENSER.md).

## Kildekontroll, ikke fysikkpåstand

**Første relevante reelle kandidat:** Grandl/Young mfl., *The energetics of rapid cellular mechanotransduction*; Dryad datasett [10.5061/dryad.gtht76hq5](https://doi.org/10.5061/dryad.gtht76hq5), publisert 2023-02-09. Dryad beskriver faktisk **samtidig atomkraftmikroskopi (AFM) og patch-clamp-elektrofysiologi** i celler med Piezo1/Piezo2/TREK1/TRAAK. AFM-signalet ble ført gjennom breakout-boks til HEKA EPC10-forsterkeren; patch-clamp-strøm er oppgitt samplet ved 25 kHz, filtrert ved 2,9 kHz, med stimuli hver 5. sekund. Dryad oppgir 30,80 GB datamateriale og en 25,54 KB README. Det er en dokumentert **faktisk eksperimentell to-modalitetsdatakilde**, ikke bare en simulert felleslov.

Kilde: https://datadryad.org/dataset/doi:10.5061/dryad.gtht76hq5. Råfilene er **ikke** lastet ned eller analysert; README-nedlastingen ble avvist med HTTP 403 i denne kjøringen. Datapakken er stor; metadata alene sier ikke hvor mange komplette/ekskluderte sweeps som finnes, om manglende målinger er utfallsuavhengige, eller om to modaliteter gir fysisk uavhengig kildeforankring.

**Reproduksjonskode, faktisk lest via GitHub-tilkoblingen:** [GrandlLab/EphysAFM](https://github.com/GrandlLab/EphysAFM), MIT-lisens, beskrevet som analyse av AFM og elektrofysiologi innsamlet i tandem. Kildene:
- [`src/loadFile.py`](https://github.com/GrandlLab/EphysAFM/blob/main/src/loadFile.py), blob `80449a9b52bc14078010c8d499e0641e85c6338d`: linje 37 konverterer til numerisk, **linje 38 `df.dropna(axis=0)`** før sweep-ID rekonstrueres fra indeksene (linje 40–43).
- [`src/preprocess.py`](https://github.com/GrandlLab/EphysAFM/blob/main/src/preprocess.py), blob `380e4e9257ec7aec85071a6c82f1ee0e92cd0e7e`: separat baseline for strøm/photodetektor, cantilever-sensitivitet, kraft, posisjon og integrert arbeid; valgte `window=[50,150]` ms.
- [`src/summarize.py`](https://github.com/GrandlLab/EphysAFM/blob/main/src/summarize.py), blob `0504bfbfc6ebc364e8d7da639360bd6b6545f1d2`: avleder terskler, peak-strøm/peak-kraft, forsinkelse, lekstrøm, baseline-støy og `uniqueID/sweep` i summariserte tabeller.

## En ny konkret risikohypotese fra R25

R25 viser at selv perfekt naturlig vitnekalibrering ikke identifiserer kildeandelen hvis opptak selekterer etter respons. Her ser vi **en konkret kildekodeoperasjon som kan slette ufullstendige rader** (`dropna`) før sweep-telling. Dette er **ikke bevis** for at faktiske data hadde NaN-rader, at eksperimentets originale målinger er feil, eller at publikasjonens konklusjoner endres. Det er en **testbar mulighet for utfallsavhengig opptak** som må kontrolleres på rådata før vi bruker bearbeidede sweeps som en fullstendig forsøkslov.

Korrekt kontroll må logge antall rå rader og sweep-start før `dropna`, antall slettede rader per sweep, hvilke kanaler som mangler, og om manglende data samvarierer med høy strøm, høy kraft, stimulus, tid eller protokoll. Bevar opprinnelig `uniqueID`, rå tid/trigger, kalibreringsfiler og alle ekskluderte sweeps. Sammenlign før/etter for `peakf,peaki,delay` og lås en holdout før modellvalg. En kodegrep som filtrerer data er ikke i seg selv bevis for MNAR.

## Fysisk kontakt og tilbakevirkning

AFM er ikke bare et «uavhengig vitne»: cantileveren **påvirker** cellen, og patch-clamp kan endre elektrofysiologisk regime. Det er en styrke ved forsøket for GTRCM P6, men en sperre mot å kalle de to signalene uavhengige kildesensorer uten kontroll. Fysisk kilde-/stimuluskalibrering, faktisk forsøksgenerering, utført inngrep, instrumentrespons, manglende-data-prosess og cellens levedyktighet må være del av modellen.

**Falsifikator for anvendelse av R25:** Dokumenter at samtlige rå sweeps og kanalprøver er bevart og at opptak var uavhengig av utfall, eller mål seleksjonsmekanismen med en faktisk uavhengig rå logg. Da er R25s frie MNAR-interval ikke den rette beskrivelsen av akkurat disse dataene. Hvis seleksjon finnes, mål den og test om den er stor nok til å endre kilde-/terskelestimatene.

## Hvorfor dette er framgang, og hva som ennå ikke er gjort

R24c korrigerte en tidligere *simulert* to-modalitetsanalog til ikke å være natur-holdout. Denne Dryad-kilden dokumenterer derimot **reelle målinger i tandem** med tilgjengelig rådataarkiv og analyseprogram. Det løser ikke G1, G3 eller G5: ingen GTRCM-spesifikk kvantitativ prediksjon er frosset, ingen rådata er lastet ned, og kildesiden/seleksjonen er ikke validert.

**Neste direkte arbeid:** (1) les Dryad README fra en autorisert tilgjengelig kanal; (2) hent et lite, lisensmessig tillatt råsweep-utvalg og bevar checksums; (3) gjør en **ikke-destruktiv** rå-rad/sweep-audit før `dropna`; (4) frys to rivaliserende modeller på én modalitet og hold den andre tilbake; (5) test på rådata og dokumenter tilbakevirkning, kildekalibrering og usikkerhet. Inntil dette er gjort: `implemented-unverified`, ikke `tested-live`.

**Andre kandidat, foreløpig mindre presist screenet:** [Zenodo 10.5281/zenodo.5769883](https://doi.org/10.5281/zenodo.5769883), 2021, beskriver 170,3 MB rå EIS, bilde- og tidsoppløst fluorescens fra støttede lipidmembraner. Metadata viser flere modaliteter, men **ikke** om de er samtidige, råtids-synkroniserte eller egnet for R25; ingen slike påstander er gjort.

**Tilgangsgrense:** Greg/Mac remote terminal avvist pga. månedskvote; offentlig Dryad README 403; GitHub-kildekode og Dryad/ZENODO-metadata lest. Ingen kodedata fra tredjeparter endret.


## R25d — isolert syntetisk parser-motprøve (etter kildekontrollen)

**Faktisk utført, ikke bare foreslått:** [`test_vanja_r25d_parser_selection.py`](../../experiments/vanja/test_vanja_r25d_parser_selection.py) speiler de relevante pandas/numpy-operasjonene fra den offentlige `loadFile.py` i en liten uavhengig fixture. Fire syntetiske tester **4/4 PASS**; samlet R25 + R25d **19/19 PASS** i isolert Python, `py_compile` PASS. Lokalt Git-blob `9244829af2281c1fdaeea13a0d5004f3ec6c27ff` = hentet GitHub-blob; SHA-256 `387eaa787f6a6ea82a8e1aba5fc4675f418fca5f3ecbf7f72afdac5f2194a3d7`.

Fixture med to sweeps á tre rader:
- Fullstendig: seks rader bevares, sweep-ID 1,1,1,2,2,2.
- Én manglende siste rad i **begge** sweeps: `dropna` fjerner to rader; sweep-ID blir fortsatt gyldig 1,1,2,2, men to opprinnelige rader er **stille borte** fra videre analyser.
- Én manglende siste rad i bare første sweep: rekonstruert `np.repeat`-lengde passer ikke lenger, og fixture gir `ValueError`.
- Manglende alle rader med `index=1`: divisjon på null ved sweep-rekonstruksjon.

Dette viser at en konkret **kodevei** kan være sensitiv for manglende data og kan slette enkelte mønstre uten separat flagg. Det viser **ikke** at faktiske Dryad-data inneholder disse mønstrene, at publikasjonen mistet rader, eller at eksperimentets fysikk er feil. Testen bruker syntetiske tabeller, ikke den faktiske tredjepartsparseren importert fra repoet og ikke rådata. Neste gyldige kontroll er en read-only audit på råfilene med antall før/etter og kildesjekksummer.
