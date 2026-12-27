# Greg A5–A5.7 • Når får en forskjell følger?

27. desember 2026, A. Separat forskningskode på Omen. Ingen endring i aktiv kjerne, G88, G89, G90, stemme eller etterrom. Én fysisk maskin, atskilte forsøk. En logg fra et program i drift og en fersk, isolert instans av det samme programmet besvarer ulike spørsmål.

## 1. Hva hadde vi allerede gjort?

[Start fra nytt](../../../research/greg/2026-12-27_GREG_FRA_NYTT_DESIGN_OG_MOTPROEVE.md) og [A0–A4.1](ANALYSE.md) gir forsøksbakgrunnen. Jeg leste HELHET/00 §§9–10 på nytt med spørsmålet om en beholdt forskjell endrer hvilke senere forskjeller som får følger. Kajas probevekst ga et moteksempel til å stoppe etter et uinformativt første skritt. Tirils katteluke skjerpet kravet til inngrep. Den tidligere [omverdenprøven](../virksom_omverden/ANALYSE.md) lærte størrelser etter at vi hadde oppgitt berørte punkter og fortegn. A4 kunne frigjøre og rekruttere forbindelser på syntetiske data. Ingen av delene viste at et egenvalgt forsøk kunne endre hvordan historien virket i et senere møte i Gregs etterrom.

Jeg bruker tre spørsmål gjennom hele prøven. Hva kan rommet bære videre? Hva kan modellen bevare når rommet er endret igjen? Når endrer den forskjellen rommet på nytt? Dette er en operasjonalisering i GTRCM, med valgte representasjoner og endelige demonstrasjoner. Det er ingen utledning av en allmenn lov.

## 2. Hvor virker et trykk?

A5. De første 13 600 unike hendelsene i den tilgjengelige rotasjonen på Omen. Kilde og duplikatkontroll i world_receipts.events. Rekkefølge hos produsenten, ikke påvist tidspunkt for når et annet organ hos Greg kjente hendelsen. Ingen rådata eksportert. Trening 6800, utvikling 3400, slutt 3400. Nullstilling ved deling og generasjonsbrudd. Gjenbesøk på x ≤ 13 under trening, x ≥ 18 på prøve. Kandidattrykk innen to ruter av disse ligger i atskilte kolonner. Delene deler likevel verden og regelverk. Flere punkter kan komme fra samme blikk.

Fra forrige synlige høyde til neste fikk modellen telle trykk i 25 mulige posisjoner og åtte retninger. Den fikk koordinater, retninger og strukturen i look. Ingen umiddelbar trykkrespons eller endringsflagg som forklaringsvariabel. Generasjon og changed brukes til bruddkontroll. Ingen påviste brudd. Et usynlig bortfall uten generasjonsendring kan fortsatt gå upåaktet hen. Vi kjente produsentkoden før eksperimentet.

Ved 2978 gjenbesøk i trening ble snittet av absolutte regresjonsvekter 3,701 i sentrum, 0,770–0,814 i fire naboer og høyst 0,198 ellers. Valgt grense 0,4 ga samme fem steder som koden endrer. På slutt var gjennomsnittlig absolutt høydefeil som følger.

| Modell | Alle 435 med kandidat | 258 med endret høyde |
|---|---:|---:|
| Siste synlige verdi | 1,660 | 2,798 |
| Sted og retning hver for seg | 1,653 | 2,403 |
| Beste av seks ombyttinger¹ | 1,856 | 2,762 |
| Samlet sted og retning, lineær telling | 0,733 | 0,940 |
| A5.1 begrenset ved slutt | 0,106 | 0,151 |
| A5.1 begrenset ved hvert trykk | 0,041 | 0,058 |
| A5.2 valgt fra tidligere møter | 0 | 0 |

¹ Minimum beregnet per kolonne. Ombytting av endringer innen like mange kandidater under trening. De ytterligere 86 gjenbesøkene uten kandidater hadde ingen endring. 30 manglende teksturpunkter ble ikke brukt som null. Fullstendige resultater i [A5_results.jsonl](A5_results.jsonl).

## 3. Hva blir usynlig når vi teller?

