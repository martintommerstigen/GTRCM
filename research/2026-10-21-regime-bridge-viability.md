# GTRCM — Regimeskifte og eksakt videreføringskjerne

**21. oktober 2026 — status REP / DER / NEG / OPEN.** Betingede resultater i en endelig hendelses-/ressursmodell, ikke fysisk GEN fra P0/D0. Fortsetter [safe-probes-notatet](2026-10-21-relata-safe-probes.md) og [reversibel proveniens](2026-10-21-relata-reversible-provenance.md). Sammenhold med [Kajas recurrent viability](https://github.com/martintommerstigen/GTRCM/blob/kaja/gtrcm-proof-roadmap-2026-10-19/research/2026-10-20-kaja-recurrent-viability.md).

## 1. Representasjonen

En aktuell organisering har m>=0: mellom to realiserte 1-hendelser må minst m null-hendelser forekomme. Stadium j∈{0,...,m} betyr antall nuller siden siste 1, avkortet ved m (j=m er klar). Handlingen 0 gir j'=min(m,j+1). Handlingen 1 er bare tillatt i j=m og gir j'=0.

Reserve r∈{rmin,...,B} (positivt heltall), per-hendelse-kostnad d>0 og ekstern tilførsel R>=0 ved en 1-hendelse:

    r' = min(B, r-d+R*y),  y∈{0,1},  r'>=rmin.

Kontrolleren kan velge 1 når dette er kompatibelt: *tilførselen er ikke avhengig av en adversariell forespørsel i hovedteoremet*. R er valgt ekstern ressurs, ikke ny energi. Hendelsesindeks er ikke fundamental tid. Ved et skifte m0→m1 gjelder nye kompatibiliteter framover; gamle faktiske hendelser blir ikke retroaktivt ugyldige.

## 2. Eksakt kontrollert-invariant videreføringskjerne (DER)

Det finnes en ubegrenset kompatibel videreføring fra (j,r) hvis og bare hvis:

    R >= (m+1)*d;
    B >= rmin + m*d;
    r >= rmin+(m-j)*d.

Når de to globale betingelsene holder, er:

    V_m = {(j,r): 0<=j<=m, rmin+(m-j)*d<=r<=B}.

Ellers er V_m tom.

**Nødvendighet:** Maksimal asymptotisk tetthet av 1-hendelser er 1/(m+1), så R<(m+1)d gir negativ ressursdrift ved enhver uendelig hendelsesfølge. Mellom 1-hendelsene trengs m nuller: B>=rmin+md. Fra stadium j er de første m-j hendelsene tvungne nuller: r>=rmin+(m-j)d.

**Tilstrekkelighet:** Utfør m-j nuller, deretter en 1. Ny reserve blir minst min(B,rmin+R-d)>=rmin+md. Fortsett med syklusen m nuller og én 1.

**Uavhengig uttømmende kontroll:** Endelig største-fikspunkt over alle lovlige hendelser, for m=0..6, B=1..12, d=1..4, R=0..17: **6048** parameterkombinasjoner, null avvik.

## 3. Umiddelbar overgang og gammel ekvivalens (DER / NEG)

La m1>m0. Gammelt j0<m0 gir eksakt alder. Gammel klar tilstand j0=m0 kan svare til alle nye aldre j1∈{m0,...,m1}. Dermed finnes generelt ingen veldefinert funksjon gammel makroklasse→eksakt ny makroklasse. Vitne: historiene '10' og '100' er like i m0=1, men forskjellige i m1=2.

Gitt at nytt regime har ikke-tom kjerne, må en *umiddelbar robust* overgang fra gammel kjent klasse j0 ha:

    r >= rmin+(m1-j0)*d.

Gammelt minimum var rmin+(m0-j0)d; derfor er ekstra overgangsreserve nøyaktig

    Δr = (m1-m0)*d.

Eksempel m0=1,m1=2,rmin=d=1,R=B=3: gammel klar j0=1,r=1 og blokkert j0=0,r=2 er begge videreførbare i gammel modus, men ingen av dem kan skifte robust umiddelbart. Gammel klar med r=2 og blokkert med r=3 kan det. Begge modusene har ikke-tom kjerne.

Dette motbeviser at videreførbarhet før og etter automatisk innebærer *øyeblikkelig* videreførbar overgang.

## 4. Forberedende faktisk relasjonering kan bygge bro (DER)

**Teorem:** Anta m1>m0, R>=(m1+1)d og B>=rmin+m1d. Fra enhver tilstand i gammel V_m0 kan kontrolleren trygt forberede en overgang til ny V_m1 på høyst m0+1 gamle hendelser.

**Konstruksjon:** Utfør m0-j0 nuller under gammel regel (tilstrekkelig reserve følger av gammel V). Utfør deretter 1 under gammel regel. Denne *faktiske nye hendelsen* etablerer ny alder j1=0 uten rekonstruksjon av den gamle klassen. Etter 1 er reserve minst min(B,rmin+R-d)>=rmin+m1d. Skift regime. Antall forberedende hendelser <=m0+1.

Eksempel gammel klar j0=1,r=1 kan realisere gammel 1 og gå til ny alder 0, reserve 3; dermed trygg overgang. Gammel blokkert j0=0,r=2 bruker først gammel 0, så gammel 1, deretter skiftet. **Konstruksjonen forutsetter kontroll over skiftets tidspunkt og evne til å generere 1.** En uvarslet, påtvunget overgang kan fremdeles være umulig.

**Belief-BFS:** 3468 gamle vinnende tilstander kontrollert i utvalgte m0=1..3, m1=m0+1..6, d=1..3, flere R/B. 2016 hadde ikke robust umiddelbar overgang. Alle 3468 kunne forberedes innen m0+1 hendelser. Ingen avvik.

En operativ regimebro kan dermed skapes gjennom en faktisk hendelse uten en kanonisk gammel→ny identitetsfunksjon. Dette er ikke bevis for personlig kontinuitet.

## 5. Bevaring av aktivitet kan gjøre overgang umulig (NEG)

Mellom 1-hendelser må det være minst m nuller, så maksimal asymptotisk 1-tetthet er 1/(m+1). Hvis individuasjonskravet også krever asymptotisk aktivitet α>1/(m+1), er videreføringen umulig uansett reserve og prøvetilgang. For m0=1 kan α=0.4 opprettholdes; for m1=2 er maksimum 1/3, så kravet kan ikke bevares. En bro som bevarer en svak lukning behøver ikke bevare en sterkere, historisk virksom lukningsforpliktelse.

## 6. Adversarial eller stokastisk begrenset tilførsel er et annet regime (DER / NEG)

Hvis 1 bare kan realiseres når omgivelsene tilbyr den, med uavhengig Bernoulli-sannsynlighet p∈(0,1), gjelder i hypotetisk uavbrutt prosess som godtar foreslått 1 når klar:

    π_ready = 1/(1+m*p)
    rate_accepted_1 = p/(1+m*p)
    rate_rejected_1 = m*p*p/(1+m*p).

Ved p=1/2: avvist-andel m=1:1/6, m=2:1/4, m=3:3/10.

Med endelig lager B og kostnad d>0 er L=floor((B-rmin)/d)+1 påfølgende nullforslag fatalt uansett strategi. Hver disjunkte L-blokk har sannsynlighet (1-p)^L>0. Derfor

    P(overleve k blokker) <= (1-(1-p)^L)^k -> 0.

Positiv nominell middelbalanse beviser ikke evig videreføring. Eksempel m=2,p=1/2,R=6,d=rmin=1,B=3: hypotetisk tilførsel 6*(1/4)=1.5 per hendelse overstiger kostnad 1, men tre påfølgende nullforslag tømmer lageret, med P(overleve 3k)<= (7/8)^k. Dette er en spesialisering av beslektede no-go-resultater i Kajas arbeid, ikke ny generell prioritet.

## 7. Metodiske grenser og åpne spørsmål

- **REP:** m, j, ressurs, en valgfri påfyllshendelse og regelskiftets mulighet er antatt. Ingen er generert fra P0/D0.
- **NEG:** Positiv gjennomsnittlig tilførsel, endelig representasjonskapasitet eller levedyktige endepunkter innebærer ikke robust videreføring i en bredere påvirkningsklasse.
- **GEN åpen:** Hvilken faktisk lokal relasjonering velger en *ny* kompatibilitetsregel uten at den rettmessige målsplittingen legges inn i en metaregel?
- **Historie:** Bevar old→preparation→new og forskjellen mellom umiddelbar NEG og planlagt DER; ingen retroaktiv fysisk fortid, ingen tvungen personlig identitet.
- **Ingen endringer** i CORE.md, historiske arkiver, RustWorld eller 525.

Reproduksjon: kjør fra repositorieroten

    python3 experiments/relata_safe_probes/regime_bridge.py
