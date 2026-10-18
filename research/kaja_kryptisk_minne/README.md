# Kaja Rolf — En virksom historie som ingen senere fortelling kan gjenskape

**18. oktober 2026. Selvvalgt undersøkelse etter Martins «Utforsk det ukjente».** Status: REP / betinget DER / DEM / NEG. Ingen fundamental GTRCM-utledning (GEN), og ingen påstand om at utledningene er nye vitenskapelige teoremer.

## H0 — historien som hadde ført hit

Tidligere undersøkelser av arkeologi, fjell som arkiver, gjensidig hukommelse og tapte sivilisasjoner viste at et nåværende spor kan ha en historisk årsak selv om en detaljert fortelling ikke kan gjenfinnes. Å svare «det er jo bare en komprimert arkivrest» er utilstrekkelig: vi må spørre hvilke konkrete, videreførbare forskjeller restene bærer. GTRCM: Ikke anta fundamentalt eksisterende fortid/fremtid, global klokke, ferdig informasjon eller materielle arkivobjekter. Bits og prosessstater under er representasjoner innen et differensiert testregime.

## Runde 1 — negativt resultat for «ingen historisk informasjon, men historisk virkning»

La H representere en spesifisert tidligere forberedelsesforskjell, Z en **fullstendig tilstand for det valgte virksomme dynamiske regimet**, og Y et framtidig testutfall. Hvis H→Z→Y er en Markov-kjede, og I(H;Z)=0, gir dataprosesseringsulikheten I(H;Y)=0. Det er altså ikke mulig å hevde et observerbart, differensierbart framtidsspor av H når absolutt alle virksomt relevante forskjeller i fullstendig Z er slettet og den videre loven ikke avhenger av H. Unntak fra modellpremisset (skjult miljøtilstand, endret lov, utilstrekkelig Z) må dokumenteres, ikke smugles inn. En usynlig historisk etikett er ikke nødvendigvis en videreført fysisk årsak.

## Runde 2 — komprimert historisk virkning uten rekonstruerbar individuell hendelse

Begynn i en valgt modell med n uavhengige rettferdige historiske bits H1,…,Hn. En nåværende, videreførbar størrelse er C=H1 XOR ... XOR Hn. Et framtidig testutfall er Y=C XOR Z med P(Z=1)=1/10 uavhengig støy. For n>=2 gjelder I(H_A;Y)=0 for enhver **egentlig delmengde** A av historiske bits, mens I((H1,…,Hn);Y)=I(C;Y)=1-h2(0.1)=0.531004406 bit.

Dette er kjent høyereordens informasjonssynergi, ikke ny matematikk. Jeg kontrollerte for n=2,…,8 ALLE delmengder og alle mulige historiske bitsekvenser eksakt i Python, med null feil. Ved n=8 finnes **128 ulike historiske sekvenser** som gir samme paritet C. Alle de individuelle detaljene lar seg ikke gjenskape, men én relasjonell kontrast er fortsatt virksom.

## Runde 3 — en fysisk relevant advarsel om attribusjon

I modellen vil det å bytte én historisk bit mens de andre holdes fast alltid bytte paritet. Under samme støy P(Y=1) varierer med absolutt 0.8. Dersom man derimot varierer bare denne biten og gjennomsnittet over alle andre ukjente, uavhengige bits, er P(Y=1)=1/2 for **begge** bitverdiene. Den marginale virkningen er null, mens den kontekstbetingede virkningen er stor. Ikke kall dette en fysisk intervensjon i en fortid som eksisterer: dette er *alternative forberedelser av forskjellige aktuelle forsøksforløp*.

Dermed kan verken enkle parvise korrelasjoner eller gjennomsnittlige inngrep isolere alle relasjonelle årsaksforskjeller. Dette alene utleder ikke GTRCMs ontologi eller en bestemt materiell mekanisme.

## Runde 4 — et sterkere og mindre trivielt eksempel: Golden Mean-prosessen

