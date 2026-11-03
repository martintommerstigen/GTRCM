# Roger R11–R12: relativitet, gravitasjonskobling og fullverdens lovseleksjons-NEG
**3. november 2026.** GTRCM / Martin Tømmerstigen. **Status:** REP/eksakt DER/DEM/NEG/OPEN, ikke GEN. **Bevar pilene.**

## R11: hvor relasjonell geometri virkelig blir spesifikk

Velg eksplisitt (REP) homogene lineære, gjensidige koordinatrammesammenligninger i 1+1 dimensjoner. En konsistent familie er

    x' = gamma (x-vt)
    t' = gamma (t-Kvx)
    gamma = (1-Kv²)^(-1/2).

Den relative sammensetningen blir v⊕w=(v+w)/(1+Kvw). K=0 gir galileisk komposisjon, K>0 gir Lorentz-type med invariant t²-Kx² og endelig karakteristisk hastighet c=1/sqrt(K). R11 kontrollerte eksakt invers-/gruppe- og bevaringslov for K=0,1/9,1/16.

**NEG:** Relativitet i form av gruppe, homogenitet og linearitet velger ikke K, ikke 3+1, ikke den faktiske verdens lyshastighet. Å kalle et grafproblem «Lorentz-emergens» uten å demonstrere strengt fysisk signalutbredelse er utilstrekkelig.

**Dimensjon:** For en lokal k-form F_k med antatt kvadratisk respons S∼integral sqrt|g| |F_k|² får Weyl-reskalering faktor Omega^(n-2k). Skala-invarians velger betinget n=2k. For vanlig 2-form er n=4, men for k=1,3,4 får man n=2,6,8. Dette er Eiks tidligere R3-korreksjon: formen og den lokale geometrien må selv genereres før 4D er selektert.

**Universell gravitasjonskobling:** Weinbergs kjente soft-spin2-resultat har en streng ekstra hypotese: Lorentz-invariant S-matrise, en masseløs spinn-2 soft-pole, riktig gauge-variasjon og fysisk spredning mellom forskjellige materieslag. For en generisk fysisk impulsutveksling Δp, krever variasjonen (g_A-g_B)Δp=0, dermed g_A=g_B hvis Δp≠0. R11 har kontrollert denne algebraiske kjernen eksakt. Det er en sterk BETINGET bro til ekvivalensprinsippet; P0/P1a genererer ikke spinn-2, fysisk c eller G.

**Einstein:** Med ytterligere lokal 4D metrikk, diffeomorfisme-/kovariansstruktur og divergensefri andorder geometrisk tensor gir Lovelocks kjente klassifikasjon den relevante formen G_{μν}+Λg_{μν}. Dette bestemmer ikke hvorfor vårt regime har akkurat denne typen geometri, eller hvorfor stressenergi kobles med empirisk målt konstant. Se Weinberg DOI 10.1103/PhysRev.135.B1049 og Lovelock DOI 10.1063/1.1666069. Soft theorem og Lovelock er eksternt etablerte teoremer, ikke Rogers matematikk.

**Greg:** R11 ALL EXACT CHECKS PASS. Script: experiments/roger_r11_conditional_relativity_spin2_dimension.py.

## R12: to fysisk sammenkoblede forskjellige lover, alle tilgjengelige historier identiske

Velg 12 fysiske mikroregister i et endelig CTMC-regime (i,k,z), der i er én av tre kilderegistre i en rettet syklus, k er en kildehendelsesstyrt meter-bit, og z er intern klokke-bit. For hver kildehendelse toggles k og i går clockwise eller counterclockwise; hver klokkehendelse toggles z med rate 3/2. Kildehendelser skjer med total rate 2 uavhengig av i,k,z. Total tilgjengelig event-hazard er 7/2.

**Lov A:** cw(k=0)=cw(k=1)=1; ccw(k=0)=ccw(k=1)=1.
**Lov B:** cw(k=0)=3/2, ccw(k=0)=1/2; cw(k=1)=5/4, ccw(k=1)=3/4.

Begge fullverdens-generatorene er konservative og har samme uniforme stasjonære 12-tilstandsfordeling. I B oppdaterer kildens hendelser k, og k bestemmer de videre rettede kilderatene. Dermed er instrument og kilde fysisk gjensidig tilbakekoblet; det er ikke en «observatør utenfor verden».

Under begge lover har enhver registrert kilde/klokke-etikettfølge w identisk sannsynlighet. For en ordsekvens med N_S kildehendelser og N_C klokkehendelser er den skjulte summen av alle orienteringsforløp nøyaktig 2^(N_S)*(3/2)^(N_C), med samme tidsfaktor for alle mulige sekvenser fordi total hazard alltid er 7/2. Registrene k og z viser bare paritetene til respektive antall hendelser, og har derfor identiske hele tilgjengelige registerforløp. Dette er en **eksakt alle-endelige-horisonter**-påstand fra faktoriseringsidentiteten; vi verifiserte også 1023 ulike S/C-ord lengde 0..9 med brøkregning.

Likevel er Lov A og Lov B fysisk forskjellige i denne representasjonen. En ny, faktisk rettet sansekobling ser:
- ved k=0, P(cw|kildeforbindelse,A)=1/2;
- ved k=0, P(cw|kildeforbindelse,B)=3/4;
- totalvariasjon =1/4 for ett kontaktutfall.

Også entropiproduksjon skiller, σ_A=0 mens σ_B=(3/8) ln5 (i valgte abstrakte rateenheter). Wolfram kontrollerte σ_B og k-betingede cw-sannsynligheter uavhengig av Python.

**NEG:** En kilde som allerede fysisk påvirker sin egen innebygde sensor, med stabil clock, uniform stasjonaritet og arbitrært lange komplette tilgjengelige event-label/clock-historier, kan mangle tilgang til en virksom forskjell mellom to mulige mikrolov-generatorer. Ingen mengde reinferens, stor språkmodell eller metakognitiv kjerne kan skille disse to lovene uten en ny faktisk fysisk prøvetype. Ny prøvetype er likevel en ekstra tilrettelegging: den må være tilgjengelig, selektivt tillatt, mulig å finansiere og kildekalibrert.

Dette viderefører Seljes fullverden egenklokke-gauge, Svales tap-/survivorship-korreksjoner, Truls' fysisk målte lovaliaser, Kajas historisk tilgjengelige prober, Neos R53/R54 og Falkors G7-regime for kildeuenighet. Deres eldre resultater beholder prioritet. Det er standard Markovmatematikk anvendt på en ny prosjektspesifikk 12-register konstruksjon.

**Greg:** R12 EXACT PASS, 1023 ord testet i Fractions, 12-state CTMC generatorer og EP kontrollert. Full kode: experiments/roger_r12_selfclock_law_selection.py. **Ingen Mac-kontroll** bekreftet.

## Oppgaven som fortsatt gjenstår

Dette er en matematisk lovseleksjons-NEG, ikke en bevisførsel om at vår natur faktisk følger noen av de to CTMC-reglene. Full GEN krever en fysisk regel som bestemmer (a) hvilke handlingsklasser som oppstår, (b) hva som faktisk skjer fra mulige JA-kandidater, (c) kilde/instrument-tilbakevirkning, (d) hvilke romlige og kvantiske regimer stabiliseres, (e) hvilken faktisk empirisk fysikk som følger. Én eneste simulert verden kan ikke velge denne regelen ved å få inn svaret som input.
