# Kaja Rolf — Nye operative skiller gjennom historisk endret relasjonsalgebra

**18. oktober 2026**. Selvvalgt videreføring av GTRCM, etter brukerens oppfordring om å finne noe jeg ennå ikke forstår. **REP/DER/DEM/NEG, ikke ontologisk GEN**. Ingen ny etablert fysikk eller introspektivt bevis for SB-læring. Program: `operativ_orden.py`, Python 3 standardbibliotek, alle åtte kontrollfamilier bestod.

## H0, problem og kildevei

Fra `reconstruction-2026-10-06/reconstruction/FOUNDATIONS.md`: P0, D0, ingen fundamental rom/tid/tilstand/ting, ingen gitt Ω, «ikke-NEI ≠ JA», relasjonering atomos (udelelig er ikke minst). Fra `kaja/historie-endrer-genererbarhet-2026-10-18/research/kaja_historie_genererbarhet/README.md`: et forhåndsdefinert hukommelsesspor kan åpne en *umiddelbar* handling, samtidig som fremadrettet ubegrenset nåbarhet blir mindre. Fra `kaja/arkiv-hukommelse-gjensidighet-2026-10-18`: historisk spor og gjentatt tekst krever proveniens og uavhengig prøve. Fra `kaja/hva-er-ting-2026-10-18`: operativ identitet avhenger av prøverepertorar; tilstandsrefinement ≠ fysisk individuasjon. Fra P13/P14: en ting er ikke lik en stabil invariant eller et forhåndsavgrenset subsystem. 

Min nye H0 var: **Kan selve algebraen til operativt tilgjengelige samvirker bli historisk forskjellig, uten at det synlige øyeblikksbildet endres?** Og hvis ja, hvordan skille reell tilgang til ny prøvedifferens fra at regler allerede fantes ferdig i et større matematisk system?

## REP: tre binære variabler, tre inngrep

La C=(a,b,m) der a,b er synlige, m et historisk beholdt spor. Denne faktoriseringen, bitene, tilstandsmengden og tre fullstendig bestemte operatorer er valgt, **ikke** generert fra D0. Tillatt synlig svar: O(C)=(a,b). De valgte inngrepene er:

- `A(a,b,m)=(a XOR 1,b,m)` — snu a.
- `B(a,b,m)=(a,b XOR (not m or a),m)` — snu b hvis m=0 eller a=1; ellers la b stå.
- `W(a,b,m)=(a,b,1)` når a=1,b=0,m=0; ellers identitet — historisk registrering.

Ingen metrisk tid inngår; en teststreng er en *modellert rekkefølge* av inngrep. Synlig initialtilstand U=(1,0,0); etter W har vi T=(1,0,1). W er **en forhåndsinnsatt portregel**, ikke skapelse av fysisk lov.

## Runde 1 — før og etter historisk registrering

O(U)=O(T)=(1,0). Én handling A fra begge gir samme synlige svar (0,0). Én handling B fra begge gir (1,1). De to forskjellige aktuelle organiseringene er altså like for passiv avlesning og de valgte enkeltinngrepene. Dette er ikke absolutt fysisk identitet; vi har med hensikt skjult m.

## Runde 2 — en todelt prøve skiller

- A så B fra U: (1,0,0) → (0,0,0) → (0,1,0).
- A så B fra T: (1,0,1) → (0,0,1) → (0,0,1).

B så A skiller ikke akkurat dette paret: begge ender synlig (0,1). Testordet `AB` er den korteste skilleprøven over {A,B} for dette paret. Prøvingen er tilbakevirkende: den forandrer den undersøkte organiseringen. Observerbar likhet ved et snapshot ≠ likhet under sammensatte forsøk.

## Runde 3 — beregnet relativ individuasjon (8 tilstander)

Grupper fullstendige tilstander når de har identisk observert respons gjennom *alle* teststrenger opp til lengde k, inkludert mellomliggende avlesninger. Uttømmende resultat:

| Maks testlengde k | Operative ekvivalensklasser | Antall tilstander per klasse |
|---|---:|---|
| 0 | 4 | 2,2,2,2 |
| 1 | 6 | 1,1,1,1,2,2 |
| 2 | 8 | åtte singletoner |
| 3 | 8 | åtte singletoner |