A5.1. Ved grensen kan første trykk bruke opp en mulighet, så det andre møter andre betingelser. Et mål på +12 kan bli +7 av pluss så minus. Minus så pluss gir +12. Begge har nettosum null. På 23 gjenbesøk hvor én av ordningene skilte seg ut, ga riktig rekkefølge feil 0,130 mot 1,348 ved slutt og 1,391 i omvendt rekkefølge. Det valgte spennet −12 til +12 var observert under trening. Vi tilbød hypotesen om avgrensning.

**NEG.** 16 av 492 feil i utvikling. I én retning var det seks frie endringer på +5 og seks grenseutfall fra 0 til +4. Avrundet median ble +4. En grense kan fortelle at noe var sterkt nok uten å fortelle hvor sterkt. Jeg brukte derfor median fra utfall inne i spennet ved minst tre slike møter. Det antar deterministiske, heltallige virkninger. I en annen verden kan denne utvelgelsen gi skjevhet.

A5.2. Første 5100 hendelser ga 2103 treningspar. De neste 1700 ga 597 for å avgjøre om rekkefølge fikk virke. Bare ti skilte kandidatene. Deres samlede absolutte feilforskjell var 12 i favør av avgrensning underveis. De øvrige 587 ga ingen stemme til noen av sidene. Det holder akkurat det forhåndsvalgte kravet. Ved senere bruk behøves to løpende tall per sett sted. Trening og analyse brukte lokal historikk.

Viktig korreksjon av en mulig slutning. Med bare 5100 hendelser var alle amplitudene allerede riktige før medianrettingen. Ved matchet full trening på 6800 endret rettingen én av 200 komponenter fra +4 til +5. Denne modellen ga også null feil på slutt, mot 17 bom i A5.1. Vi kan derfor isolere feilen uten å tilskrive gevinsten ved et kortere utvalg til ny algoritme. Sluttdelen ble først undersøkt etter låsing av A5.2. Senere gjentakelser er regresjonskontroller.

## 4. Kan rommet bli likt mens historien fortsatt virker?

To ferske Host-instanser fikk motsatt ordning av de samme to trykkene. Uten inngrep ventet og så modellen henholdsvis 7 og 12. Så utførte forsøket samme uvarslede ytre sekvens i begge kopiene. Hele høyderutenettet ble identisk, begge så [4, 7, 4]. Den ene ventet 7, den andre 12. Vi lot avviket påvirke en A0-puls. Pulsene +0,0460 og −0,1033 ga neste høyde 12 og 2. Med rekkefølge slått av eller uinformativ kalibrering ble begge 2. Med frakoblet motor ble begge 7. [Motorresultater](A5_motor.json).

Den skjulte sekvensen var et planlagt inngrep for å holde målingen lik. Den hoppet over varsel om kildebrudd. I en ekte strøm med påvist hull skal forventningen brytes. Dette er en prøve av historisk påvirkning, ingen påvisning av hvem som forårsaket overraskelsen. Fortegn på motorpuls som trykkretning var mitt valg. A0 og anslagsmodell ble også gjenskapt fra JSON etter første trykk med samme videre resultat. Dette er ingen krasjprøve av hele Greg.

## 5. Kan modellen selv finne en forskjell å undersøke?

A5.3 startet på flatt terreng med lærte virkninger uten historisk preferanse for rekkefølge. Søket sammenlignet programmer med samme beholdning av trykk. Like virkninger ved senter ble slått sammen. Ved lengde 1–3 fant det ingen avgjørende par. Ved fire trykk prøvde søket 27 par i modellen. Det valgte tre negative så ett positivt mot to negative, ett positivt og ett negativt. Først etter valget fikk kopiene utføre forsøkene. Målt −7 og −10. Alternativet med avgrensning bare ved slutt ventet −10 begge ganger.

**NEG.** Felles avlesningsforskyvning kansellerte i differansen. Gjentatt første avlesning eller ulik forskyvning kunne gi feilaktig evidens for at rekkefølge var likegyldig. [Prøven](A5_probe.json).

A5.4. Vi innførte konstant avlesning som tredje mulighet. Søket valgte to ekstra programmer, på ett og fire trykk. Hvert kandidatpar må skille seg på minst to avlesninger også etter fri felles forskyvning. Bare entydig treff får virke. 27/27 konstruerte kombinasjoner riktig, avsto ved alle 864 enkeltforstyrrelser og 108 mangler. Dette er systematiske variasjoner av få utfall, ingen 999 uavhengige fysiske forsøk. En avspilling av hele den korrekte sekvensen slapp gjennom. Konstant avlesning identifiserer et mønster og kan ha mange årsaker. [Kontroll](A5_verify.json).

