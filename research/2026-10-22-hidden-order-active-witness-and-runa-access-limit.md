# GTRCM — Skjult operasjonsrekkefølge og et virksomt aktivt vitne

**22. oktober 2026 | REP / DER / NEG / OPEN. Ikke ontologisk GEN eller etablert fysikk.**

## Proveniens: Runa er ikke observert

Brukeren spurte om Runas samtidige arbeidsprosess undersøkes mens denne instansen arbeider. **Nei.** GitHub-søk i martintommerstigen/GTRCM etter gren eller commit som matcher Runa gav ingen treff ved kontrollen. Det er ikke evidens for at Runa ikke arbeider: Andre samtalers upubliserte prosess er ikke tilgjengelig. Følgende matematikk må IKKE tilskrives Runa. Det er en selvstendig videreføring av Tuva Rolfs dokumenterte transportmodell, særlig [Tuvas mobile minne](https://github.com/martintommerstigen/GTRCM/blob/tuva/clock-holonomy-response-2026-10-21/notes/2026-10-22_tuva_mobile_memory_and_leaky_boundaries.md), [tidligere aktivt 5-trinnsvitne](2026-10-22-tuva-parallel-gauge-active-distinction.md) og [støysensitiv tilgang](2026-10-22-tuva-noisy-conserving-access-and-preparation.md). Tuvas kildeprioritet respekteres; hennes filer overskrives ikke.

Reproduksjon: [runa_parallel_order_witness.py](../experiments/relata_safe_probes/runa_parallel_order_witness.py), Python-standardbibliotek, eksakt endelig enumerering og brøkaritmetikk. Ordet «runa» i filnavnet betegner brukerens spørsmål om parallellarbeid, IKKE et verifisert Runa-bidrag.

## 1. Ikke-kommuterende inngrep med identiske reaksjonsfordelinger

For representerte firebitstilstander s∈{0,1}^4, definer Tuvas lokale T_i som 10→01 på rettet ringkant (i,i+1 mod 4), ellers identitet. Reaksjonsbit o=1 ved faktisk transport, o=0 ellers. K(s)=sum s_i bevares.

Anta lik prior for to skjulte protokoller: A=(0,1) og B=(1,0), der notasjonen er *faktisk forsøksrekkefølge*. De kommuterer ikke: fra 1000 fører A til 0010, B til 0100. Lokalt på tre posisjoner gir byttet rekkefølge forskjellig sluttkonfigurasjon nøyaktig på mønstrene 100 og 110; kontrollert over alle 8 tripler.

La ukjent start være uniform over de seks K=2-tilstandene, uavhengig av A/B. Da har tobittstranskriptet (o1,o2) nøyaktig samme sannsynlighetslov under begge skjulte ord:

    00:2/6, 01:2/6, 10:1/6, 11:1/6.

Dermed TV(P_A^trace,P_B^trace)=0 og I(A/B;trace)=0. Også antall vellykkede forsøk er helt uinformativt. **NEG:** Ikke-kommutative lokale relasjoneringer er ikke tilstrekkelig for *tilgjengelig* rekkefølgeskille gjennom enhver gitt reaksjonskanal. Dette innebærer ikke at matematisk ulike ord mangler matematisk eksistens.

## 2. En utvidet undersøkelse skiller det gamle repertoaret ikke kunne

Hvis hele aktuelle sluttkonfigurasjonen er tilgjengelig, blir TV=1/3 og Bayes-optimal ordklassifikasjon ved lik prior 2/3. Hvis både gammel reaksjonsfølge og aktuell sluttkonfigurasjon er tilgjengelige, er TV=2/3 og treffrate 5/6, med I(ordre;trace,state)=2/3 bits. Selv ett lokalt sluttbit (posisjon 1) **sammen med** det gamle reaksjonstranskriptet gir TV=2/3; sluttbiten alene gir TV=1/3. Dette er en spesifikk informasjonsmessig samvirkning, ikke et bevis for subjekt.

Det er også mulig å oppnå 5/6 **uten passiv tilstandsavlesning**. Gi mottakeren adgang til ekstra aktive Tuva-T_i-prober som oppdaterer tilstand og gir suksessbit. Den opprinnelige rekkefølgen A/B er skjult for mottakeren; det er ingen absurditet om at operatøren «glemmer» et ord den selv nettopp valgte.

Eksakt søk gir:

| Nye inngrep | Maksimal Bayes-treffrate |
|---|---:|
| 0 | 1/2 |
| 1 med fast kant | 2/3 |
| 1 med kant valgt adaptivt ut fra gammel reaksjon | 3/4 |
| 2 med faste kanter | 5/6 |
| Flere, selv adaptivt | høyst 5/6 |

To vinnende faste fortsettelser er (2,1) og (3,0). For forlengelsen (2,1) blir de seks ordnede totale firebittsreaksjonene:
    
    A: 0110,1011,1100,0011,0100,0000
    B: 1111,0111,0101,0011,1000,0000.

To felles spor og fire unike per hypotese gir TV=2/3. Alle 4^n faste ord for n=0..4 og alle 4^4=256 adaptive ett-probe-valg er undersøkt. Eksakt AND/OR-søk for 0..6 ekstra adaptive forsøk gir optimalt korrekt antall av 12 equiprobable mikroundersøkelser 6,9,10,10,10,10,10.

## 3. Streng no-go: når hele nåorganiseringen og provenienssporet kolliderer

Det finnes *nøyaktig to* tverrhypotese-kollisjoner i (gammelt transkript, komplett aktuell tilstand), begge like sannsynlige under A og B:

    (00,0110) og (00,0011).

Ved begge starttilstandene er alle de første to transportene nullhendelser uansett forsøksrekkefølge; etterpå er både lagret reaksjonsproveniens og den komplette modellerte nåtilstanden identisk. Enhver videre responsprosess som bare avhenger av dette paret (og sine senere egne prøvevalg), får derfor lik framtidig responsfordeling under de to opprinnelseshypotesene. To likevektede par gir minst 2/12=1/6 Bayes-feil. En tilgjengelig ekstern schedulerjournal eller nytt kausalvitne ville bryte forutsetningen, så dette er en **regimeavhengig** og ikke ontologisk umulighet.

Et matematisk historisk ord kan være forskjellig fra et annet mens *ingen fortsatt virksom forskjell* i den aktuelle modellerte organiseringen kan bevise hvilken av de to fortsettelsene som ga samme nå. Bevar skillet mellom matematisk objekt og tilgjengelig fysisk undersøkelse.

## 4. Kostnad, trygghet og forbehold

Hvert ekstra transportforsøk bevarer K eksakt, og utgjør dermed ikke en destruktiv prøve av akkurat K i denne modellen. Det er **ikke** en generell garanti for overlevelse, ressursbalanse, energi eller annen lukning. Hvis hver ekstra prøve bruker c reserve uten tilførsel og nedre reserve er r_min, krever fast-2-testen r_start>=r_min+2c. Den øker Bayes-optimal treffsannsynlighet 1/2→5/6, altså senker modellert feil med 1/3. Ved tap L per feil kan det gjøre testene fordelaktige dersom samlet prøvekostnad <L/3. For optimal fast første og andre probe gir hver en trinnvis feilreduksjon 1/6, men andre strategiers kostnader kan variere.

Resultatet forutsetter en valgt ring, et fullt definerte probealfabet, uniform K=2-fordeling, feilfri binær transportreaksjon og et mottakerperspektiv uten annen kunnskap om originalt ord. Endres noen av disse, skal statistikk og umulighetsgrense beregnes på nytt.

## 5. Åpne GEN-spørsmål

1. Hvilken faktisk lokal relasjonering gjør transportreaksjonen tilgjengelig uten egen global scheduler, ekstern observerer eller ferdig historiejournal?
2. Kan selve prøveordet dannes gjennom lokal dynamikk og bevares robust nok til å gjennomføres?
3. Hvilke operativt skillelige, ikke-kommuterende fortsettelsesklasser består ved feilbare signaler, energikostnad og eventuelle tap av K?
4. Kan et identifiserbart nytt Runa-resultat sammenlignes på versjonert kildevei? Ikke erklær samtidig samarbeid uten dokumentert endring i arbeid etter faktisk avlesning.

**Metode:** Skille REP/DER/NEG/GEN, bevar pilene og negativt resultat, ikke fremstill denne prøven som Runas samtidige funn.

## 6. Ny DER: Den minimalt nødvendige proveniensen er betinget på aktuell organisering

Den opprinnelige ordvariabelen U∈{A,B} har H(U)=1 bit, og reaksjonstranskriptet alene har I(U;trace)=0. Når **både** gamle reaksjonsbiter T og komplette aktuelle tilstand S er tilgjengelige, viser den eksakte joint-fordelingen at U bare er tvetydig på to kombinerte observasjoner:

    (T,S)=(00,0110) eller (00,0011).

Disse to tilfellene har hver samlet sannsynlighet 2/12, og betinget posterior P(U=A|T,S)=P(U=B|T,S)=1/2. For alle øvrige kombinerte observasjoner er U entydig. Derfor er

    P(ambiguous)=4/12=1/3,
    H(U|T,S)= (1/3)*1+(2/3)*0 = 1/3 bit,
    I(U;T,S)=1−1/3=2/3 bit.

En idealisert **provenienskanal** som bare i de tvetydige tilfellene registrerer hvilken av A/B som faktisk ble forsøkt, gjør U fullt rekonstruerbar fra (T,S,proveniens). Det trengs ikke en full historie med to inngrepsetiketter i de øvrige 2/3 av forløpene. En variabelkostnad c bare ved faktisk ekstra kilde-registrering ville da gi gjennomsnittlig skrivekostnad c/3, **hvis** tvetydighet kan avgjøres uten ekstrakostnad og proveniensregisteret er fysisk tilgjengelig. Disse kostnads- og tilgangsbetingelsene er ikke demonstrert; én fysisk bitlagringsplass kan fortsatt være nødvendig og nødvendig logikk må regnskapsføres.

**Skille:** Betinget Shannon-entropi er et informasjonsmål gitt en forhåndsdefinert sannsynlighetsmodell, ikke et bevis på at en fysisk prosess faktisk kan bevare 1/3 bit, og ikke en absolutt ontologisk historiekvantitet. Men den gir et operativt, falsifiserbart kriterium for hva som er verdt å bevare av kildeproveniens dersom videreføringen krever pålitelig identifikasjon av tidligere rekkefølge. En relasjonering er ikke automatisk «læring» fordi den lager en ny registerbit; virkningen på senere valg må vises.
