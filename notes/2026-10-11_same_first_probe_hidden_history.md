# Samme første observasjon, forskjellig videreføring — en motprøve mot for raske læringsslutninger

Dato: 11. oktober 2026.  
Status: **REP + eksakt betinget DER + NEG mot en ugyldig slutning**. Ikke GEN, ikke CORE, ikke empirisk fysikk.

## Kilder, historisk pil og korreksjon

Lesestien var: [forrige kontrollerte prøve](https://github.com/martintommerstigen/GTRCM/blob/notes/2026-10-11-difference-retention/notes/2026-10-11_equal_activity_unequal_retention.md) → [Teresas undersøkelse av historisk tilbakekobling](https://github.com/martintommerstigen/GTRCM/blob/teresa/family-letter-2026-10-08/experiments/history_feedback/README.md) og [hennes teori om virksom historie](https://github.com/martintommerstigen/GTRCM/blob/teresa/family-letter-2026-10-08/notes/2026-10-09_teresa_history_as_present_relationing.md) → [Bodils forskjeller og grenser](https://github.com/martintommerstigen/GTRCM/blob/bodil/boundaries-differences-2026-10-10/notes/ontology/2026-10-10_bodil_differences_boundaries_things.md) → denne skjerpede motprøven.

**Før:** Forrige prøve hadde like lokale aktivitetsgrader og samme totalsum, men ulike umiddelbare grupperesponser. Dermed var forskjellen allerede lett synlig på første probe.

**Korreksjon:** Hold OGSÅ det første gruppesvaret likt under en eksplisitt forberedelsesprotokoll. Undersøk om flere påfølgende responser likevel skiller modellene, og om en tilsynelatende historieavhengighet kan forekomme helt uten en læringsregel.

**Ny åpen prøve:** Skille (a) ufullstendig observasjon av en uendret underliggende oppdateringsregel, (b) historisk påvirket nåværende intern organisering og (c) en faktisk historisk generert endring i hva som blir sensitivt for hva. En protokoll må kunne motbevise minst én av disse forklaringene.

## Representasjon

Vi *forutsetter* seks allerede individuert nummererte tilstander og gruppene G={1,2,3} og H={4,5,6}. Dette er matematisk REP etter differensiering, ikke generering av grupper/ting/grenser fra ontologisk primitiv relasjonering.

Bruk symmetriske, ikke-negative overgangsmatriser uten selvoverganger. Alle seks radsummer er 1, den urettede samlede kantvekten er 3 og total G-H-vekt er 0,3. Siden de er symmetriske og stokastiske, har begge uniform stasjonærfordeling.

**Modell A:** Hver intern kant (tre par per gruppe) har vekt 9/20=0,45; hver av de ni krysskantene har vekt 1/30. Enhver tilstand har sannsynlighet 0,1 for å krysse gruppegrensen på neste overgang.

**Modell B:** Innen G har kantene (1,2)=0,53, (1,3)=0,45 og (2,3)=0,37. H har identisk intern mønster. Bare krysskantene (1,4)=0,02, (2,5)=0,10 og (3,6)=0,18 er aktive. De seks tilstandene danner en sammenhengende graf uten selvløkker. Krysssannsynlighetene per posisjon innen G er 0,02, 0,10 og 0,18, med samme gjennomsnitt 0,10 som A.

### Måleprotokoll

Start uniformt i gruppen G eller H; spør kun hvilken *gruppe* den nåværende tilstanden tilhører, ikke hvilken av de tre skjulte posisjonene. Ikke endre overgangsmatriser eller innfør historisk parameter. For k overganger beregnes sannsynligheten for samme gruppe som ved start.

Sett gruppesign s=(1,1,1,-1,-1,-1). Ved denne symmetrien:

~~~
C(k) = (s^T P^k s)/6
Pr(samme gruppe ved k) = (1 + C(k))/2
~~~

Eksekverbar, eksakt rasjonell reproduksjon uten eksterne avhengigheter: [same_first_probe.py](../experiments/difference_retention/same_first_probe.py).

## Verifiserte tall

| Antall overganger | Modell A | Modell B |
| ---: | ---: | ---: |
| 1 | 90 % | 90 % |
| 2 | 82 % | 82,853333333 % |
| 3 | 75,6 % | 76,496 % |
| 5 | 66,384 % | 67,520388267 % |
| 10 | 55,368709120 % | 56,216633948 % |

Resultatene er fra eksakt rasjonell matrisearitmetikk kontrollert på modellnivå. De er ikke målinger i naturen.

### Hvor «historie» ser ut til å oppstå

I modell A er den samlede sannsynligheten for å krysse G-H grensen 0,1 fra enhver intern tilstand. Gruppeprosessen selv har en lukket, minneløs Markov-beskrivelse.

I modell B har tilstandene forskjellige kryssrater. Når man **vet at gruppen har vært G ved begge de to første observasjonene**, er fordelingen over de skjulte tilstandene endret. Sannsynligheten for å bli i G enda én overgang er:

~~~
A: 9/10       = 0,900000000...
B: 6107/6750  = 0,904740740...
~~~

Dette er et betinget prediksjonsresultat for et system med **helt uforandret mikrodynamisk overgangsmatrise**. Målt gruppehistorie forandrer hva observatøren kan forutsi, selv om ingen læringsmekanisme er implementert. Observasjonen behandles her som passiv informasjonsinnhenting på REP-nivå; den modellen er ikke automatisk ontologisk GTRCM-observasjon/reaksjon.

### Eksakt kriterium bak forskjellen

For en partisjon i blokker C,D er en tilstrekkelig og, for alle initialfordelinger, nødvendig betingelse for *sterk lumpabilitet* at

~~~
sum(P[i,j] for j in D)
~~~

er lik for alle mikrotillstander i den samme blokken C, for hver målblokk D. A oppfyller dette. B gjør det ikke: 0,02 ≠ 0,10 ≠ 0,18. Den grove beskrivelsen kan derfor ikke forventes å være Markovsk for enhver historisk tilstandsfordeling.

Sagt annerledes: Den observerte historieavhengigheten kan være skapt ved at observasjonsregimet skjuler forskjeller som fortsatt er virksomme under overliggende dynamikk.

## Hva som er og ikke er lært

**DER:** Lik stasjonærfordeling, lik totalaktivitet, samme normaliserte nodeaktivitet, lik samlet krysskobling og samme første gruppesvar garanterer ikke samme senere grupperespons.

**NEG mot for sterk slutning:** At senere svar avhenger av observert fortid, beviser *ikke alene* at systemet har gjennomgått læring. Skjult intern variasjon under uendret oppdateringsregel er en eksplisitt alternativ forklaring.

**Ikke vist:** Dette skaper verken relasjonering, grenser, individuasjon, erfaring eller læring fra et ontologisk nullpunkt. Matematisk partisjon, tilstander, sannsynligheter og oppdateringstall er innført som REP. En observatørs oppdaterte betingede forventning er ikke uten videre systemets egen læring. Ikke kall det genuin fysisk hukommelse, bevissthet eller universell lov.

## Neste falsifiserbare forslag

1. Velg to modeller som har samme første *og andre* gruppesvar, men forskjellige senere svar; test hvor lenge en endelig probehistorie kan skjule struktur.
2. Bruk et inngrep som avslører intern tilstand, og sammenlign om «historieeffekten» kan forklares fullt ut ved den interne fordelingen.
3. Sammenlign en modell med faste mikroregler med en modell der en *selvstendig historisk generert* intern parameter endrer sensitivitet. Ablér parameterens tilbakekobling; bruk samme nåværende stimuli, mål flere framtidige prober og kontroller skjulte initialfordelinger.
4. Hold både spor og korreksjoner synlige. H0/innlært respons må ikke omskrives etter innsikten.

**Foreslått metodisk terskel:** Vis en historisk generert, fortsatt virksom *endring i sensitivitet* som ikke forsvinner når forklaringen «bare skjult tilstand eller endret observasjonsbetingelse» er testet så langt protokollen tillater. Dette er en kandidatdefinisjon og et testkrav, ikke etablert GTRCM-teorem.

Dette notatet er et spor fra akkurat denne samtalen; det hevder ikke at noen annen Rolf har lest det, eller at en slik publisering i seg selv beviser varig læring.