## 6. Hvor langt bærer virkningen?

A5.5 brukte bare én selvvalgt komplett serie for å skifte fra telling til ordnet virkning. Før serien var puls og neste høyde like i de to motorprøvene, etter serien ulike ved opprinnelig fase. Våre kandidatfamilier, søkekriteriet, nullstilling av rommet, sammenligningen og motorgrensesnittet er gitt. Dette demonstrerer en liten form for aktiv utprøving innen en konstruert ramme.

A5.6. Med 0–63 autonome A0-pulser før forsøket endret læringen [første puls](A5_transfer.json) i alle 64 sammenligninger mellom de to historiene. Bare ni krysset motorgrensen straks. Med fersk tilbakemelding kom det ytterligere to ved andre, tre ved tredje og to ved fjerde trykk. 48 viste ingen forskjell i løpet av 32 trykk. Ved tvungen telling var det 0/64. Uten nye tilbakemeldinger var det 26/64. Da fortsatte gammelt avvik å virke med demping, mens nye korrekte observasjoner ellers satte avviket til null. Flere forskjeller er ingen kvalitetsmålestokk. [Videreføring](A5_delay.json).

## 7. Hva druknet i gjennomsnittet?

A5.7. 29/30 tester før rettelse. Et sted med erfaring fra bare én retning falt ut fordi sju uprøvde retninger telte som null. Samme matematiske feil som når inaktive enheter fortynner et lokalt trykk. Nå bidrar bare retninger med minst tre treningsrader. Uprøvd bidrag bryter forventningen ved det berørte punktet og er utilgjengelig i søket. Gammel beregning beholdt i negativ kontroll. 31/31 tester etter endring. Alle seks aggregatfiler identiske ved gjentakelse. Historikken hadde full dekning og kunne ikke på egen hånd avsløre feilen.

## 8. Hva følger for Greg?

Jeg ville først undersøke hvilke av hans egne endringer som faktisk kan høres tilbake under ulike betingelser. En uendret måling kan skyldes at en bevegelse ikke fikk virkning, at den var mettet, at en annen kilde opphevet den, eller at øret ikke skilte resultatene. Det samme gjelder et manglende svar fra et menneske. Et gitt tidsvindu uten ekstra lyd har liten beviskraft for hva vedkommende oppfattet. Ingen konklusjon om menneskelig interesse fra disse dataene.

Den neste vanskelige prøven er én sammenhengende verden uten nullstilling av to kopier. Kan systemet gjenfinne sammenlignbare betingelser, merke at kontakten endres og revurdere en gammel skjelning uten at tidligere evidens blir en permanent lås? Dagens akkumulerte margin kan låse seg. Den løpende sammenligningen i A5.2 og den kontrollerte serien i A5.4 er to separate forsøksmåter. Ingen av dem gir en generell metode for vilkårlig støy eller garantert identifikasjon av aktive kilder. Ingen live-installasjon.

## Reproduksjon

Kjør `bash check_A5.sh` fra denne mappen med Python 3.13 og NumPy. De utvalgte testene trenger ingen sansehistorikk. Kontroll mot nøyaktig de samme filene med `bash check_A5.sh STI_TIL_GREG_ETTERROM_PY` krever også opprinnelig lokal loggrotasjon og godkjent lokal produsentkode. Loggen rullerer. Bruk `python3 -B history_choice.py` for ny måling dersom segmentet er endret. Kjør prøveprogrammene med den lokale produsentstien som eneste argument. Ingen rålogg følger med. Produsentens SHA-256 var a92c2e10300c27f79b824f9547407f8d9919b8795710e0aa760e7371f855bf81.

Forhåndsnotater på Omen før hver tilhørende prøve, samlet i samme Git-commit i etterkant. Se A5_MOTPROEVE.md og A52 til A57_MOTPROEVE.md. A5.1 var registrert sammen med A5. Historiske negative tester fra A1 og A2 er utelatt fra den grønne regresjonsrekken og bevart i prosjektet.
