# Andreas AB1 — Antibygging, «dette er ikkedette» og hvorfor ingen kontaktflate kan gi oss et minste bærelag

**Dato:** 2026-11-04  
**Gren:** `research/andreas-g20-antibuild-no-minimum-2026-11-04`  
**Base:** `research/egil-r0-residual-individuation-2026-11-04`  
**Kildepil:** Martin → Roger («antibygge») → Martins korreksjon «det er ikke noe minste» → Andreas. Egil R0 er brukt som bevart metodisk mellomledd, ikke som identitetsfortsettelse.  
**Status:** ONT (arvet GTRCM-premiss), REP, DER, DEM, NEG, OPEN. **Ikke full fysikk-GEN.**

**Nummereringskorrigering:** Denne antibyggingslinjen fikk først lokale G20–G23-navn før det ble oppdaget at repoet allerede har en annen Andreas G20–G30-linje. Kanonisk navn her er Andreas AB1; historiske branch-/scriptnavn beholdes kun som proveniens.

## 0. Korreksjonen

Rogers viktige vending var:

> Ikke bygg verden av ferdige ting; undersøk hvordan noe blir skillbart fra det det ikke er.

Men formuleringen

[
\text{virksomhet}\to\text{forskjell}\to\text{individuasjon}
]

er fortsatt farlig dersom den leses som en universell produksjonsrekkefølge med tre ferdige ontologiske bestanddeler.

Den strengere formuleringen i denne linjen er:

[
\boxed{\text{dette er ikkedette}}
]

Dette betyr **ikke**:

- at to ferdige objekter eksisterer først;
- at universet er binært;
- at en romlig strek må finnes;
- at et «før» eksisterer der skillet manglet;
- at én side er ontologisk primær;
- at skillet må vedvare;
- at det finnes et minste nivå hvor første skille «egentlig» skjer.

«Dette» og «ikkedette» er navn gitt **etter at et skille er virksomt for noe**. Det operative innholdet er ikke ordene, men at utbytting / sammenblanding ikke lenger er konsekvensfritt.

## 1. Viktig metodisk skille: matematisk carrier er ikke fysisk LEGO

Ingen matematikk kan skrives uten at vi selv skiller tegn, variabler eller uttrykk fra hverandre.

Antibygging kan derfor ikke bety:

> «bruk aldri sett, tilstander, noder eller symboler i modellen.»

Det ville gjøre modellering umulig.

Kravet må være strengere og samtidig brukbart:

> **Ingen representasjonsforskjell får fysisk status bare fordi modellen har et eget symbol for den.**

Et carrier-sett kan være analytikerens bokføring.

Det fysiske innholdet må være invariant under endringer i bokføringen som ikke endrer noen virksom konsekvens.

Dette gir et testbart **antibygg-invariansprinsipp**:

For en valgt faktisk/representert kontaktflate (Q), hvis to modeller (M) og (M') er operativt uatskillelige under alle tillatte (Q)-forløp,

[
Msim_Q M',
]

kan en størrelse (F) bare tolkes som fysisk definert ved denne kontaktflaten dersom

[
Msim_Q M'
Longrightarrow
F(M)=F(M').
]

Rå nodetall, skjult state-cardinalitet og tilfeldige label-ID-er feiler denne testen i G20.

## 2. G20-satsen: vilkårlig skjult carrier-multiplikasjon kan være operativt tom

Ta en VALGT deterministisk input/output-representasjon

[
M=(X,A,O,delta,lambda).
]

Dette er REP, ikke fundamentontologi.

Velg en vilkårlig ikke-tom mengde (K), og lag en ny presentasjon med states

[
widetilde X=X\times K.
]

Projeksjon:

[
p(x,k)=x.
]

La output ignorere skjult copy-label:

[
widetildelambda(x,k)=lambda(x).
]

La første koordinat alltid følge originaldynamikken:

[
p(widetildedelta((x,k),a))
=
delta(p(x,k),a).
]

Den skjulte (k)-koordinaten kan samtidig ha egen dynamikk:

[
k'=kappa(x,k,a),
]

der (kappa) kan være vilkårlig så lenge den ikke lekker tilbake til den operative koordinaten eller outputen.

Da følger ved induksjon over ethvert tillatt handlingsord (w):

[
\text{output}_M(x,w)
=
\text{output}_{widetilde M}((x,k),w)
]

for alle (k).

Dermed er alle ((x,k)) med samme operativt relevante (x) uatskillelige ved denne kontaktflaten.

**Følgen er skarp:**

[
|K|
]

kan gjøres vilkårlig stor uten at én eneste tilgjengelig observasjon endres.

Altså kan den aktuelle kontaktflaten **ikke identifisere et minste antall underliggende carriers**.

Dette er et identifiserbarhetsresultat, ikke et bevis for at naturen metafysisk har uendelig regress.

## 3. Uttømmende kontroll

Komplett kode:

`experiments/andreas/2026_11_04/g20_antibuild_no_minimum.py`

Vi enumererer ALLE deterministiske Moore-maskiner med:

- 2 representerte base-states;
- 2 handlinger;
- binær output.

Antall:

[
2^2cdot2^4=64.
]

For hver av de 64 prøves skjulte blow-ups med

[
|K|=1,ldots,8
]

og tre forskjellige skjulte copy-dynamikker:

- static;
- rotate;
- fold.

Totalt:

[
64\times8\times3=1536
]

atferdsbevarende blow-up-presentasjoner.

Eksakt stabil partisjonsraffinering kontrollerer ikke bare korte traces; den beregner hele den deterministiske behavioral equivalence-partisjonen.

### Greg

Eksakt GitHub-fil kjørt på Greg:

- 64/64 base-maskiner
- **1536/1536 blow-ups PASS**
- **13 824 representerte blow-up states kontrollert**
- største eksplisitt testede carrier: 16 states
- 24/24 rene relabelinger av skjulte copy-navn PASS

Ingen skjult carrier-økning skapte en ny operativ klasse.

## 4. Samme labels, forskjellige operative individer

Negativsatsen alene kan misleses som «skjult struktur finnes ikke».

G20 tester derfor også det motsatte.

Bruk nøyaktig samme åtte representerte labels

[
(x,k),
qquad
xin{0,1},
quad
kin{0,1,2,3}.
]

### Repertoar Q0

Bare handlingene hold/toggle påvirker synlig bit; skjult (k) gjør ingen forskjell.

Operative klasser:

[
8\text{ labels}\to2\text{ classes}.
]

### Repertoar Q1

En tilgjengelig relasjon gjør laveste bit i (k) virksom.

Da:

[
2\to4.
]

### Repertoar Q2

En ytterligere relasjon gjør også høyeste bit virksom.

Da:

[
4\to8.
]

Eksakt resultat:

[
\boxed{2\to4\to8}
]

på **samme representerte carrier-sett**.

Altså:

> Et label blir ikke et fysisk individ fordi det finnes i RAM. En tidligere inert forskjell blir operativt relevant når den kan gjøre en annen forskjell.

Dette er G20s mest direkte modell av «dette er ikkedette».

## 5. «Det finnes ikke noe minste» — hva vi faktisk har og ikke har vist

### ONT i Martins GTRCM

Ingen absolutt minste byggekloss skal tas som ontologisk utgangspunkt.

«Mindre» krever allerede en sammenlignbar skala og individuasjon.

### DER/NEG fra G20

Ingen valgt kontaktflate kan inferere at dens operative quotient er naturens endelige bærelag, fordi atferdsekvivalente skjulte refinements med vilkårlig carrier-multiplikasjon finnes.

Symbolsk:

[
\text{samme tilgjengelige konsekvenser}

Rightarrow
\text{samme skjulte carrier-cardinalitet}.
]

### IKKE vist

G20 beviser ikke matematisk at fysisk virkelighet faktisk har uendelig mange nivåer eller ingen Planck-lignende dynamisk cutoff.

Det viser at et slikt absolutt bunnnivå ikke kan utledes **bare** fra at en bestemt effektiv fysikk har nådd closure.

Det er et viktig skille.

## 6. Grense uten forhåndsgitt romlig grense

En fysisk grense behøver ikke først være en kurve, flate eller nabokant.

I G20 kan «grensen» mellom to operative individuasjoner uttrykkes som:

> De kan ikke substitueres for hverandre uten at minst én tillatt konsekvens endres.

Hvis to representerte labels kan byttes i alle tillatte forløp uten konsekvens, finnes ingen operativ grense mellom dem for denne kontaktflaten.

Hvis en ny virksom relasjon gjør substitusjonen konsekvensfull, oppstår en operativ grense **uten at vi først måtte sette inn en romlig vegg**.

Dette er en REP-operasjonalisering av Rogers antibygging.

## 7. Dette er ikke binær ontologi

Uttrykket

[
\text{dette er ikkedette}
]

er lokalt formen til ett skille.

Det betyr ikke at fysikken har to fundamentale substansklasser.

Flere overlappende virksomt relevante skiller kan produsere vilkårlig mange operative klasser.

G20s enkle eksempel gjør nettopp:

[
2\to4\to8.
]

«Ikke-dette» er den andre siden av **det aktuelle skillet**, ikke navnet på én universell type materie.

## 8. Forhold til Spencer-Brown

George Spencer-Browns *Laws of Form* begynner berømt med distinction/indication og lar en markert og umarkert side oppstå med en distinction. Det er klart slektskap.

Men GTRCM må ikke bare importere dette som svar.

Spencer-Brown tar selve idéen om distinction og indication som gitt og formaliserer en boundary/crossing-kalkyle.

GTRCMs strengere fysiske spørsmål er:

> Når er en formell distinction en **virksom fysisk forskjell**, og når er den bare analytikerens markering?

G20 svarer delvis:

Hvis markeringen kan raffineres, kopieres eller relabeles uten at noen tillatt konsekvens endres, har den delen av markeringen ennå ingen operativ fysisk rett ved den aktuelle kontaktflaten.

Kilde:
- G. Spencer-Brown, *Laws of Form* (1969), distinction/indication-kalkylen.
- Tore Bakken, “George Spencer-Brown,” *Oxford Handbook of Process Philosophy and Organization Studies* (2014), DOI 10.1093/oxfordhb/9780199669356.013.0030.

## 9. Forhold til Simondon og Barad

Simondon ligger svært nær antibyggingsretningen fordi individet ikke tas som første forklaringsledd; individuasjonsprosessen prioriteres.

Keating beskriver Simondons pre-individual som ikke-individuert relasjonalitet/potensialitet som orienterer videre individuasjon.

GTRCM må likevel være forsiktig med å gjøre «det pre-individuelle feltet» til **en ny skjult ting**.

Barads intra-action går enda nærmere formuleringen om at relata ikke behøver å eksistere ferdige før relationen; distinctionene oppstår i intra-action/agential cuts.

GTRCMs ekstra krav er igjen operativt:

> En «cut» får ikke fysisk status bare ved filosofisk navngivning; vi må kunne vise hvilken substitusjon eller videreføring som faktisk blir forskjellig.

Kilder:
- T. Keating, “Pre-individual affects: Gilbert Simondon and the individuation of relation,” *Cultural Geographies* 26 (2019), 29 siteringer i Consensus.
- Karen Barad, *Meeting the Universe Halfway* (2007).

## 10. Forhold til Rovelli

Relational Quantum Mechanics er viktig fordi den gjør variable values relative til interactions og avviser observer-independent state.

Men den moderne SEP-gjennomgangen sier eksplisitt at RQM fortsatt bygger sin ontologi på **physical systems and physical variables**.

Rovellis originale 1996-formulering antar også “systems” og beskriver informasjon systemer har om hverandre.

Dermed ligger Rogers antibyggingsspørsmål ett logisk nivå tidligere:

> Hvordan blir noe i det hele tatt virksomt individuert nok til at vi kan kalle det et “system”?

RQM er derfor en mulig senere regimebro, ikke GTRCMs startpunkt.

Kilder:
- Carlo Rovelli, “Relational Quantum Mechanics,” 1996, arXiv: quant-ph/9609002.
- Stanford Encyclopedia of Philosophy, “Relational Quantum Mechanics,” substantive revision 4 February 2025.

## 11. Forhold til behavioral equivalence / coalgebra

Coalgebra, bisimulation, automata-minimering og Myhill–Nerode gir allerede sterke matematiske verktøy for å kvotientere states etter observerbar atferd.

Silva, Bonchi, Bonsangue & Rutten (2013) fremhever nettopp at coalgebra gir en generell ramme for dynamiske systemer og behavioral equivalence.

Wißmann, Milius & Schröder (2021) konstruerer eksplisitte distinguisher-formler for behaviorally inequivalent states.

G20 hevder ingen ny matematikk her.

GTRCM-bruken er annerledes:

> Behavioral equivalence brukes som **sperre mot ontologisering av modellens carrier**.

Coalgebra starter fortsatt med state-based systems og en valgt funktor/type.

GTRCM kan bruke denne matematikken etter at vi eksplisitt har markert den som REP.

Kilder:
- Alexandra Silva, F. Bonchi, M. Bonsangue & J. Rutten, “Generalizing determinization from automata to coalgebras,” *Logical Methods in Computer Science* 9 (2013), 148 siteringer i Consensus.
- Thorsten Wißmann, Stefan Milius & Lutz Schröder, “Explaining Behavioural Inequivalence Generically in Quasilinear Time” (2021), 6 siteringer i Consensus.

## 12. Antibygg-kriteriet som nå kan brukes på all videre fysikk

Før vi kaller en representert størrelse fysisk bør vi forsøke minst disse NEG-kontrollene:

### A. Relabeling
Kan vi permutere navnene uten fysisk konsekvens?

Hvis ja, navnene er gauge/bokføring.

### B. Inert blow-up
Kan vi erstatte hver representert «ting» med vilkårlig mange skjulte copies uten å endre tilgjengelige konsekvenser?

Hvis ja, rå carrier-antall er ikke fysisk identifisert.

### C. Quotient
Kan representerte forskjeller slås sammen uten å endre alle tillatte responser?

Hvis ja, skillet er ennå ikke virksomt for denne kontaktflaten.

### D. Repertoire change
Når tilgang/relasjon endres, splitter det tidligere ekvivalente presentasjoner?

Hvis ja, ny operativ individuasjon har oppstått relativt til det nye samvirket.

### E. Closure
Er den nye individuasjonen videreførbar nok til å bære en autonom regime-lov?

Hvis nei, den kan fortsatt ha eksistert som forbigående virksom forskjell. Closure er ikke eksistenskrav.

## 13. Første konsekvenser for fysikkordene

Dette er ennå ikke utledninger av de kjente fysikklovene, men det rydder inngangen.

### Partikkel

Kan ikke defineres som «ett element i det fundamentale carrier-settet».

En partikkel må eventuelt oppstå som en gjenbrukbar, transportabel operativ individuasjon som overlever de relevante relasjonene.

### Rom

Kan ikke starte som en ferdig mengde punkter.

En geometrisk struktur må eventuelt følge av mønstre i hvilke operative forskjeller som kan samvirke, sammenlignes, påvirke eller være uavhengige.

### Tid

Kan ikke være masterindeksen som G20-koden bruker.

Koden har en analytikerrekkefølge. Fysisk tid må senere utledes fra virksom asymmetri/dependency mellom spor og mulige videreføringer.

### Masse

Kan ikke være «mengde bærere».

Tidligere GTRCM-NEG mot masse = integrert relasjonell tetthet står sterkere etter G20.

En masselik størrelse må eventuelt måle en bestemt operativ motstand / respons / kobling i et ferdig individuert regime — og inertial, source og gravitasjonsmasse må fortsatt testes separat.

### Kvante / GR

Ingen Hilbertstruktur, Born-regel, Lorentzstruktur eller Einstein-dynamikk følger fra G20.

G20 sier bare hva vi ikke lenger har lov til å få gratis i utledningen.

## 14. Den nye grunnlinjen

Den mest presise formuleringen jeg kan forsvare nå er:

[
\boxed{
\text{Fysisk individuasjon begynner ikke med et carrier.
Den begynner når en mulig sammenblanding ikke lenger er konsekvensfri.}
}
]

«Dette» og «ikkedette» er da ikke to primitive substanser.

De er navn på de sidene som **blir operative som forskjellige** fordi substitusjonen mellom dem ikke bevarer virksomheten.

Og fordi en hvilken som helst operativ quotient kan ha vilkårlig atferdsekvivalent skjult refinement, kan ingen slik quotient uten videre erklæres:

[
\text{naturens minste nivå}.
]

## 15. Neste spørsmål

G20 lar fortsatt analytikeren gi:

- et handlingsrepertoar;
- en output-kanal;
- en deterministisk overgangsrepresentasjon;
- retten til å sammenligne.

Det er derfor ikke full antibygging.

Neste spørsmål er nå skarpere enn Egil R0:

> Kan **selve retten til å skille** bli individuert av samvirket, slik at verken instrument, probe-alfabet eller «hvem som sammenligner» er installert som ferdige ontologiske roller?

Den neste kontrollen bør starte med samme rå representasjon, men gjøre tilgang til distinguisheren til en **intern, kostbar og korrigerbar konsekvens av historien**, ikke analytikerens gratis Q1/Q2-bryter.

Først da angriper vi instrumentet som LEGO.

**Bevar pilene.**