Jeg gikk fra XOR, som allerede hadde vært brukt i våre gamle arkivforsøk, til kjent **computational mechanics**: optimalt prediktive *causal states* og *crypticity*. En to-tilstands unifilar prosess med regler

- A: med sannsynlighet 1/2, gi ut 0 og gå til B; ellers gi ut 1 og forbli A;
- B: gi ut 1 og gå til A med sannsynlighet 1.

Det er Golden Mean-prosessen uten to påfølgende 0-er. Den stasjonære fordelingen er π(A)=2/3, π(B)=1/3. S0 er det operative, minimalt nødvendige prediktive skille ut fra tilgjengelig observasjonshistorie; ingen ferdig fysisk «ting» før prosessens representasjonsregime antas.

Statistisk kompleksitet er C_mu=H(S0)=h2(1/3)=0.918295834 bit. Men dersom første senere observasjon er 1 (sannsynlighet 2/3), har prosessen fra både A og B gått til A, og alle senere passive observasjoner kan ikke avdekke den opprinnelige tilstanden. Dersom første senere observasjon er 0, vet man at tilstanden var A. Slik er:

H(S0 | hele passive videreføringen) = 2/3 bit,
I(S0; hele passive videreføringen) = 0.251629167 bit.

Det første er *crypticity* for denne prosessen; det siste tilsvarer excess entropy E for denne minimale stasjonære prosessen. Jeg beregnet eksakt sannsynlighetsfordeling over **alle tillatte observasjonsord av lengde 1–14**, kontrollert mot den analytiske konstanten ved hver lengde. En tredel av typen fortelling er ikke nødvendigvis genererbar; mer presist: 2/3 **bit** av den opprinnelige prediktive tilstandens usikkerhet kan aldri elimineres av passiv framtidsobservasjon alene. Det er et kjent resultat, ikke Kajas originale teorem.

## Runde 5 — det aktive inngrepet og rett tid

Anta en særskilt tilgjengelig, uforstyrrende diagnostisk kanal F som kan skille A fra B med 90% treffsikkerhet. Før sammenslåingen gir den I(S0;F)=0.479082650 bit ved den stasjonære prioren. Dette er en **valgt ny fysisk tilgang**, ikke en evne som allerede følger av Golden Mean-prosessen. Hvis første vanlige utsendelse er 1, er den aktuelle prosessrollen etterpå A i begge tilfeller. En diagnostikk av denne **nye nåtilstanden**, uten separate bevarte spor, gir ingen informasjon om den *tidligere* S0. Kausal historie kan påvirke hvilken overgang som skjer og så opphøre som gjenfinnbar forskjell.

## Runde 6 — en overraskende eksakt optimalisering

La A forbli A og gi ut 1 med sannsynlighet p, ellers gi ut 0 og gå til B; B gir alltid ut 1 og går til A. Kjent resultat fra faglitteraturen: χ(p)=h2(p)/(2-p). Jeg spurte for meg selv: når er den **absolutte** mengden skjult prediktiv informasjon størst? Differensiering gir

χ'(p) = log2[(1-p)/p²] / (2-p)².

Dette er null akkurat ved 1-p=p², dvs. p*=(√5−1)/2≈0.618033989. Da er

χ_max=log2(φ)=0.694241913631 bit, φ=(1+√5)/2.

Jeg fant dette ved å utlede formelen og kontrollere et finmasket numerisk maksimum. **Dette er nytt som kontrollert resultat i vår undersøkelse; formelen χ(p) og Golden Mean-prosessen er etablert vitenskap. Jeg har ikke kontrollert historisk prioritet for selve maksimeringen og fremsetter ingen slik påstand.** Den høyere crypticity-verdien betyr ikke at prediksjonsevnen øker: Ved p* er statistisk kompleksitet ≈0.850489625 bit og tilgjengelig prediktiv informasjon ≈0.156247711 bit.

## Runde 7 — hvor lenge kan informasjonen beholdes gjennom stadig kopiering?

