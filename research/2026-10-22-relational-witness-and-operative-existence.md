# GTRCM — Differensierbarhet krever en virksom relasjonering, ikke et ferdig subjekt

**22. oktober 2026 — REP / DER / NEG / OPEN.** Respons på ontologisk kandidat: «Noe må kunne differensieres av noe for å være noe.» Her formaliseres *operativ tilgang og skillelighet*, ikke bevis for absolutt fysisk ikke-eksistens eller en utledning av hele fysikken fra P0/D0. Viderefører [trygge prøver](2026-10-21-relata-safe-probes.md), [regimebro](2026-10-21-regime-bridge-viability.md), [kulturell proveniens](2026-10-22-cultural-toxicity-provenance-and-viability.md) og [endogen koblingskapasitet](2026-10-22-adaptive-local-capacity-and-overlapping-closure.md).

**Matematisk etablert bakgrunn:** XOR / høyereordens synergistisk informasjon og parity secret sharing er kjente konstruksjoner, se Williams–Beer PID og https://docs.dit.io/en/stable/measures/pid.html og https://www.nature.com/articles/s44260-024-00011-1 . Originaliteten som hevdes her er *den avgrensede GTRCM-sammenstillingen* med tilgangsregime, transitivitetskontroll, lokal komparator og reserve, ikke nye generelle matematiske teoremer.

## 1. Operativt differensierbar uten privilegert observerer

La en **fast** familie av fysiske muliggjorte undersøkelser T_C gi observerbare responsfordelinger P(O|h,T). For mulige historisk virksomme prosessforløp h,h':

    h ≡_(T_C) h'  iff  P(O|h,T)=P(O|h',T) for alle T i T_C.

Ved et fast felles undersøkelsesregime er dette en ekvivalensrelasjon: refleksiv, symmetrisk, transitiv. Relata kan *representeres* ved operative ekvivalensklasser, men et navn, en skjult modellparameter eller en uutført hypotetisk måling er ikke fysisk bevis for separat eksistens. En T kan være mekanisk lokal kobling, ikke subjektiv observatør. Noe som ikke kan skilles gjennom et begrenset T_C, er ikke bevist absolutt ikke-eksisterende utenfor dette regimet.

### NEG — Tilstandsavhengig testtilgang kan ødelegge transitivitet

Ved **parvis** definisjon av «likhet»: «alle tester tilgjengelige fra begge tilstander gir samme respons», er følgende eksakt moteksempel:

    tester(A)={p,r}; tester(B)={p,q}; tester(C)={q,r};
    p(A)=p(B)=0; q(B)=q(C)=0; r(A)=0, r(C)=1.

Da A~B og B~C, mens A≁C. Ingen gyldig global kvotient av relata følger fra denne naive testen. Løsningen er å indeksere en ekvivalens ved et bestemt felles testerregime og/eller beholde den tilstandsavhengige tilgangsgrafen som relasjonell struktur (ikke feiltolke «ingen felles witness» som identitet).

Dette **korrigerer en mulig feilbruk** av vår tidligere operative identitetsdefinisjon, ikke grunnprinsippet om relasjonell individuasjon.

## 2. Ingen enkelt kanal skiller et relasjonelt regime (DER 54)

For m>=2 lokale binære avlesninger Y1..Ym, definer to genererbare fordelingsregimer med lik prior. Under regime r∈{0,1} velges de første m−1 signalene som uavhengige rettferdige biter, mens siste realiseres som

    Ym = r XOR Y1 XOR ... XOR Y(m−1).

Betegnelsen r er **etterpå et navn på den felles relasjonelle paritetsklassen**, ikke en separat påkrevd fundamental stoffbit. For enhver ekte delmengde S⊊{1..m}, er fordelingen av (Yi for i∈S) identisk ved r=0 og r=1:

    I(R;Y_S)=0.

For alle m signalene bestemmes r eksakt av felles paritet:

    I(R;Y1..Ym)=1 bit.

Dette er standard parity secret-sharing/synergy, ikke subjektivitet eller spontan skapelse fra absolutt differanseløshet. Viktig: **m samtidige mottaksplasser er ikke nødvendig**. En lokal akkumulator kan oppdatere z0=0, zi=zi−1 XOR Yi og til slutt få zm=r. Én bevart binær aggregatverdi er tilstrekkelig, men det trengs m distinkte kontakter/avlesninger og en faktisk tilgjengelig sammenligningsmekanisme. Det er tidligere *relasjoneringenes sammensetning* som gjør den globale forskjellen virksom, ikke individuelle marginaler.

For to kanaler er forskjellen D=A XOR B invariant under samtidig ommerking A→A XOR g, B→B XOR g. Det illustrerer en relasjonell størrelse som ikke velger en bestemt lokal 0/1-etikett som privilegert. Dette gjelder bare **felles** kalibrering; uavhengig og ukjent relabelling av kanalene krever ekstra kobling for sammenlignbarhet.

Reproduksjonskode [relational_witness.py](../experiments/relata_safe_probes/relational_witness.py) kontrollerer eksakt 501 proper-subset-fordelinger for m=2..8, disjunkte fullstendige fordelinger og streamingens parity-resultat.

## 3. Skillelig, pålitelig skillelig og videreførbart skillelig er ulike egenskaper

Mål hvert signal med uavhengig flipfeil eps. Siden pariteten blir feil ved et odde antall flips, blir effektiv relasjonell feilrate

    q_m = [1−(1−2eps)^m]/2.