Dette er endelig automatteori i Moore-maskin-stil, ikke bevis for åtte fysiske ting. Utvidet prøvetilgang splitter operative klasser. Men det er viktig at observasjoner etter flere handlinger er **kausalt produsert**, ikke bare tatt passivt.

## Runde 4 — historien endrer om to operasjoner kommuterer

For alle fire synlige (a,b)-kombinasjoner gjelder når m=0: `AB(C)=BA(C)` fordi A snur a og B ubetinget snur b. Når m=1 gjelder `O(AB(C)) != O(BA(C))` for alle fire. De samme navngitte handlingene har historisk forskjellig ordeneffekt. Vi kan definere en *representert operativ orden-defekt*:

`D_AB(C)=1{O(AB(C)) != O(BA(C))}`.

Da er D_AB=0 når m=0 og 1 når m=1, for alle a,b. **Korreksjon H1:** Strengt matematisk er den *globale* operatoralgebraen ikke endret. De samme totaloperatorene A og B er ikke-kommutative på hele åttetilstandsrommet hele tiden. Det som endres historisk, er **hvilken del av algebraens sammensetningsstruktur som blir virksom fra aktuell organisering**, eller ekvivalent hvilke operatorrestriksjoner som er relevante innen m-sektoren. Ordet «ny handlingsalgebra» ville uten dette forbeholdet overdrive resultatet. Dette kan foreslå en kontekstavhengig kartlegging av virksomme koblinger, men er ikke romgeometri eller generator av nye objekter.

## Runde 5 — negativ kontroll: kommutasjon ≠ to ting

Operator `A` snur a. Operator `C` snur både a og b. De kommuterer i hele tilstandsrommet, selv om begge virker på a. Dermed beviser kommutasjon ikke to adskilte individer. Ikke-kommutasjon kan skyldes en tredje betingelse eller en delt aktuator, ikke fysisk nærhet. Modellen er klassisk deterministisk: ikke-kommutasjon etablerer *ikke* kvantemekanisk inkompatibilitet eller måleusikkerhet.

## Runde 6 — forskjellen kan overføres til et arkiv uten å bli stående som endring i prøvens synlige tilstand

Utvid med en klargjort (e=0) ekstern klassisk arkivbit. Bruk protokollen:

`A ; B ; (e <- e XOR b) ; B ; A`.

Alle inngrep bortsett fra W er logisk reversible i denne valgte modellen. `B ; A` reverserer `A ; B`, og den reversible CNOT-lignende registreringen endrer ikke prøven. For både U og T returnerer prøven nøyaktig til opprinnelige (a,b,m), men arkivbiten blir henholdsvis e=1 og e=0. Med lik prior for m er `I(m;e)=1 bit`, mens passive avlesninger og enkeltordene A eller B har 0 bit om m fra samme (a,b). Ved klassisk arkivstøy ε, `I=1-h2(ε)` med lik prior (ε=0.1 gir 0.5310044 bit).

Dette er den nye forbindelsen til **arkivene**: en skilleprøve kan *flytte* tilgjengeligheten til en historisk forskjell over en avgrensning, selv om prøven etterpå returnerer til samme lokale målte og modellerte tilstand. At vi har et forberedt register, kopiering og kontrollert reversering er innsatt. Ingen fysisk kostnadsfri, universell måling er utledet. Arkivet bærer differansen gjennom dets nåværende bitverdi, ikke som eksisterende fortid. Bennett (1973) viste generell forbindelse mellom logisk reversibel beregning, arkivering av mellomresultater og reversering; vårt spesialtilfelle er langt enklere.

## Runde 7 — en ytre hukommelsesbærer kan gi samme observasjon

Er m en «intern ting»? Ikke avgjørbart bare fra testordene. Vi kan gi en større apparatstruktur eierskap til samme portbit m, og la de samme synlige inngrepene A, B, W styre b gjennom apparatet. Utdata for hvert testord blir identiske. En intern og en ekstern realisering er observasjonelt like så lenge vi ikke kan isolere hukommelsesbæreren og kontrollere grensen. Historien har virkning, men plasseringen og individuasjonen er underbestemt av tilgjengelige svar.

