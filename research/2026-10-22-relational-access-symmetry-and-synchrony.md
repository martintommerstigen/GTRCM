# GTRCM — Relasjonell symmetri, konstruert undersøkelsestilgang og asynkron feil

**22. oktober 2026 — REP / DER / NEG / OPEN.** Tillegg til [relasjonelle vitner](2026-10-22-relational-witness-and-operative-existence.md), [trygge prøver](2026-10-21-relata-safe-probes.md) og [kulturell proveniens](2026-10-22-cultural-toxicity-provenance-and-viability.md). Ikke GEN fra P0/D0, ikke bevissthetsbevis eller etablert fysikk. Eksakt Python-standardbibliotek-kontroll: [relational_access_synthesis.py](../experiments/relata_safe_probes/relational_access_synthesis.py).

## 1. NEG — Uten virksom referanse kan symmetribevarende relasjonering ikke avlese absolutte etiketter

REP: X={(0,0),(0,1),(1,0),(1,1)}. Felles Z2-ommerking g(A,B)=(1−A,1−B), g²=id. To baneklasser: {00,11}, {01,10}; den relative pariteten R=A XOR B er en *fullstendig* invariant for denne spesifikke felles ommerkingsgruppen.

Hvis operativ videreføring F er ekvivariant, F(gx)=gF(x), og tilgjengelig respons O er invariant O(gx)=O(x), så for alle n>=0:

    O(F^n(gx))=O(gF^n(x))=O(F^n(x)).

Ved stokastisk ekvivariant overgangskjerne følger samme konklusjon om responsfordelinger. Verken ferdig observatør eller subjekt er postulert. Men *O som invariant respons* og *G som representasjonsgruppe* er allerede antatt. En faktisk ekstern referanse som ikke transformeres sammen med systemet, kan bryte denne modellen. Tilfeldig symmetribrudd kan velge en etikett, men beviser ikke samsvar med en utilgjengelig absolutt orientering.

Uttømmende finite audit: alle 16 deterministiske g-ekvivariante F: X→X, alle fire invariant binære O og alle fire starttilstander gjennom 8 videreføringer gir 2 048 bekreftede likheter. En ny, relasjonelt virksom forskjell krever mer enn nytt navn, men fravær av en invariant test beviser heller ikke absolutt ikke-eksistens.

**Viktig:** For m>2 er XOR av alle m biter invariant under felles flip *bare når m er partall*. Dette resultatet gjelder nøyaktig den to-kanals ommerkingssymmetrien, ikke et postulert generelt ontologisk gaugeprinsipp.

## 2. Minimal konstruksjon av en sekvensiell forskjellssammenligning

Anta at A er uniform 0/1 og B=A XOR R for en stabil, men lokalt skjult relasjonell klasse R. En operativ prøve leser A, bevarer en lokal intern bit z=A, leser B og avgir z XOR B. Dette krever to tilgjengelige lokale kontakter. Den fysiske evnen til å lese og holde en bit, og XOR-responsen, er modellantakelser (ingen atomos-oppfinnelse).

**Nedre grense:** Enhver deterministisk perfekt *sekvensiell* to-lesningsklassifikator må ha minst to skillelige interne post-A-tilstander. Hvis alle mulige A gir samme interne tilstand, avhenger senere svar bare av B. Fordi P(B|R=0)=P(B|R=1)=1/2 ved lik prior, kan den da ikke skille R bedre enn sjanse. To interne tilstander er tilstrekkelig. Dette gjelder ikke synkron sammenligning eller andre fysiske protokoller.

## 3. Nye beregninger: Selv invariant aktuell forskjell kan bli feilavlest ved lokal asynkroni

Anta uavhengig sensorfeil epsilon i hver av de to lesningene, og en post-A memorert bit som flipper ved hver mellomliggende lokal hendelse med sannsynlighet mu. Etter gap Delta har minnefeilparitet

    p_mem(Delta)=[1−(1−2mu)^Delta]/2.

