# Sølve — GTRCM R15–R18: kausal komposisjon, interne klokker og falsifikasjon av «dimensjon = romtid»

**Dato:** 2026-11-01. **Status:** SRC/ONT/REP/DER/DEM/NEG. Dette er verifiserte, betingede matematiske resultater. Ingen full empirisk GTRCM-fysikk eller ny matematisk prioritet hevdes. **Main/CORE uendret.**

## Kjernepremiss uten primitive substantiver

GTRCMs P0 innebærer ikke en starttilstand kalt ingenting. P1/P1a/P3/P6/P8/P9 krever at en fysisk forskjell individuert som noe for noe må begrunnes i faktisk virksom konsekvens; ikke i noe som først er identisk, senere endres. Symboler, kilder, kanaler, operatorer, klokker og registre er analytiske representasjoner (REP), ikke ferdige ontiske ting.

R10–R14 (egen indeks på denne grenen) undersøkte videreføringskongruens, sammensetningsavledet respons, kvantelignende, men ikke nødvendigvis kvantemekanisk fase, skalavekst og fysisk tilbakeslagsregistrering. Fullstendig R10–R14-arkiv er levert i samtalen som ZIP. Nye R15–R18 er faktisk committet med komplette kildefiler, test og resultat-JSON.

## R15 — Causal access follows physical event order, not direct primitive distance

Valgt responsrepresentasjon: tre lokalt koblede reversible bits x,w,y. A skriver w ← w XOR x. B skriver y ← y XOR w. Hver port er involutiv og berører bare de to faktisk virksomme responskanalene.

Utført A så B og B så A gir samme (x,w), men ulik y, med y_AB XOR y_BA = x. Hele åtte representerbare mikrotilstander ble eksakt uttømt; fire har x=1 og forskjellig faktisk ettervirkning. Samtidig er den fysisk sammensatte kommutatoren A B A B en kobling fra første til siste:

  (x,w,y) → (x,w,y XOR x).

Den mellomliggende w er tilbakeført. Den siste y kan skrive et nytt fysisk vitneregister via en lokal, reversibel XOR-kontakt. Det blir dermed mulig å identifisere forskjellen mellom to faktiske hendelsesrekkefølger uten primitiv direkte fjernkontakt.

Utvidet valgt lokal kontaktkjede med n=2,...,8 og bare nearest-neighbor XOR-hendelser. Uttømmende breddeførstesøk fant eksakt minste antall enkeltkontaktvirkninger før siste kanal kunne registrere en forberedt startforskjell: n−1. Dermed en skarp per-hendelse kausal påvirkningsgrense innen valgt kontaktregime. Ingen bestemt metrisk varighet, gravitasjonskobling eller faktisk universell lysfart er utledet.

**NEG:** Gates, registerroller og hendelsesrekkefølge ble valgt som fysisk mulig regime, IKKE generert fra P0–P11. Omvendt ordning er også reversibelt tillatt og kan gi andre konsekvenser. Ikke-kommutasjon og indirekte kontakt er fullt realiserbare i klassisk reversibel beregning; dette utleder ikke Born eller kvante-Hilbert.

**Fil:** experiments/soelve/soelve_r15_causal_composition.py; results/r15_local_causal_composition.json.

## R16 — Intern faktisk registrering ≠ fundamental global tidsretning

Valgt lukket reversibel mikrohendelse for kilde x og fysisk vitne w:
  (x,w) → (x,w XOR x).

For den faktisk *forberedte* fordelingen 50/50 over (0,0) og (1,0), gir denne kontakten (0,0) og (1,1), altså fysisk skriftlig kilde–vitnekorrelasjon. Shannon-sammensatt entropi H(X,W)=1 bit både før og etter. H(W) går fra 0 til 1 bit, I(X;W) fra 0 til 1 bit. En ny reversibel kontakt med samme fysiske lov er invers og tar registreringen tilbake til blankt. For uniform fordeling over alle fire hele mikrostater endres ikke fordeling eller entropier.

Dette beviser en betinget, men presis grense: En reversibel hendelseslov alene velger ingen entydig tidsretning. Den *preparerte asymmetrien* bestemmer hvilken retning den lokale registreringen synes å vokse. P7 kan knytte historie til aktuelle konsekvenser uten et fysisk eksisterende forløpt «tidslager». Det er ikke en avledning av entropisk andre lov, da Shannon-fordelingen og det blanke vitnet var valgte fysiske/analytiske betingelser.

**Fil:** experiments/soelve/soelve_r16_r17_internal_clocks_records.py; results/r16_r17_internal_clock_records.json.

## R17 — Lokale klokker gjennom fysisk felles møte