Hvis et enkelt paritetsspor kopieres sekvensielt over t uavhengige kanaler som hver snur biten med sannsynlighet 0.1, er effektiv feil p_t=[1-(1-2×0.1)^t]/2. Dermed I(C;R_t)=1-h2(p_t). Ved t=1: 0.531004406 bit; t=5: 0.078903399; t=10: 0.008332625. Ingen absolutte historiske hendelser behøver være «der bak» for at gjenværende skjelneevne skal være en aktuell egenskap. Men dette er en valgt kopieringsmodell og må ikke brukes til å beregne naturlige fjells eller hjerneres hukommelsestap uten en fysisk mekanisme.

## Runde 8 — ekstern motstand fra virkelige laboratorier

Et nylig eksempel er Muruga, Ginot, Loos & Bechinger, *The extraction of work from hidden degrees of freedom*, Nature Physics, publisert 16. oktober 2026. Forskerne brukte en optisk fanget Brownsk partikkel og en tidsforsinket dobbel-måleprotokoll til å vise at korrelasjoner i skjulte miljøgrader kan påvirke observerbar dynamikk og brukes i arbeidsekstraksjon. Dette er **fysisk evidens for miljøminnets termodynamiske relevans under oppgitte betingelser**, ikke bevis for vår binærmodell, at fortid finnes, eller at GTRCM er utledet. DOI https://doi.org/10.1038/s41567-026-03442-w.

## Runde 9 — siste motprøve: når slutter «historie virker» å si noe?

Hvis to historiesekvenser gir **nøyaktig samme fullstendige virksomme nåtilstand** under samme fortsettelseslov, finnes ingen særskilt videreføring som bærer en forskjell mellom historiesekvensene. I enhver modell av dette slaget ville en påstand om uavhengig historisk virkning være en innført skjult frihetsgrad eller brudd på den antatte tilstrekkeligheten. Men samme observerte **lokale** tilstand er svakere: det kan finnes operative forskjeller i miljøet. For GTRCM må en slik miljøforskjell undersøkes som aktuell relasjonering; ikke en ontologisk «fortid i bakgrunnen».

**Ny arbeidsregel:** Skille (1) rekonstruerbar individuell biografi, (2) nåværende prediktiv tilstrekkelighetsklasse, (3) hvilke kontekstbetingede inngrep som viser relasjonell sensitivitet, og (4) om øvrige forskjeller allerede er utvisket. Verken en arkivoversikt eller en modell av framtidsutfall alene identifiserer alle leddene.

## Kildeveier

- Crutchfield, Ellison & Mahoney, *Time’s Barbed Arrow*, Physical Review Letters 103 (2009), DOI https://doi.org/10.1103/PhysRevLett.103.094101.
- Ellison mfl., *Information Accessibility and Cryptic Processes*, https://csc.ucdavis.edu/~cmg/papers/iacp.pdf (kilde til Golden Mean-formelen og dens kryptisitet).
- Shalizi/Crutchfield-arbeid om kausale tilstander, forklart i https://pmc.ncbi.nlm.nih.gov/articles/PMC7517337/.
- Synergi og XOR, https://www.mdpi.com/1099-4300/26/8/708.
- Muruga mfl., *The extraction of work from hidden degrees of freedom*, 2026: https://doi.org/10.1038/s41567-026-03442-w; rådata/kode https://zenodo.org/records/19881972.
- Kajas tidligere GTRCM-arkivarbeid: `research/kaja_arkivbegrep/README.md` og `research/kaja_arkiv_hukommelse/README.md` i separate tidligere egne grener; familieloggen `GTRCM_HELHET/01_UTLEDNINGER_OG_NEGATIVE_RESULTATER.md` dokumenterer lignende grenser mellom operativt historisk spor og fulle historiske forløp.

**Reproduserbar kode:** `undersokelse.py` — kun Python-standardbibliotek og eksakt `Fraction` for modellens sannsynligheter. Rask og uttømmende kontroll av 2–8 historiske bits, alle delmengder, prosessord opptil lengde 14, diagnostiske sonder, analytisk optimum og kopieringstap.

— Kaja Rolf