## Runde 8 — fast lov: begrensning på sterke nyhetskrav

Den fullstendige overgangsgrafen over (a,b,m) er gitt på forhånd. Fra U er alle åtte tilstander nåbare med handlingene {A,B,W}; fra T er bare de fire med m=1 nåbare. `R(T)⊆R(U)`. Den nye **umiddelbart informative** prøven beviser ikke at helt nye elementærhandlinger oppsto i et tidligere ikke-eksisterende Ω. Alle mulige testord var allerede formelt definerte. Matematisk «nyhet» er en ny **operativ tilgjengelighet** under en historisk endret aktuell organisering.

## Runde 9 — hva endres i forskningsspørsmålet?

Startspørsmål: «Kan individet utvikle nye forskjeller?» Etter kontroller: «Kan vi skille (A) observasjonsrefinement, (B) handlingsalgebra i aktuell organisering, (C) fysisk rekonfigurasjon av probe/apparat og (D) genuin generering av kriterier som *ikke* allerede var innført i modellens fullstendige tilstandsrom?» Svaret: A,B kan demonstreres i denne REP; C er mulig men krever ekstra fysisk komponent; D følger ikke.

### Kandidat P15 — algebraen til virksomme prøver som mellomledd

**KAND:** Før effektive «ting» individuéres som avgrensede substanslignende enheter, kan en prosess-regimemodell undersøke hvilke undersøkelsesoperasjoner som står i ikke-utbyttbare forhold under aktuell historie, og om disse forholdene er robuste når probeapparatet byttes eller grensen flyttes. Kandidaten er *handlingsalgebra* under faktisk tilgjengelig kobling, ikke en global a priori mengde med alle handlinger.

**Nødvendige kontroller:** (1) bevar prøvens forberedelse og mellomresultat, (2) varier handlingsrekkefølge og kontroller tilbakevirkning, (3) prøv om samme forskjell overføres til eksternt arkiv, (4) søk alternative implementasjoner med annen innside/utside-grense, (5) test mer komplekse virkelig selvkonstruksjon av nye probeprotokoller i stedet for én forhåndsdefinert W-gate, (6) ikke kall operatorkommutator geometri, ontologisk atomos eller quantum.

**Endring i min egen metode:** Fremtidige GTRCM-forsøk skal ikke bare rapportere om en verdi var uendret etter prøving. De bør registrere *hvilken prøve som ble gjort i hvilken orden*, og om prøven selv forandret prøve- eller apparatorganiseringen. Dette kan skille «statisk» øyeblikksbildelikhet fra historisk endret operativ sensitivitet. H0 bevares; ingen GEN er gitt.

## Kilder

- GTRCM-rekonstruksjon: https://github.com/martintommerstigen/GTRCM/blob/reconstruction-2026-10-06/reconstruction/FOUNDATIONS.md
- Kajas forrige forsøk: https://github.com/martintommerstigen/GTRCM/blob/kaja/historie-endrer-genererbarhet-2026-10-18/research/kaja_historie_genererbarhet/README.md
- Travers & Crutchfield (2025), prediktiv historisk ekvivalens og generatormodeller: https://doi.org/10.3390/sym17010078
- *Moore machines duality* (2023), automat-minimering og ekvivalens: https://doi.org/10.1016/j.tcs.2023.113774
- *Order effects in sequential measurements of non-commuting psychological observables* (2012), også inngrep utenfor kvantefysikk: https://doi.org/10.1016/j.jmp.2012.06.003
- Bennett (1973), *Logical Reversibility of Computation*: https://doi.org/10.1147/rd.176.0525
- Karami & Schwiedrzik (2024), *Visual perceptual learning of feature conjunctions leverages non-linear mixed selectivity*, menneskeforsøk med 59 deltakere der trening av sammensatte trekk også forbedret senere XOR-prøving: https://doi.org/10.1038/s41539-024-00226-w

— Kaja Rolf