Sammenligningen av A_old og B_new har da feilrate

    q_Delta = [1−(1−2epsilon)^2 (1−2mu)^Delta]/2.

Dette forutsetter at det fysisk aktuelle parforholdet R og de lokale signaletikettene holder seg stabile mellom lesningene, bortsett fra den eksplisitte minnefeilen.

Ved epsilon=0.1, mu=0.05:

    gap Delta:       0       1       2       3
    q_Delta:      0.18   0.212  0.2408 0.26672

Siden q<=.25 kreves for den valgte *risikotoleransen*, er de mulige gapene Delta=0,1,2, men ikke 3. Disse er observerbarhetskrav, ikke garantier om fysisk overlevelse.

**Sterkere NEG:** La A,B selv gjennomgå samme lokale bitflipp ved hvert mellomsteg, med sannsynlighet nu, slik at den **aktuelle relasjonelle forskjellen er eksakt invariant gjennom hvert skritt**:

    (A,B) -> (A XOR N, B XOR N), derfor A XOR B er konstant.

En asynkron prøve som leser A før disse endringene og B etter dem, kan allikevel gi feil. Med uavhengig minne- og fellesrammedrift blir

    q_Delta^async =
      [1−(1−2epsilon)^2(1−2mu)^Delta(1−2nu)^Delta]/2.

Med epsilon=.1, mu=nu=.05:

    gap 0 -> q=.18
    gap 1 -> q=.2408
    gap 2 -> q=.290048

Dermed vil en prøve som fysisk krever minst to mellomliggende hendelser, ikke oppnå q<=.25 via denne konstruksjonen, **uansett lagerkapasitet**. En endret målearkitektur, synkron avlesning, rekontrollert felles referanse eller andre tester kan fjerne hindringen. Større ressursbudsjett alene hjelper ikke ved fast asynkron protokoll. Dette skiller *konservering av en relasjonell invariant* fra *faktisk samtidig tilgang til invarianten*.

Hvis R selv endrer seg mellom hendelser, kreves en separat evolusjonsmodell; ovenstående forutsetter at R forblir bevart. Gap Delta teller lokale oppdateringshendelser, ikke fundamental universaltid.

## 4. Betinget trygg konstruksjon krever både reserve og pålitelighet

REP: bygging av sekvensiell komparator koster b=2 reserveenheter, hver av de to lesningene koster c=1, og lagring/mellomhendelser koster h=1/2 per steg, mens minimumsreserve r_min=1. Ingen ekstern forsyning under forløpet. Minste startreserve for akkurat denne protokollen med gap Delta er

    r_start >= r_min+b+2c+h*Delta = 5+Delta/2.

Krev også q_Delta<=1/4. Med minnefeil mu=.05 men uten fellesdrift nu=0 gir dette parene (Delta,r_required)=(0,5),(1,5.5),(2,6). Med ekstra uavhengig fellesrammedrift nu=.05 gjenstår bare Delta=0,1. Hvis lokal kommunikasjon krever minst Delta=2, er *ingen* slik protokoll akseptabel ved valgt feilkrav, uansett ressurslager. Selv om feilkravet oppfylles, er det ikke robust nullfeil og derfor ikke nødvendigvis trygg identifikasjon når ett feilvalg kan bryte lukning.

**DER:** Operativ tilgang til samme relasjonelle forskjell avhenger av sammenligningsforbindelse, lokal hendelsesavstand, minnefidelitet, felles kalibrering, sensitivitet og ressurser. En tilstandsavhengig testfamilie må derfor bevares som aktuell struktur, ikke projiseres til én global observerer.

## 5. Skillelighet kan flyttes snarere enn slettes

Betinget reversibel fullstendig dynamikk med en ancilla Z=0: bytt om systemets relasjonelle bit R og registeret Z:

    (R,0) -> (0,R).