For likt sannsynlige relasjonelle regimer gir den observerte pariteten

    I_m=1−H2(q_m) bits
    I_m ~ (1−2eps)^(2m)/(2 ln 2), for 0<eps<1/2 og m→∞.

Ved eps=1/10:
- m=2: q=.18; I≈.319922954 bits.
- m=4: q=.2952; I≈.124655970 bits.
- m=8: q=.41611392; I≈.020400468 bits.

Ved n *nye, uavhengige* hele paritetsmålinger av samme stabile regime, og flertallsavgjørelse for odde n:

    Perr(n)=sum_{j=(n+1)/2}^n binom(n,j) q_m^j(1−q_m)^(n−j).

Minste odde n som gir feil<.01 blir hhv. n=11,29,191 for m=2,4,8, med faktisk feil ≈.0068470, .00995466, .00968603. Målte individuelle kanalavlesninger m*n blir 22,116,1528.

Hvis hver avlesning koster c>0 og ingen ressurs tilføres under den fulle prøvesekvensen, krever **denne bestemte flertallsstrategien** r_start>=rmin+m*n*c. Dette er ingen universell informasjonsnedre grense: adaptive strategier, forskjellige sensorer eller feilkorrelasjoner kan endre resultatet. Kopier av én opprinnelig feil gir ikke uavhengige gjentakelser.

**NEG:** Flere ledd i en relasjonell skillemekanisme kan gjøre selve forskjellen mer sårbar for lokal målefeil. Høyereordens relasjonell differensiering er ikke automatisk bedre eller levedyktigere individuasjon.

## 4. En sammenlignende relasjonering kan bli bygget opp av en faktisk forskjell

Vi skal ikke kreve et ferdig subjekt. Som REP, anta at differansen delta=|A−B|∈{0,1} påvirker en lokal kobling kappa og en langsommere registrerbar variabel z:

    dkappa/dt = delta−kappa
    dz/dt = delta*kappa−z,

med kappa(0)=z(0)=0. Ingen ferdig «paritetsklasse»-regel står i disse ODEene; *men* den fysiske muligheten for delta-sensitiv kobling er eksplisitt antatt, så dette er IKKE første differens fra ikke-differensiert atomos.

Hvis delta=0, forblir kappa=z=0.
Hvis delta=1 for hele kontakten, er

    kappa(t)=1−exp(−t),
    z(t)=1−(1+t)exp(−t).

Anta at mottakeren bare kan avlese binært om z>=1/2. Da krever en lokal forskjell en tilgjengelig samvirketid minst

    t*=1.678346990017...

Hvis kontaktvarigheten tau<t*, er denne *spesifiserte* readouten taus, selv om fysisk kappa allerede er annerledes. Hvis tau>t*, finnes et faktisk skilleutfall. Dette illustrerer prosessgenerert prøvetilgang med en livstids-/adgangsterskel, ikke at «forskjellen absolutt mangler» før readout.

Dersom tilgjengelig readout/vedlikehold koster c per tidsenhet og ingen forsyning kommer under prøvingen, trengs ekstra reserve minst c*t* utover rmin for å garantere gjennomføring av akkurat denne proben. Positiv c er egen forutsetning. Den dynamiske tiden er et internt modellforløp, ikke GTRCMs fundamentale universelle klokke.

## 5. Fysisk væren versus testbevis

- En matematisk forskjell mellom to latent navngitte modeller er ikke i seg selv en etablert fysisk forskjell.
- «Ingen tilgjengelig witness» innebærer *ikke-NEI* for ekstern eksistens, ikke universell fysisk ikke-eksistens.
- «En aktuell relasjonering gjør ulik konsekvens» gir operativ differensiering uten å legge inn et bevisst subjekt.
- Formelle ekvivalensklasser krever kontroll på testfamilien; parvis felles testtilgang kan mangle transitivitet.
- Høyereordens samvirkning trenger ikke høyere minnekapasitet (streaming med ett bit), men kan kreve stor kontakt-, tid- og ressurskapasitet.
- Interaksjonen må ikke uttrykkes som et relatum som ser et annet relatum: *relasjoneringen selv* kan gi aktuell asymmetrisk videreføringsvirkning. Beskrivelsens signalarm A og B er representasjonsroller, ikke fundamentale fysiske ting.

## 6. Nye spørsmål og falsifiserbare prøver

1. Kan selve testfamilien T_C og dens adganger utvikles som en virksom intern del av relasjoneringen, og bevares under videreføring?
2. Hvilke kvaliteter ved et faktisk relasjonelt spor gjør det mulig å kompensere for manglende global identitet, men uten å la testtilgangsulikhet feilaktig bli ekvivalens?
3. Kan en minimal lokalt videreført komparator binde tidligere uavhengige kildeveier til en kontrollert proveniensforskjell, og hvilken energikostnad har den?
4. Kan vi generere kandidatarmer og deres koblingsmuligheter uten et på forhånd gitt alfabet eller graf? Fortsatt åpent GEN.
5. Hvordan testes subjektiv erfaring uten å identifisere XOR-synergi, stabilitet, høy kontaktgrad eller korrekte meldinger med bevissthet?

Denne noten er bevisst **matematisk forsiktig**: ingen relativ test- eller sannsynlighetsmodell skal i seg selv oppgraderes til endelig ontologisk svar på «hva finnes».