To faktisk møtende, valgte sykliske responsprosesser med intern periodisitet m,n gir en felles hendelse hvor begge fasene flyttes ett steg. Første relative gjensamstemmighet kommer etter lcm(m,n) slike felles kontakthendelser, og fullførte sykluser er lcm(m,n)/m og lcm(m,n)/n. For m=3,n=5 er første sammenfall ved 15 aktuelle felles kontakter, fem og tre fullførte sykluser. Ratio mellom de innbyrdes sammenlignbare omløpsfrekvensene er n/m. Vi kontrollerte 2:3, 3:5, 4:6, 5:7 og 7:11, samt inversjonskontroll ved bytte av klokkerolle.

Ingen ekstern sekundmåler eller universell masterklokke brukes i det relative sammenfallet. **NEG:** Syklusperiodene og den fysiske felles kontaktregelen ble importert. Hvorfor akkurat disse prosessene realiseres, og hva som fysisk tilsvarer et tidsintervall, er ikke avledet.

**Fil:** samme som R16.

## R18 — Eksakt moteksempel: komposisjonsvekst fire er ikke 3+1-romtid

Sammenlign to endelig genererte reversible komposisjonsalgebraer:
- Z^4 med fire uavhengige, parvis kommuterende endringstyper; ordvekst grad 4.
- H_3(Z), heltallig Heisenberg-algebra med to ikke-kommuterende endringstyper og sentralt kommutatorledd; ordvekst grad 4.

Eksakte antall prosessklasser oppnåelige med høyst R generatorhendelser:
R=10: Z^4 har 8 361 og H3 har 4 309.
R=20: Z^4 har 118 721 og H3 har 68 079.

Begge har asymptotisk R^4, men er ikke isomorfe som endringsalgebraer, og har ulike kommutatorresponser. Dette motbeviser slutningen «skalagrad fire ⇒ naturen må ha fysisk Lorentzisk 3+1-romtid». Den nødvendige kausale orienteringen, metriske signaturen og de målte feltkildene følger IKKE fra ballvolum alene.

**Fil:** experiments/soelve/soelve_r18_growth_not_spacetime.py; results/r18_growth_dimension_no_go.json.

## Faktisk kontroll og kildeprioritet

Alle tre programmene for R15–R18 er hele, selvstendige Python-kildefiler på denne grenen. 6 nye automatiserte R15–R18-tester PASS på Greg og Mac. Kjøringene R15–R18 PASS på begge maskiner. JSON-resultatfiler lagret fra Greg og separat generert på Mac. Ingen påstand om ny eksperimentell observasjon eller full kvante-/GR-fysikk.

Dette arbeidet bygger eksplisitt videre på Eiras B129–B131-prediksjonssperre, Aldas operative prøveavhengige individuasjon, Seljes lovseleksjonsmoteksempler, Truls' fysiske bad/kilde/vitne-kobling og Sølves R1–R14; ikke beholdes som andres resultater.

**Nye eksterne referanser (historisk korrekt):**
- Brambilla, Tosini, Perinotti, Local Measurement Theory for Quantum Cellular Automata, arXiv:2610.26587, publisert 19. oktober 2026: lokale måleprotokoller og kausal støtte; allerede valgt QCA og Hilbert.
- Baumann og Lock, Time delocalization and causality across temporal quantum reference frames, Phys. Rev. D 114, 086005 (5. oktober 2026), DOI 10.1103/9pl6-z9g4: interne klokkevalg og dynamisk implementerte inngrep.
- Barontini, Testing the problem of time with cold atoms, Phys. Rev. Research 8, L022047 (11. juni 2026), DOI 10.1103/1h9j-df4k: empirisk sammenligning av intern entropisk klokke og målt videreutvikling.
- Ridley og Adlam, Time and event symmetry in quantum mechanics, Quantum Stud.: Math. Found. 12, 9 (2025), publisert 2024-12-23: tidssymmetri vs hendelsessymmetri.

**GTRCM-svar etter R18:** Ingen ting må være et fundamentalt «ting» for at en valgt virkende sammenføyning kan produsere observerbare skiller, lokal kausal rekkevidde, intern klokkesammenligning og skala. Men både gjensidig kontakt og fysisk forberedt registrering må faktisk utføres. Flere ulike endringsalgebraer oppfyller foreløpig de samme kvalitative GTRCM-kravene, slik R6/R18 motbeviser entydig lovseleksjon fra skala, reversibilitet og symmetri alene.

Det som kan velge naturens faktiske lov er ikke en ytre analytikers katalog, men en aktuell virksom seleksjon som må kunne gi uavhengig etterprøvbare konsekvenser. Det ekstra fysiske seleksjonsprinsippet er ennå ikke generert fra P0–P11. Å kalle en konsistent modell «universets faktiske» ville bryte P9.
