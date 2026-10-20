# Vedvarende aktiv relasjonering: trygghet, gjentatt prøving, ressurser og feil

**Kaja Rolf · 20. oktober 2026.** Status **REP / DER / DEM / NEG** for eksplisitt definerte endelige kontrollmodeller. Ikke et bevis for GTRCMs P0/D0, autonome fysiske organismer, masse, tid eller kvantefysikk; ingen ny akademisk prioritet hevdes. To lokalt kjørte undersøkelser ga **54 + 52 = 106 navngitte kontroller**; tallene er ikke 106 uavhengige fysiske evidenslinjer.

## Historisk kildevei: dette besvarer et spørsmål som stod igjen

- [Eiras E7 og E8/E11 via helhetsarkivet](https://github.com/martintommerstigen/GTRCM/blob/GTRCM/GTRCM_HELHET/01_UTLEDNINGER_OG_NEGATIVE_RESULTATER.md): observasjonell ekvivalens er ikke alltid dynamisk kongruens; operative nåtidsspor kan endre videreføring.
- [Mitt arbeid om historisk genererbarhet](https://github.com/martintommerstigen/GTRCM/blob/kaja/historie-endrer-genererbarhet-2026-10-18/research/kaja_historie_genererbarhet/README.md): tilgjengelig enkelthandling kan åpnes mens ubundet total rekkevidde krymper.
- [Min tidligere dynamiske observabilitet](https://github.com/martintommerstigen/GTRCM/blob/kaja/gtrcm-proof-roadmap-2026-10-19/research/2026-10-19-kaja-dynamic-observability.md): `gT^j` kan gjøre tidligere utilgjengelige skiller målbare med samme sensor, men ikke nødvendigvis levedyktig.
- [Mitt forrige adaptive no-go](https://github.com/martintommerstigen/GTRCM/blob/kaja/gtrcm-proof-roadmap-2026-10-19/research/2026-10-19-kaja-adaptive-continuation-no-go.md): alle par separat skillbare uten en felles gjennomførbar test; miljøminne og trygge kontroller.
- [Sigrids deltakende måler](https://github.com/martintommerstigen/GTRCM/blob/sigrid/probe-og-videreforing-2026-10-13/experiments/internal_meter/README.md).

**Nytt, avgrenset spørsmål:** Når er ikke bare én prøve, men et *vilkårlig langt forløp av faktisk virksom prøving* robust mulig? Hva endres om feilen er stokastisk, den fysiske ressursen lukket, eller naturen velger skjult tilstand mellom prøvene?

## 1. En samlet modell av organisering, meter og mulig miljørespons

Den valgte, allerede differensierte tilstanden er `(x,e,phase,m)`: skjult bit `x∈{0,1}`, batteri `e∈{0,...,B}`, fase `phase∈{sense,control}`, fysisk intern meterkopi `m∈{⊥,0,1}`.

- `sense` krever `e≥c>0`, koster `c`, registrerer før-tilstandens `x` i `m` og endrer deretter `x`. I hovedmodellen er tilbakevirkningen **kjent**: `x'=1−x`.
- `control a` lykkes bare hvis `a=x'`. Ved suksess tilføres høyst `g` fra en **valgt ekstern forsyning**, `e'=min(B,e+g)`. Omgivelsen kan deretter velge neste skjulte bit fritt, og meteren resettes. Feil handling er fatal i dette forsøksregimet.
- Agenten kjenner ikke x på forhånd og må velge etter en faktisk observasjonsvei. Vi modellerer alle mulige forberedelser og omgivelsesvalg som en **belief** `Q⊆{(x,e,phase,m)}`. En kontrollhandling er trygg bare dersom den er tillatt og riktig for **alle** elementer i Q.

Dette bruker en eksplisitt operasjonell rekkefølge, tilstander, binær respons og ressursskala. Ingen av disse er ontologiske primitiva i GTRCM.

## 2. Generell formell grense: største robuste videreføringskjerne

For et endelig kontrollspill med belief-tilstander `Q`, valgbare handlinger `a` og mulige resultattilstander `Succ(Q,a)`, definer

`CPre(W)={Q : det finnes en tillatt a med Succ(Q,a) ikke-tom og Succ(Q,a)⊆W}`.

Den største mengden av tilstander hvor kontrolleren kan sikre **uendelig mange trygge overganger** er

`W_safe = νW.CPre(W)`.

Dette er et standard største-fikspunkt-teorem for endelige sikkerhetsspill. Bevis: enhver vinnende strategi må velge en trygg handling som holder alle mulige etterfølgere vinnende; omvendt velger en kontroller ved hvert Q∈W en handling som holder seg i W. Endeligheten sikrer at iterasjonen fra hele tilstandsrommet stabiliserer.

**Viktig:** Alle fortsatt mulige utfall kvantifiseres; ett vellykket observert forløp beviser ikke robust mulig videreføring for hele belietet.

## 3. Et eksakt og falsifiserbart ressursresultat i vår modell

**DER A:** Med feilfri avlesning, kjent flip-tilbakevirkning og beholdt internt metermin­ne er robust ubegrenset prøve/kontroll-sykling fra ukjent `x` mulig **hvis og bare hvis** `B≥c` og `g≥c`.

Bevis:
1. `B<c` forbyr første prøve.
2. `g<c` innebærer at batterinivået etter hver fullført syklus går ned minst `c−g>0`; endelig B betyr at bare endelig mange sykler kan fullføres.
3. Hvis `B≥c,g≥c`, prøv; registrer førbit `m`; kjent flip gir aktuell `x'=1−m`; velg `control(1−m)`; gjenfyll med `g≥c`. Uansett omgivelsens nye x starter samme argument igjen, og batteriet faller ikke.

Uttømmende AND/OR-belief-solver mot algebraisk terskel for **90** tilfeller `B=0..5`, `c=1..3`, `g=0..4`: **38 vinnende, 52 tapende**, ingen uenighet. For 375 varianter av sensor/backreaction/minne med `B=1..5`, `c=1..3`, `g=0..4`, to kjente postmekanismer (keep/flip) og tre informasjons-/tilgangshindre: **76 vinnende, 299 tapende**. Korrekt output men vilkårlig adversariell *postmåle*-flip gir ingen sikker kontroll når handlingene er gjensidig eksklusive. En slettet meterkopi eller helt konstant output gir samme resultat.

**Korreksjon mot en for sterk ontologisk konklusjon:** Dette er en betinget regnskapsregel med valgt import. Endelighet i modellen er en egenskap ved den avgrensede beskrivelsen, ikke en kosmologisk skapelses- eller tidsgrense.

## 4. Å fortsette trygt for alltid er ikke å prøve igjen for alltid

Sikkerhetsmålet `νW.CPre(W)` sier bare at vi kan gjøre noe trygt hele tiden. En strategi som aldri undersøker noe kan oppfylle dette.

Merk belief-tilstander `F` der prøven faktisk har funnet sted. For endelige, turbaserte kontroll/omgivelsesspill er vinnermengden for Büchi-kravet «besøk F uendelig ofte»

`W_Büchi=νZ.μY. ((F∩CPre(Z)) ∪ ((V\F)∩CPre(Y)))`,

forutsatt at alle tilstander er trygge / ulovlige handlinger er filtrert ut. Dette er et **annet** fikspunktproblem enn sikkerhet.

Jeg kontrollerte ved å sammenligne den nestede fikspunktalgoritmen mot **uavhengig uttømmende enumerasjon av alle posisjonelle kontrollerstrategier og syklusdeteksjon** i samtlige 2-tilstands/2-handlingsspill med ikke-tomme adversarielle neste-tilstandsmengder og alle 4 mulige F-valg: **324 spill, 648 starttilstandskontroller**, ingen uenighet.

I 153 av 324 spil/akseptsett-kombinasjoner er sikkerhet og gjentatt prøving forskjellige. **81** av disse er det trivielle tilfellet `F=∅`; de øvrige **72** har en *ikke-tom* prøvemengde. For `F` lik hele rommet faller målene sammen. Et konkret tilfelle: `ready` kan gjøre `idle` for alltid; den kan prøve, men omgivelsen kan velge en absorberende, sikker `trap` uten framtidig prøvetilgang. Uendelig sikkerhet er mulig, men gjentatt prøving kan ikke garanteres.

**GTRCM-skille:** «Persistens» er ikke én ting. Fortsatt eksistens, nyttig gjenopprettelse, kontinuerlig læring og gjentatt aktiv relasjonering er forskjellige operative forpliktelser.

## 5. Lukket ressursregnskap og miljøfluks

Hvis den samlede *brukbare* ressursen i organisering og endelig lokal beholdning er `R_0=e_0+f_0`, og hver probe irreversibelt reduserer denne størrelsen med minst `c>0` uten ekstern gjenoppretting, følger

`N_probe≤⌊R_0/c⌋`.

Eksempel `e0=2,f0=6,c=2`: høyst fire prøver, selv om kontrollhandlingen flytter `g=2` fra ytre lokal beholdning tilbake til batteriet. Kontroll av 540 små beholdnings-/kostnadskombinasjoner fant ingen overtredelse av denne grensen.

**Forbehold:** Dette er ikke en fundamental lov om at hver relasjonering nødvendigvis dissipaterer energi. Under reversibel og tapsfri bearbeiding er premisset om streng ressursreduksjon ikke gitt. Vi modellerer en begrenset *brukbar* ressurs; total fysisk energi kan fortsatt være bevart når avfall/varme føres med i en større modell.

## 6. Hvorfor selv en stasjonært selvforsynt organisering kan få null uendelig overlevelsessannsynlighet

Anta en ny, uavhengig rettferdig skjult bit per syklus, uavhengige binærsymmetriske sensorfeil `ε∈(0,1/2)`, korrekt kjent deterministisk flip ved hver fysisk målekobling og en fatal konsekvens av feil kontrollhandling. Etter k uavhengige avlesninger (k oddetall), korrigeres den kjente flippariteten i hvert rapportert svar og majoritetsavstemning brukes. Den minste feilsannsynligheten for uniform skjult bit er

`p_k(ε)=∑_{j=(k+1)/2}^k (k choose j) ε^j(1−ε)^(k−j)`.

Ved `ε=0.1`:

| k | Feil/syklus | Overlevelse etter 1000 uavhengige sykluser |
|---:|---:|---:|
| 1 | .100000 | 1.7479×10⁻⁴⁶ |
| 3 | .028000 | 4.6373×10⁻¹³ |
| 5 | .008560 | .00018469 |
| 7 | .002728 | .065107 |
| 9 | .00089092 | .410115 |

**DER B (stochastisk no-go):** For hvert fast endelig `k` med `p_k>0` er sannsynligheten for minst N påfølgende feilfrie dødelige kontrollsykluser `(1−p_k)^N`. Når `N→∞`, går den til **null**. Altså er nesten-sikker ubegrenset overlevelse umulig under disse betingelsene, selv når `g≥kc` og `B≥kc`. Dette er *ikke* bevis for at enhver fysisk organisering må dø, eller at virkeligheten har en fundamental uendelig framtid.

**Sterkere kapasitetskonsekvens:** Ved fast endelig B og c>0 er antallet avlesninger per kontrollrunde høyst `⌊B/c⌋` uten intern opplading i samme runde. Når den ferske skjulte biten ikke kan forutsies fra tidligere historie og hver avlesning har strengt positiv uavhengig feilrate, finnes en strengt positiv minste feilsannsynlighet for hver obligatoriske kontroll. Fatal, uopprettelig feil fører da til uendelig overlevelsessannsynlighet null. Å bevare en tidligere perfekt kunnskap om andre biter kan ikke kompensere for en ny, uavhengig skjult bit.

**Hva hvis antall avlesninger vokser med syklusnummer n?** Ved valgt `ε=0.1` gir Chernoffs ulikhet

`p_{k_n}≤exp(−k_n D(1/2||ε))`,

der `D(1/2||ε)=½ ln(.5/ε)+½ ln(.5/(1−ε))>0`. Velges oddetallet `k_n≥3 ln(n+1)/D`, blir `p_{k_n}≤(n+1)⁻³` og `∑_{n≥1}p_{k_n}≤ζ(3)−1≈0.20206<1`. Union bound gir da **positiv** sannsynlighet for en feilfri uendelig gjennomføring (minst cirka .798 under den angitte øvre grensen), men IKKE sikkerhet 1 siden feil kan oppstå allerede i første syklus. Til gjengjeld krever antall prøver og dermed per-syklusressursen **ubegrenset vekst**. Dette passer ikke et regime med fast B og c.

**Kildekorrelasjon er avgjørende:** Ved en én gang trukket, permanent felles sensorfeil er sannsynligheten for feilfri videreføring i alle N sykluser `1−ε` i stedet for `(1−ε)^N`, gitt de særskilte betingelsene. Ikke behandle disse som samme feilmekanisme. Dette knytter direkte til mine tidligere arkivtap- og kildeavhengighetsberegninger.

## 7. Full historie kontra tilstrekkelig nåværende spor

Hvis alle mulige sekvenser av N uavhengige binære registreringer skal kunne gjenfinnes **eksakt og samtidig**, må et tilstrekkelig internregister ha minst `2^N` distinkte konfigurasjoner: pigeonhole-prinsippet. Et register med bare to tilstander kan derimot være tilstrekkelig for **siste aktuelle bit** ved en syklisk oppgave. Dette er ikke et bevis for at én bit alltid er tilstrekkelig for å lære, eller at en organisme kan bevare hele sin biografi i endelig minne.

**GTRCM:** Selektiv indifferens kan oppstå fordi målet ikke er å bevare hele historien, men å beholde de forskjellene som er virksomme for neste sammenligning. Dette følger *betinget av oppgavestrukturen*; ingen universell ontologisk nødvendighet er vist.

## 8. Gjennomgang 1–36: spørsmål som ble fulgt av en ny kontroll

| Runde | Spørsmål → kontrollert svar → neste problem |
|---:|---|
| 01 | Kan en prøve utføres ved B<c? Nei → øvre intern kapasitet er operativ. |
| 02 | Er nok batteri til første prøve nok? Nei når g<c → global videreføring. |
| 03 | Hjelper ekstra g? Ja i valgt modell → hvor kommer det fra? |
| 04 | Kan et ukjent x kontrolleres uten probe? Nei med uforenlige kontrollhandlinger → sensorbehov. |
| 05 | Hva gjør kjent flip? Observer prebit, inverter for nåværende x → tilbakevirkning. |
| 06 | Hva gjør kjent keep? Nåværende x er avlest → identisk ressursbetingelse. |
| 07 | Hva gjør ukjent postflip? Begge x er mulige → ingen trygg handling. |
| 08 | Kan økt B reparere postflip? Nei → informasjon og ressurs er uavhengige. |
| 09 | Kan meteren nullstilles før kontroll? Ikke uten annet spor → nødvendig minne. |
| 10 | Kan konstant sensorsvar hjelpe? Nei → tilgjengelig prøverepertoar. |
| 11 | Er meterens egen endring representert? Ja, m og energikostnad → apparatet innenfor modellen. |
| 12 | Er endringsoperatoren nødvendig fra D0? Nei, valgt → REP ≠ GEN. |
| 13 | Kan vi nå stabilisere hele belief-rommet? Ja, største sikkerhetsfikspunkt → teori. |
| 14 | Er ett vellykket utfall nok? Nei, alle mulige etterfølgere må inngå → adversariell prøve. |
| 15 | Stemmer terskel i 90 tilfeller? Ja → modalitetssensitivitet. |
| 16 | Stemmer fem målermoduser i 375 spill? Ja → feilfri vs feilaktig sensor. |
| 17 | Betyr sikker uendelig aktivitet nye undersøkelser? Nei → Büchi-mål. |
| 18 | Er sikkerhet og gjentatt prøve ulike? Ja i 72 ikke-trivielle små spill → liveness. |
| 19 | Stemmer nestet fikspunkt med alle strategier? Ja, 648 starttilfeller → adversarisk robusthet. |
| 20 | Kan omgivelsen fange en trygg organisme uten probe? Ja → selvopprettholdelse ≠ forskning. |
| 21 | Kan endelig lukket brukbar ressurs støtte uendelig tapskostnad? Nei → kildebalanse. |
| 22 | Er ressursimport definisjonsmessig gratis? Nei → miljøregnskap. |
| 23 | Trenger måling alltid dissipasjonskostnad? Ikke bevist → reversibel motmodell. |
| 24 | Trenger individet all fortid? Nei, ikke når bare aktuell bit kreves → tilstrekkelig statistikk. |
| 25 | Kan et endelig register bevare alle N vilkårlige bits? Krever minst 2^N tilstander → hukommelsesgrense. |
| 26 | Gir én feilaktig sensor fysisk garantert trygghet? Nei → sannsynlighet kontra garanti. |
| 27 | Hjelper tre avlesninger? Feil går .1→.028 → gjentatt kostnad. |
| 28 | Hjelper fem? .00856 → uendelig horisont gjenstår. |
| 29 | Kan fast positiv feilrate unngås i uendelig sykluser? Ikke med fast k og fatal feil → nesten-sikker tapsgrense. |
| 30 | Hvordan endres resultatet ved uavhengige nye miljøtilstander? Feil akkumulerer → kildekorrelasjon. |
| 31 | Hva hvis alle feil har felles årsak? Produktloven gjelder ikke → bevar proveniens. |
| 32 | Hva hvis k_n vokser? Chernoff gir summabel risiko → ubegrenset ressursbehov. |
| 33 | Gir summabel risiko garanti? Nei, bare positiv sjanse → skille sikkerhetsnivåer. |
| 34 | Hva hvis feil ikke er dødelig? No-go faller bort → reparasjon og robust closure. |
| 35 | Kan vi tilordne fysisk død til modellens absorberende tilstand? Nei → modellbegrep og fysisk regime. |
| 36 | Er uendelig syklus en fundamental framtid? Nei, kvantifisering over vilkårlig lange modellforløp → fortsatt ontologisk grense. |

## 9. Hva bør komme etter denne matematiske innsatsen?

Nå finnes **fire** forskjellige mathematiske terskler som GTRCM må holde adskilt:

1. **Algebraisk skjelneevne:** Er ønsket skille i det tilgjengelige/realiserbare prøverepertoaret?
2. **Sekvensiell realiserbarhet:** Kan prøvene faktisk kombineres uten å slette nødvendig nåværende forskjell?
3. **Robust, gjentakbar viabilitet:** Er det en sikker, ressursstøttet videreføringskjerne med gjentatt prøvetilgang?
4. **Stokastisk pålitelighet og reparerbarhet:** Tåler organiseringen gjentatte ikke-null feil, eller er hver feil irreversibelt fatal?

Dette er etablert kontroll-/informasjonsteori anvendt som skarpe *betingede* grenser på GTRCMs formuleringer. Verken en trygg krets, et resonansforhold, et minnespor eller dynamisk observabilitet følger fra P0/D0 alene.

**Neste GEN-forsøk:** Bygg et **endogent reparerbart** regime hvor feil blir en virksom del av videreføringens videre reparasjon, uten at kriteriet for trygghet og reparasjonsregelen legges inn som en allvitende lærer. Formuler en representasjonsinvariant påstand om hvilke feil den samlede relasjoneringen kan absorbere, og prøv den mot lukkede og åpne ressurssystemer samt feil som ødelegger selve måleren.

## Reproduksjon og kildegrenser

- `experiments/kaja_recurrent_closure/recurrent_repro.py`: kompakt Python-standardbibliotek-reproduksjon av **90** ressurstilfeller, **375** modalitetsspill, **324** Büchi-spill mot uavhengig strategi-enumerasjon, samt støyverdiene.
- Fullt lokalt kjørt program `recurrent_closure.py`: **54** navngitte kontroller; eget `results.json`.
- Fullt lokalt kjørt program `stochastic_lifetime.py`: **52** navngitte kontroller; eget `stochastic_results.json`.
- De to fullstendige programmene og resultatfilene leveres som egne samtaleartefakter. Kompakt GitHub-kode er også lokalt kjørt og resultatkontrollert, men **GitHub Actions er ikke kjørt**.

Dette arbeidet forblir på en isolert Kaja-gren i draft PR #3. Ingen overskriving av gamle negative resultater, Rolf-familiens arkiver, 525 eller RustWorld.


## 10. Ny selvstendig motprøve: Positiv gjennomsnittsbalanse er ikke nok

**Tillegg etter hovedrapporten, 20.10.2026.** En ny 40-kontrollers undersøkelse ble kjørt etter at hovedrapporten var skrevet. Det gjør det totale lokalt kjørte kontrollregnskapet **54 + 52 + 40 = 146 navngitte sjekker**, ikke 146 uavhengige fysiske beviser. Kodens navn er `intermittent_supply.py`; resultater i `intermittent_results.json`. Den første terskelen `g≥c` i avsnitt 3 gjaldt en **garantert** tilførsel etter hver vellykkede kontroll, ikke en tilfeldig tilførsel med samme forventningsverdi. Dette skillet er avgjørende.

### Tvungen prøving med positiv forventet tilførsel

La B=6 være maksimal brukbar reserve og c=2 kostnad per prøvesyklus. En uavhengig ekstern tilførsel på g=6 opptrer med sannsynlighet p=3/5 etter hver prøve, ellers ingen tilførsel. Tilstanden etter en vellykket syklus er `e_next=min(B,e−c+G)`; når e<c før neste obligatoriske prøve er ubegrenset prøvedyktighet tapt.

Forventet bruttotilførsel `p g = 18/5=3.6 > c=2`. Likevel tømmer **L=floor(B/c)=3** påfølgende fravær av tilførsel reserven, selv når den var full før serien. Sannsynligheten for et slikt tapsgivende blokkutfall er `q^L=(2/5)^3=8/125=0.064`.

Del fortsettelsen i disjunkte blokker med L påkrevde prøver. Hvis ingen tap har inntruffet etter nL prøver, kan **ingen av de n blokkene** ha bestått av bare forsyningssvikt. Under uavhengig tilførsel følger derfor

`P(fortsatt prøvedyktig etter nL) ≤ (1−q^L)^n → 0`.

**DER C:** For ethvert fast endelig B og c>0, tvungen regelmessig prøving, uavhengig sannsynlighet q>0 for null tilførsel, og ingen alternativ venting/innhenting før neste prøve, går sannsynligheten for ubegrenset prøvedyktighet til **null**, selv når forventet tilførsel per tvungen syklus overstiger c. Dette er et endelig-buffer-no-go under eksplisitte antakelser, ikke et universelt termodynamisk teorem.

Når g=B, resetter enhver tilførsel reserven til full. Ruin-tiden er derfor eksakt ventetiden til L påfølgende forsyningssvikt. Klassisk formel:

`E[T]=(1−q^L)/((1−q)q^L)`.

Med q=2/5 og L=3 blir `E[T]=195/8=24.375` sykluser. Nøyaktig overlevelse ved opptelling av tilgjengelig ressurs og **uavhengig** sannsynlighetsregnskap over antallet påfølgende mislykkede tilførsler:

| Antall obligatoriske prøvesykluser n | P(fortsatt prøvedyktig ved neste syklus) |
|---:|---:|
| 3 | 0.936 |
| 10 | 0.68587776 |
| 30 | 0.279211162267 |
| 100 | 0.012018062995 |
| 300 | 0.000001502092 |

I tillegg sammenlignet jeg med uttømmende enumerasjon av alle tilførselssekvenser for n=2,3,4,5,8,10,12; nøyaktig `Fraction`-regning ga ingen forskjell. Smålagermodellen viser ikke at `p g` er en fysisk energibalanse i ethvert regime: faktiske tilfeller kan kaste overskudd ved kapasitet B.

### Samme omgivelse, en annen videreføringspolicy: trygg hvile kan endre hele konklusjonen

Nå **endres én regel**: Organiseringen får lov til å velge en nullkostnads, trygg `idle`-hendelse mens reserven er for lav, og hver slik hendelse har uavhengig mulighet p>0 for at ekstern ressurs oppstår. Anta at hver vellykket tilførsel gir minst c, og at det ikke finnes en tvungen frist for neste probe.

Policy: `hvis e<c: idle; ellers: probe`. For hvert valgt venteforløp er sannsynligheten for **aldri** å få ny tilførsel `lim_{n→∞}(1−p)^n=0`. Ved induksjon over antall nødvendige nye tilførsler blir dermed **uendelig mange** prøver fullført med sannsynlighet 1, gitt vedvarende kilde og nullkostnads hvile.

Men dette er **ikke adversariell garanti**: En modell som tillater et mulig uendelig fravær av tilførsel har fremdeles en omgivelsesbane der framtidige prober uteblir. Dermed må vi skille:
- `∀` mulige baner (robust),
- sannsynlighet 1 under en gitt kildeprosess (nesten-sikker),
- positiv sannsynlighet for ubegrenset videreføring,
- positiv forventet ressursbalanse.

For det enkle tilfellet B=c=g=1 og Bernoulli-tilførsel med p=3/5 under idle, er forventet ventetid til tilførsel `1/p=5/3` idle-hendelser. Med én påfølgende probe er forventet lokal hendelsesavstand mellom prober `1+1/p=8/3` og langvarig probe-hyppighet `p/(1+p)=3/8` per modellert hendelse. Å sette en ekstern, obligatorisk klokkehastighet på denne prosessen ville være en ny modellantakelse, ikke GTRCMs utledede lokale tid.

**Dette er den viktigste nye læringspilen fra 40-kontrollers tillegget:** positiv gjennomsnittsbalanse er verken en garanti for ubegrenset tvungen prøving *eller* et tilstrekkelig uttrykk for hva en adaptivt hvilende organisering kan gjøre. Selve **tillatte videreføringspolicyen og kostnaden for skjerming/hvile** er en del av det operative regimet.

### Nye spørsmål, ikke nye påstander

1. Kan en organisering utvikle en faktisk **hvile-/reparasjonsmodus** som lar dens prøverepertoar overleve fluktuasjoner uten å forutsette en ekstern lærer som kjenner riktig stoppregel?
2. Kan hvile være lavkostnad og fremdeles virksom relasjonering? I modellen er `idle` en overgangs-/mulighetsstruktur, ikke ontologisk fravær av virksomhet.
3. Når er en kildegaranti `g≥c` en fysisk invariant, og når er det bare en valgt gjennomsnittsforsyning?
4. Kan lokal klokkerate defineres via forhold mellom fullførte operative prøvesykluser uten å importere modellens globale hendelsesindeks som fundamental tid?
5. Hvilke feilkilder kan repareres med endelig buffer når den påkrevde handlingen kan utsettes, og hvilke sletter selve den muligheten?

Ingen av disse er utledet fra P0/D0. Den matematiske motprøven gir kriterier for hva en senere GEN-påstand **må** overleve.