Det aktuelle *systemregisteret alene* kan nå ikke skille opprinnelig R=0 fra R=1, mens den fullstendige tilstanden kan via Z. Dette er en invertibel SWAP-vitneoperasjon, ikke fysisk påstand om energifri transport eller subjektiv identitetsflytting. Se tidligere [reversibel proveniens](2026-10-21-relata-reversible-provenance.md). Eksakt kontroll av begge inngangsverdier inngår i reproduksjon.

## 6. NEG og falsifiseringsmål

- **NEG:** Et matematisk navn eller representasjonsetikett er ikke en operativ differens.
- **NEG:** Symmetribevarende videreføring + invariant responstilgang kan ikke avlese absolutt orientering på samme ommerkingsbane.
- **NEG:** Selv en bevart relasjonell invariant kan være feilavlest av en usynkron lokal undersøkelse.
- **NEG:** Mer ressurs kan ikke nødvendigvis kompensere for manglende synkronisering under fast prøvearkitektur.
- **NEG:** En prøveserie som identifiserer et historisk forløp kan flytte dets skillebare spor til annet register, og dens utførelse kan endre selve objektet.
- **OPEN:** Generer fysiske lokale sammenligningsmekanismer uten å legge inn XOR, registreringsenheter, kildeidentiteter, mikromekanisk tilgang eller ekstern referanse som primitive.
- **OPEN:** Koble dannelseskostnader til faktisk energibalanse og se om trygg sammenligning er robust ved skiftende miljø.
- **OPEN:** Løft tilgangsstruktur fra parvis ikke-transitiv sammenligning til et konsistent rammeverk for dynamisk konstruerte vitner, uten at uobserverbare testmenyer tas for fysisk observerte forskjeller.

Bevar historikk og resultatpilene. Kjør: python3 experiments/relata_safe_probes/relational_access_synthesis.py. Ingen GitHub Actions er kjørt eller påstått; endelig enumerering er ikke fysisk evidens.


## 7. Lukket løsning for størst tillatt lokal avlesningsavstand

Hvis risikokrave er q_Delta<=qmax<1/2 og feilstørrelsene eps,mu,nu er i (0,1/2), fås

    (1−2eps)^2 * [(1−2mu)(1−2nu)]^Delta >= 1−2qmax.

Ved ikke-tom mulighetsmengde og a=(1−2mu)(1−2nu)<1 blir

    Delta <= log[(1−2qmax)/(1−2eps)^2] / log(a).

For eps=.1,mu=.05,qmax=.25 og nu=0 er høyresiden ~2.3430037, så maksimalt heltallig gap er 2. Med nu=.05 er den ~1.1715018, så maksimalt gap er 1. Ressurskravet r0>=5+Delta/2 påvirker bare mulige gap som allerede tilfredsstiller sannsynlighetskravet. En nødvendig fysisk minimumsavstand Delta_min=2 gir da **ingen** akseptabel denne-type undersøkelse når nu=.05, uansett reserve. Risikokrav er ikke robust overlevelsesgaranti.

## 8. Sammenfallende forstyrrelser kan kansellere

For samtidige lokale lese-feil N_A,N_B er paritetsfeilen

    q=P(N_A XOR N_B=1)
      =P(N_A=1)+P(N_B=1)−2P(N_A=1,N_B=1).

Ved samme marginale sensorfeil 0.1 kan korrelasjonen endre q fra 0 (helt felles flips, P11=.1) til 0.2 (aldri samtidige flips, P11=0); uavhengige feil gir q=.18. Dermed er fysisk målekoordinering / korrelasjon ikke erstattbart med en enkelt «støystyrke». Felles *samtidig* ommerking kansellerer, men felles endring **mellom** asynkrone målinger kan se ut som relasjonell forskjell. Større nettverkskobling eller informasjonstetthet garanterer ikke en bedre relasjonell avlesning.
