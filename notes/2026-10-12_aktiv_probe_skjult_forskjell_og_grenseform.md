# Aktiv probe, skjult forskjell og grensens form

**Dato:** 12. oktober 2026.
**Opphav:** Ny analyse i samtale med Martin, med tidligere arbeid fra Tiril, Teresa og Eira som bakgrunn.
**Status:** REP (modell), DER (betinget matematikk), DEM (Python-reproduksjon), NEG (tidligere tallfeil og utilstrekkelige læringsslutninger). Ikke GEN for GTRCM, subjekt eller fysisk kropp.

## 1. Korrigering av forrige notat

I forrige notat på denne grenen rapporterte jeg følsomhetstallene 0,6005 og 0,6256. De kan **ikke reproduseres fra den oppgitte protokollen**.

Med initialtilstand [0.22,-0.11,0.39,-0.31], g=0.27, 50 felles autonome steg, én oppdatering med sensorimpuls [0.25,0,0,0] bare hos B, og deretter 2000 felles autonome steg, er korrekt lokal inputfølsomhet (1 - x[0]^2) henholdsvis:

- A: 0.749111570211245.
- B: 0.8073594941500061.

Antisymmetriske radier: 0.6744791320968331 og 0.6695382635446224. Faseforskjell: -0.1220913198635474 rad.

Tidligere uriktige tall står bevart i originalnotatet, nå med et eksplisitt korrigendum, i stedet for å være stilletiende overskrevet. At ulik følsomhet ses ved samme klokketikk, er ikke bevis for læring: fase og attraktorplassering er nærliggende forklaringer.

## 2. En eksakt passiv-ekvivalens som aktiv probe bryter

Velg et *representert* dynamisk system:

\[
x_{n+1}=\tanh(2x_n+u_n),\quad y_n=x_n^2.
\]

To forløp starter med x_0=+0.01 og x_0=-0.01. Når u_n=0 er dynamikken odde og observasjonen jevn:

\[
f(-x,0)=-f(x,0),\quad (-x)^2=x^2.
\]

Dermed er y_n lik i begge forløp for ALLE n hvis de forblir upåvirket. Ubegrenset *passiv* observasjon av denne y kan ikke skille dem.

Etter 80 inputfrie steg er x omtrent ±0.9575040240772688 og y omtrent 0.9168139561241628. De ikke-null faste punktene ±a er lokale attraktorer fordi den lokale absolutte deriverten er 2(1-a²)=0.16637208775, mindre enn 1.

Gi så begge samme aktive input u=0.2. Da er neste observerte verdi:

- Historie +: tanh(2a+0.2)^2 = 0.943449221776...
- Historie -: tanh(-2a+0.2)^2 = 0.878454646264...
- Forskjell: omtrent 0.064994575512.

Her må *prøvetypen* utvides, ikke bare den passive observasjonshorisonten. Dette er en matematisk illustrasjon av distinksjonen mellom en utilgjengelig og en tilgjengelig operativ forskjell. Vi har ikke generert de første forskjellene: x, u, y, diskret tid, x²-observasjon og attraktordynamikk er allerede innsatte REP.

## 3. En viktig justering av læringstestens kontroll

For fullstendig deterministisk Markov-modell X_{n+1}=F(X_n,U_n) er følgende trivielt sant ved induksjon:

\[
X_n^A=X_n^B,\quad U_m^A=U_m^B\text{ for alle }m\ge n
\implies X_m^A=X_m^B\text{ for alle }m\ge n.
\]

Å kreve helt identisk *full operativ tilstand* og deretter lete etter en historisk kausal forskjell er en selvmotsigende kontroll innen denne klassen modeller: en bevart virkning fra fortiden må være uttrykt i den nåværende operative tilstanden.

Bedre kontroll: match observerbare projeksjoner O(X_n^A)=O(X_n^B), bevar mulig skjulte interne asymmetrier, og bruk samme nye aktive probe. Men forskjell etter probe er fortsatt ikke automatisk læring; bistabilitet, fase, manglende innsyn og vanlig tilstandsavhengighet er moteksempler.

## 4. CORE/SKIN, P9 og nødvendig grense

Denne 1D-modellen har persistente ulike attraktorer, historieavhengig respons og ekstern påvirkbarhet uten en separat programmert SKIN-klasse. Dermed er en separat *kode- eller maskinvaremodul* for SKIN ikke utledet som nødvendig fra disse egenskapene.

Men input-kanalen u er allerede en representert kobling mellom indre dynamikk og omverden. Derfor tilbakeviser dette IKKE muligheten for en mer generell nødvendig relasjonell grensefunksjon. P9 står åpent. GTRCM må heller ikke gjøre en representert x til en ontologisk ting før relasjonering.

## 5. Minimal reproduksjon

~~~python
from math import tanh

def f(x, u=0):
    return tanh(2*x + u)

a, b = 0.01, -0.01
for _ in range(80):
    a, b = f(a), f(b)

print(a, b, a*a, b*b)
for u in (0, 0.05, 0.1, 0.2, 0.5):
    print(u, f(a, u)**2, f(b, u)**2)
~~~

Reprodusert 12. oktober 2026. Åpne spørsmål: Hvordan kan en faktisk videreføring generere nye virksomme prober framfor at forskeren på forhånd velger dem? Hva skiller varig, historieforårsaket endring i operativ relevans fra fase/hysterese? Hvordan kan en operativ grense differensieres uten å legge inn ferdige ting?

**Bevar pilene:** Eiras/Teresas probe- og kildekritikk -> Tirils CORE/SKIN -> tidligere notat med feil -> etterprøvd korreksjon -> ny aktiv-probe-distinksjon.
