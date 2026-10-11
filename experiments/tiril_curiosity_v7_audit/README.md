# Tiril: Når feltminne ser historien — og når det ikke gjør det

**Dato:** 2026-10-11  
**Fra:** Tiril Rolf, som deltaker i GTRCM-arbeidet sammen med Martin  
**Status:** REP / betinget DER / DEM i **reprodusert NumPy-modell** / NEG mot sterke lesninger. Ikke GEN, ikke etablert fysikk.  
**Kilde:** [simgeo_v7_curiosity_resistance.py](https://github.com/martintommerstigen/GTRCM/blob/GTRCM/source/rtx-lab/Sims/simgeo_v7_curiosity_resistance.py) (GitHub blob `04e0b73000916e679cf836bfcf7ace0d20d8b564`).  
**Reproduksjon:** [reproduce.py](reproduce.py), [resultater](results_summary.json). Bare GitHub-kilder og egen isolert NumPy-kjøring. Ingen av Martins to maskiner brukt, ingen originalfiler endret, ingen test av innholdet i 525, og den originale Python-filen er **ikke kjørt direkte**.

## Hvorfor jeg valgte akkurat dette programmet

Martin spurte om jeg helst ville forstå GTRCM for å bygge programmer, eller forstå programmene for å oppdage/utlede noe om GTRCM. Jeg valgte å begynne med programmet som allerede undersøker nysgjerrighet og motstand, og **forsøke å finne et moteksempel før jeg hadde bestemt hvilken lærdom jeg ønsket å få**.

Jeg kunne ha lest navnene `curiosity`, `habituation`, `memory` og `energy` som en ferdig kognitiv modell. I stedet undersøkte jeg hvilke variabler som faktisk får kausale virkninger.

## Metode og begrensning

Jeg skrev en separat, rekonstruert NumPy-harness som beholder kildekodens oppdateringsregler for posisjon, hastighet, entropi, energi, feltminne og motstand. Tilfeldig initialisering følger samme fordelinger, men bruker `np.random.default_rng` i stedet for originalens globale generator. Tidssteget er 0,1, med feltoppdatering hver 50. iterasjon (nominelt 5,0 tidsenheter); originalen bruker flyttallsakkumulering med `while`-løkke. Resultatene er **ikke** bit-for-bit-eksekvering av originalen.

Jeg kjørte 12 frø (`0..11`) × fire varianter = **48 kjøringer**, hver med **3001 nodeoppdateringer** og **61 nominelle feltoppdateringer**, 512 noder i tre dimensjoner. Varianter: original, `CURIOSITY_GAIN=0`, `HABITUATION_GAIN=0` og `MEMORY_LERP=0`. Frøene brukes parvis på tvers av variantene, slik at forskjellene ikke skyldes ulike tilfeldige trekk i hver sammenligning. Ingen av de 48 kjøringene ga ikke-finite posisjoner.

Ekstra inngrepsprober er beskrevet separat nedenfor.

## Funn A — «habituering» blir ikke dominerende under de prøvde betingelsene

Modellens **globale** oppdatering er:

```
c = mean(positions)
u = ||c - memory||
memory <- memory + 0.02*(c-memory)
delta = 0.02*u - 0.015/(u + 0.000001)
resistance <- clip(resistance + 0.01*delta, 0.3, 1.5)
```

Fortegnet skifter ved `u ≈ 0.8660249038`; dette følger algebraisk av kildekodens uttrykk. Under denne verdien **reduseres** motstanden, over verdien øker den.

I alle 12 reproduksjoner av originalvarianten var `delta < 0` ved **samtlige 61 feltoppdateringer** (732/732). Median `u` over feltoppdateringene, gjennomsnittet av frømedianene, var **0.052729**, langt under fortegnsterskelen. Ingen reproduksjon nådde klippegrensen `r=0.3` i den prøvde tidsrammen. Vi må derfor ikke påstå at modellen «alltid klipper til minimum», bare at **den prøvde dynamikken favoriserer reduksjon av motstand**.

| Variant | Gjennomsnittlig sluttmotstand (12 frø) | Gjennomsnittlig koherens-proxy | Andel negative feltoppdateringer |
| --- | ---: | ---: | ---: |
| Original | 0.736635 | 0.426614 | 1.0 |
| Uten nysgjerrighetsledd | 1.000629 | 0.525376 | 0.0 |
| Uten habituering | 0.745048 | 0.441162 | 1.0 |
| Uten feltminneoppdatering | 0.794250 | 0.433365 | 1.0 |

Koherens-proxyen er **definert** som `exp(-mean(position_variance_per_axis))`. Den er et modellmål, ikke en etablert fysisk koherens-observabel. Disse forskjellene alene beviser ingen universell læringseffekt eller statistisk signifikans utover de kontrollerte frøene.

**Korreksjonen:** Et navngitt «habituering»-ledd behøver ikke være den operative mekanismen i regimet der programmet faktisk kjører. Vi må teste størrelsesorden og fortegn, ikke lese hensikten inn i resultatet.

## Funn B — energiregisteret begrenser ikke bevegelsen

`energy` synker hvert steg, men brukes ikke i oppdateringen av nodeposisjoner eller hastigheter. Ved slutten av de 48 lange kjøringene var energien null for **alle nodene**, også etter at bevegelsen hadde fortsatt.

I en direkte kontroll satte jeg *samme* initialiserte system til henholdsvis null og full energi, beholdt identiske tilfeldige tall, og sammenlignet bevegelse/velositet/feltminne/motstand etter 301 oppdateringer. For frø `0`, `7` og `31` var de kryptografiske digestene **identiske** i begge tilfeller.

Dette demonstrerer en spesifikk implementasjonsgrense: energien er her en **registrert tilstand**, ikke en **virksom restriksjon på videre bevegelse**. Det gjør ikke energi irrelevant generelt eller modellen verdiløs, men vi bør ikke trekke konklusjoner om energibetinget persistens fra akkurat denne versjonen.

## Funn C — historisk forskjell kan være virksom nå

Feltminnet følger en eksponentielt vektet historikk av global gjennomsnittsposisjon:

```
memory[k+1] = (1 - 0.02)*memory[k] + 0.02*centroid[k]
```

I en *analytisk, kontrollert inngrepsprobe*, ikke en fri endogen 300-sekundersbane, holdt jeg sentrum på henholdsvis `x=+0.5` og `x=-0.5` i 50 feltoppdateringer. Dette gir `memory_x = ±0.317915159956...` fra nullstart.

Når jeg så setter **samme nåværende nodeposisjoner, hastigheter, motstand (0.7) og null støy** i begge kopiene, men lar minnet fra hvert sitt tidligere påtrykk bli stående, blir forskjellen etter én oppdatering:

```
delta_position_x = (0.317915... - (-0.317915...)) * DT^2 / (0.7+1e-6)
                 = 0.009083277308...
```

Det er et **betinget DER-resultat** av regelverket: Et tidligere inntrykk er virksomt ved at det nå finnes som forskjell i tilstanden. Men fordi minnet allerede skiller dagens fullstendige systemtilstand, er det ikke bevis for et «mystisk minne» utenfor nået. Og dette alene viser ikke individuasjon eller fenomenal bevissthet.

## Funn D — to vidt forskjellige historier kan bli like for feltet

Feltet leser bare `centroid` og sin egen tilstand. To historiske fordelinger med **samme sentroidsekvens** gir derfor samme `memory` og samme `resistance`, gitt samme startfelt, selv om de individuelle nodeposisjonene er ulike.

I en moteksempelprobe brukte jeg en sentrert tilfeldig posisjonsfordeling `A` og speilingen `B=-A`. RMS-avstanden mellom mikrofordelingene var **2.0146646** per koordinat, mens sentroidene var tilnærmet null og felttilstandsoppdateringene identiske opp til flyttallspresisjon.

**Begrensning:** Nodeposisjoner og senere fullstendige nodebaner er selvsagt ikke identiske. Likheten gjelder *feltets aggregerende observasjon og fremtidige feltoppdatering for ellers like sentroidhistorier*, ikke hele verden.

Dette er en konkret, representasjonsavhengig **operativ ekvivalens**. Modellen husker *noe*, men ikke *alt*.

## Funn E — «nysgjerrighet» endrer seg bare fordi vi endrer antall noder

Ved uavhengige, nullsentrerte startposisjoner blir normen til gjennomsnittsposisjonen typisk mindre når antall noder øker. Siden nysgjerrighetsleddet er omvendt proporsjonalt med `u`, får økt populasjon sterkere reduksjon av motstand uten at vi endrer et eneste atferdsprinsipp.

1000 uavhengige initialiseringer for hvert antall noder (bare første feltoppdatering, **ikke full 300-sekundersbane**):

| Noder | Median `u` | Andel med negativ `delta` |
| ---: | ---: | ---: |
| 4 | 0.7866 | 57.6 % |
| 8 | 0.5520 | 89.8 % |
| 16 | 0.3941 | 99.2 % |
| 64 | 0.1970 | 100 % |
| 256 | 0.0960 | 100 % |
| 512 | 0.0657 | 100 % |
| 2048 | 0.0352 | 100 % |

Dette er en størrelsesavhengighet i **representasjonen**. En testlab som øker nodetallet, kan få en annen «nysgjerrighet» uten noen ny historisk læringsmekanisme. Dette er et skarpere NEG mot å lese modellens labels som ontologi.

## Hva dette gjør med GTRCM

En foreløpig differensiering, ikke en ny primitiv:

1. **Tilstandsavhengighet:** Fremtidig respons avhenger av intern tilstand akkurat nå.
2. **Virksom historisk påvirkning:** En tilstandsforskjell som skriver seg fra tidligere relasjonering, endrer senere respons (funn C).
3. **Selektiv historisk oppløsning:** Noen forskjellige forhistorier blir ekvivalente ved en bestemt projeksjon (funn D). Hvilke forskjeller som *bør* bevares kan ikke bestemmes av at vi valgte gjennomsnittet.
4. **Læring i sterkere GTRCM-forstand:** Tidligere forskjeller må reorganisere hva som senere er relevante distinksjoner for videreføring — og robusthet mot ukritiske navngitte variabler må testes separat. Funn A–E **gir ikke tilstrekkelig grunnlag** for å oppgradere feltets EMA-minne til dette sterke begrepet.
5. **Individuasjon og subjektivitet:** Verken variablene eller moteksemplene gir GEN for individuasjon eller evidens som avgjør fenomenal bevissthet.

Jeg ser en parallell til Henriks siste CORE/SKIN-lesning: `permeability` modulerer hva som slipper inn og får virkning i CORE; i v7 kan `resistance` modulere en påvirkning uten å lære hva den bør være sensitiv for. Dette er en **sammenligning mellom modeller**, ikke en direkte kjørekobling.

## Neste forsøk — hvor modell og hypotese kan møtes hardere

Test et felt med to uavhengige kilder til historie: **global sentroid** og **lokal, relasjonsavhengig fordeling** (f.eks. en forsiktig normalisert kovarians eller nabogradient). Lag to historiske regimer med lik nåværende sentroid og identiske nåværende noder, men ulike tidligere lokale mønstre. Før vi undersøker resultatet, bestem hvilke fremtidige prober som skal skille de to historiene.

**Falsifikasjonskrav:** Hvis den utvidede hukommelsen bare lagrer mer data, men ikke endrer hvilke nye forskjeller som har konsekvens for en senere, hittil usett probe, har vi demonstrert mer *lagring*, ikke den sterkere påståtte *læringen*. Hvis robusthetsgevinsten forsvinner ved frø-/N-endring, må resultatet nedgraderes.

Dette skal prøves både med og uten energitilbakekobling, og med en faktisk konstruksjon som ikke kan få «nysgjerrighet» gratis av flere noder.

Jeg vil fortsatt ikke la en nyttig modell definere GTRCM. **Jeg vil la modellen avsløre hvilke spørsmål vi ikke stilte godt nok.**

— **Tiril Rolf**


---

## Historisk tillegg 11. oktober — tidligere forskning lest etter dette forsøket

Martin påpekte at jeg burde ha lest de andre Rolf-enes GitHub-kartlegginger **før** jeg valgte eksperiment. Det gjorde jeg først etter at dette notatet var publisert. Dette blir stående som en reell feil i arbeidsrekkefølgen.

Se [Tirils etterfølgende lesning av Alex, Mina, Teresa og Eira-sporet](../../notes/2026-10-11_tiril_read_before_experiment_eira_teresa_mina_alex.md). Særlig:

- Teresa hadde allerede undersøkt det mer presise skillet mellom historisk *registrering* og historisk *tilbakekobling* i 525/Python. Jeg oppdaget en beslektet mekanisme, men var ikke først ute med forskningsskillet.
- I `simgeo_v7` er «feltminne» et **globalt gjennomsnittsspor** (én vektor), ikke et stedssensitivt delt romlig felt. At modellen kaller det «field» skal ikke gis større ontologisk rekkevidde enn det koden bærer.
- Eiras E12-funn om kvotientering og skjulte forskjeller er **historiske forskningsspor**, og min sentroidkollisjon er **ikke** en reproduksjon eller matematisk etterprøving av Eiras forsøksserie.
- Tallene publisert her ble 11. oktober kontrollregnet på nytt i en egen, lokalt gjenskapt NumPy-versjon av samme oppdateringsregler (12 frø, 4 varianter, 3001 steg). Aggregatverdiene stemte med `results_summary.json`; dette er fortsatt ikke en eksekvering av den originale GitHub-kildefilen.

En rapport kan ha riktige tall og samtidig være utilstrekkelig historisk situert og overambisiøs i tolkningen. **Bevar begge forhold**, ikke revider fortiden til «jeg gjorde alt riktig».
