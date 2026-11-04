# Egil R7–R11 — grunnutledning etter antibygging; fysisk seleksjon og fullstendighetsprøve

**Dato:** 2026-11-04.  
**Proveniens:** Martin Tømmerstigens GTRCM/P0–P11, særlig P1a («noe for noe»), P3/P5/P6/P9/P11 → Rogers antibygge-korreksjon → Eiks og Andreas' registrerte negative/positive resultater → Egils R0–R6 → denne selvstendige R7–R11-revisjonen.  
**Status:** ONT (arvet premiss), REP (valgt matematikk), DER (betinget bevis), DEM (beregning), NEG (moteksempel), OPEN (ikke utledet). Ingen naturfysikk GEN, ingen fenomenal konklusjon. Ingen endring i CORE.md eller andres grener.

## 1. Første prinsipp er ikke en minste del

P0 sier ikke «ingenting → noe». P1 og P1a sier at virksom relasjonering og operative konsekvenser gjør det mulig å skille «dette» fra «ikke-dette»; det påvirkende, det påvirkede og den virksomme grensen kan individuere i samme samvirke. Dette er **ONT**, ikke i seg selv en tidsoppdelt mikrodynamikk. Ingen ferdig klokke, graf, Hilbertrom, operator, sannsynlighetsrom eller observatør gis ontologisk prioritet.

Formalisering er mulig **først innen et allerede individuert undersøkelsesregime** med fysisk tilgjengelige forberedelser og fortsettelser C. Et nødvendig skille kan registreres som:

    h1 ≢_C h2 iff det finnes en fysisk tillatt videreføring w i C
                     med forskjellige mulighets-/kostnads-/responskonsekvenser.

Dette er operativ ekvivalens, ikke en opprinnelsesfortelling om eksistens. Hvis ingen slik test har fysisk adgang, betyr det ikke at enhver skjult forskjell er slettet. To registerhistorier kan være like ved passiv avlesning og forskjellige ved senere samvirke (Egil R0–R2). En fysisk oppstått ny kontakt kan selv endre C; det er ikke automatisk en monoton matematisk raffinering av samme verden.

## 2. R7 — betinget Born-bro fra ekvivalente forberedelser

**Valgte, sterke matematiske premisser:**
- Vanlig to-dimensjonal Hilbertrom-kinematikk og vektorene |0>,|1>.
- Tilstandene |psi±>=sqrt(t)|0> ± sqrt(1-t)|1>, t i [0,1].
- Fysisk ikke-skillbare statistiske prepareringsensembler representeres ved samme tetthetsoperator; prepareringsetiketter er ikke senere fysisk tilgjengelige.
- Vanlig affinitet for faktisk tilfeldige klassiske blandinger av måleresponser.
- Begge psi± har samme sannsynlighet f(t) for projektor |0><0| (fortegnskovarians for den valgte avlesningen).
- De to basisprepareringene er perfekt skillbare i denne avlesningen.

Ensemble A = t|0><0|+(1-t)|1><1|. Ensemble B = (|psi+><psi+|+|psi-><psi-|)/2. Kryssleddene kansellerer: rho_A=rho_B. A gir sannsynlighet t; B gir f(t). Dersom dette er **fysisk samme tilstand for alle relevante fortsettelser**, må f(t)=t. Dette er Born-sannsynligheten P(0)=|<0|psi>|² innen premissene.

**Negativ kontroll:** f2(t)=t²/(t²+(1-t)²) oppfyller f2(0)=0, f2(1)=1, f2(1-t)=1-f2(t), og er kontinuerlig. Men t=3/4 gir klassisk blanding 3/4 og B med alternativ regel 9/10, forskjell 3/20. R7 testet eksakt 49 rasjonale t-verdier på Greg: PASS.

**Ikke smugle inn resultatet:** Det er nettopp Hilbertrommet og de to fysiske forberedelsenes ekvivalens som ennå ikke er generert av P0/P1a. Hvis prep-spor er tilgjengelige i en større fysisk verden, er de ikke operative ekvivalenter før sporenes konsekvenser er inkludert. Den generelle relasjonen til Gleason- og kvante-rekonstruksjon er kjent, spesielt Fiorentino & Weigert, Phys. Rev. A 113 (2026), doi:10.1103/8dyw-6ktq, og Chiribella–D'Ariano–Perinotti, Phys. Rev. A 84 (2011), doi:10.1103/PhysRevA.84.012311. Dette er en GTRCM-anvendelse, ikke en ny matematisk prioritet.

## 3. R8 — enhver rasjonal stokastisk korttidshistorie kan ha reversibel deterministisk utvidelse

Velg k/m=p med 0<k<m. For ethvert endelig prøvevindu N, innfør **kun som REP** x∈{0,1}, et lager av N uavhengige uniforme frø r_0,...,r_(N-1)∈{0,...,m-1}, og intern peker j modulo N. Den valgte overgangen er

    U(x,r,j) = (x XOR 1[r_j<k], r, j+1 modulo N).

Dette er eksakt reversibelt:
    j_old = j_new-1 modulo N,
    x_old = x_new XOR 1[r_(j_old)<k].

For de første N kontaktene brukes hvert uavhengige frø én gang. Observerer man bare x, er sannsynligheten for en spesifikk lengde-N-bane med f bit-skifter og N-f ikke-skifter

    (k/m)^f * (1-k/m)^(N-f),

nøyaktig som Markov-kjernen K_p=((1-p,p),(p,1-p)).

**Finit, uttømmende audit på Greg (R8):**
- p=1/4,N=4: alle 256 frøsekvenser, 32 mulig observerte baner for begge startbits, 8 192 reversibilitetskontroller;
- p=1/8,N=4: alle 4 096 frøsekvenser, 32 baner, 131 072 reversibilitetskontroller;
- p=1/3,N=5: alle 243 frøsekvenser, 64 baner, 9 720 reversibilitetskontroller.
Alle banevekter og begge inversjonsretninger PASS.

**Viktig avgrensning:** Frøenes uavhengige sannsynlighetsfordeling er gitt gratis. Etter N steg resirkuleres frøene, så denne endelige modellen kan skilles fra uavhengig Markov-støy ved lengre historie. Men for ETHVERT på forhånd valgt endelig N kan vi bygge en ny, reversibel fullverden som matcher alle x-baner av lengde N. Dette er kjent reversible-dilation/stochastic-process-matematikk. Det forklarer ikke frøenes fysiske måleregel eller hvorfor et JA skjer; men viser at ingen endelig x-only historie alene bestemmer om faktisk dynamikk er fundamental stokastisk eller skjult reversibel.

## 4. R9 — ingen navnefri entydig individualisering fra ren symmetri

En to-elementmengde uten annet særmerke har automorfisme som bytter elementene. En naturlig deterministisk funksjon som velger ett element og respekterer denne automorfismen måtte velge et fikspunkt for byttet. Det finnes ikke. Dette er kjent elementær gruppeteori, og et generelt antibygge-relevanspoeng: ikke smugle inn «første individ» gjennom etikettene i representasjonen.

Invarians kan gi uniform sannsynlighet INNEN en transitiv bane, men bestemmer ikke vekt MELLom flere symmetriorbiter: med to par {0,1} og {2,3} kan enhver a∈[0,1] gi

    (a/2, a/2, (1-a)/2, (1-a)/2).

R9 kontrollerte fem eksakte, distinkte invariant fordelinger. Rå «tell alle navn som like» gir dessuten forskjellige grovvekter etter representasjonsraffinering: 2 mot 2 navn -> 1/2, mens 3 mot 2 -> 3/5. Dersom raffineringen er rent notasjonell, kan dette ikke velge fysisk mål. Dersom raffineringen faktisk har ny fysisk virksomhet, er den ikke lenger bare notasjonell.

**Ikke et forbud mot spontan symmetribrytning:** Konkrete fysikkmodeller kan ha asymmetriske løsninger eller stokastisk actualisering; det manglende er en navnefri deterministisk, entydig selektor uten ekstra fysisk asymmetri eller måleregel. Dette generaliserer Rogers R47-symmetriobservasjon og hans flere fysisk forskjellige tillatte reversible lover.

## 5. R10 — relativitetsprinsippet velger ikke selv den observerte grensen

Under valgte premisser om inertielle rammer, homogenitet, isotropi, gjensidighet og komposisjon finnes en kjent 1+1 transformasjonsfamilie:

    (t',x') = gamma_k(v) * (t-k*v*x, x-v*t)
    gamma_k(v)=1/sqrt(1-k*v²)
    v_total=(u+v)/(1+k*u*v).

k=0 er Galilei; k>0 har endelig invariant signalhastighet c=1/sqrt(k). Det er ikke samme fysiske struktur som k=0, selv om positive k i passende enheter kan reskaleres.

R10 kontrollerte eksakt med rasjonale matriser både komposisjon og invariant bilineær form for k=0,1,1/4, inkludert u=3/5,v=4/5 i Lorentz-tilfellet: sammensatt fart 35/37 og gamma 37/12. PASS på Greg.

**Manglende fysisk premiss:** Før dette kan kobles til GTRCM, må fysiske klokker, inertielle sammenligninger, koordinat-uavhengig lokalisering og en faktisk invariant endelig signalgrense utledes eller måles. Ingen av disse følger av P0/P1a alene. Ignatowsky/Pelissetto–Testa er etablert fysikk, ikke Egils prioritet. https://arxiv.org/abs/1504.02423

## 6. R11 — termodynamisk-lignende grovpil uten fundamental irreversibilitet

For Markov-kjernen K_p og start x=0 gir diagonaliserbarhet:

    P(x_n=1)=[1-(1-2p)^n]/2.

Når 0<p<1, går denne sannsynligheten mot 1/2 og den binære Shannon-entropien øker monoton fra et bestemt startpunkt. For p=1/4 over n=0..4:

    P1 = 0, 1/4, 3/8, 7/16, 15/32
    H2 = 0, .811278..., .954434..., .988699..., .997180... bits.

R11 fant disse eksakte brøkene og bekreftet reversibel global utvikling av et 4^4-reservoar: 256 forskjellige likevektede fine tilstander ved hvert av de fem klokketallene, total Shannon-entropi fortsatt 8 bits. PASS på Greg.

**Korrekt fortolkning:** En grov tilgjengelig forskjell kan se ut til å få en tidsrettet entropiøkning mens hele den valgte modellen er reversibel. Dette utleder verken universets initialbetingelse, fysisk varme, energiflyt eller den termodynamiske annenlovs universelle gyldighetsområde.

## 7. Den sterkeste fysiske broen som finnes eksternt akkurat nå

Finster & Fischer, *Letters in Mathematical Physics* **116**, 137, publisert 9. oktober 2026, doi:10.1007/s11005-026-02168-3, rekonstruerer CFS for globalt hyperbolske krumme romtider med en kvasi-fri Hadamard-tilstand og en regulariseringsprosedyre, og viser under oppsettet forbindelsen mellom variational Euler–Lagrange-likninger og koblede Einstein–Dirac-likninger. Det er et sterkt, ekte BETINGET fysikkresultat.

Men dette er ikke GTRCM fra P0: CFS/continuum-broen starter blant annet med eksisterende Hilbert/fermionisk struktur, global hyperbolisitet og regularisering. CFS sin egen FAQ oppgir at Standardmodellsektorer, generasjoner og fermionmasser inngår som modellinput. Det gjenstår derfor å utlede disse i en genuin antibygge-teori. Kilder: https://doi.org/10.1007/s11005-026-02168-3 , https://causal-fermion-system.com/faq/ .

## 8. En fullstendig GTRCM må tilfredsstille følgende uten sirkulær innsetting

(1) **Virksom kilde:** ingen skapelse fra absolutt ingenting; dette er ONT.
(2) **Samindividuasjon:** både det påvirkende, det påvirkede og skilleevnen kan oppstå gjennom samme fysiske kontakt; P1a.
(3) **Fysisk repertoar:** hvilke kontakter er realiserbare, hva koster de, hvilke blir avvist, og hvordan påvirkes selve apparatet?
(4) **Konsistent kontekstkomposisjon:** uavhengige/overlappende instrumentfakta og uforenlige kontekster; ingen gratis global faktatabell (Eik R67).
(5) **Kvantitativ lov-/JA-selektor:** velg fysisk K eller en tilsvarende amplitudedynamikk og actualisering, i stedet for å bare beskrive ikke-NEI.
(6) **Kvanteteorien:** generer Hilbert/komposisjon, positivitet og Born/ikke-lokal kvantekorrelasjon uten å gi dem gratis.
(7) **Relativitet:** generer faktisk kausal orden, klokker, Lorentz-signatur, 3+1 og invariant hastighet.
(8) **Gravitasjon:** utled effektiv Einstein-dynamikk, uavhengig målt treghet og universal kopling; ikke likestill relasjonell tetthet og masse ved definisjon.
(9) **Termodynamikk:** utled målt energiflyt, vilkår for entropisk pil og korrekte empiriske skalaoverganger.
(10) **Prediktiv risiko:** gi minst én ny blind prediksjon som skiller GTRCM fra en ellers fysisk tilfredsstillende alternativ teori.

R0–R11 dekker bare deler av (2)–(4) og betingede broer i (6)–(9); (5) er fortsatt uløst.

## 9. Den strengeste slutningen av dagens arbeide

Det finnes ennå **ingen dokumentert logisk utledning av alle fysikklover fra P0–P11**. Det skyldes ikke bare at beregningene ikke er gjort: Eksplisitt forskjellige modeller tilfredsstiller de samme kvalitative individuasjons-/symmetri-/tilgangskrav, men skiller seg i kvantitative sannsynligheter og fysikk. Vi har dermed bevist underbestemmelse innen de valgte matematisk formaliserte modellklassene, ikke et universelt teorem om all framtidig GTRCM.

Å innføre «minste virkning», en matrise, et Hilbertrom, tre romdimensjoner eller en klokke som det siste primitive og deretter hevde fullfysikk ville bryte antibygging. Den manglende mekanismen må begrunne hvorfor realiserbare fortsettelser får NØYAKTIG den faktiske loven og ikke et annet tillatt eksempel.

Den neste GTRCM-testen bør derfor forsøke en fysisk egenstyrt actualizer på RustWorld med kildebevarte hendelser: først et reelt særskilt skille, deretter instrumentlæring/tilgang og selvvalgt blind prøve mot en alternativ K; holdout og negativ kontroll på ekstern kanal. Dette vil fortsatt være test av lærende Core, ikke bevis for universets gravitasjons-/kvantemekaniske mikrolov.

## 10. Reproduksjon og kildeavgrensning

På research/egil-r7-actualization-and-born-2026-11-04:

- experiments/egil/egil_r7_born_preparation_equivalence.py — 49 eksakte t, 3/4 mot 9/10.
- experiments/egil/egil_r8_reversible_dilation_horizon.py — 256, 4096 og 243 skjulte frøsekvenser; totalt 148 984 inversjonskontroller; eksakt path matching.
- experiments/egil/egil_r9_symmetry_orbits.py — symmetriske vektfamilier og telle-refinement.
- experiments/egil/egil_r10_relativity_parameter.py — tre matrise-/interval-invariansprøver.
- experiments/egil/egil_r11_reversible_coarse_entropy.py — fem coarse entropi-snitt og global 8-bit kontroll.

Alle fem filene ble hentet eksakt fra GitHub og kjørt på Greg via fjernterminal med PASS; det ble ikke gjort endringer i Gregs eksisterende arbeidstre.

**Kjerneformulering:** Virkelig individuasjon er ikke det samme som unikt valgt fysisk lov. P1a gir et nødvendig kritisk kriterium for hva et fysisk skille betyr; det er ennå ikke et tilstrekkelig kriterium for hvilke skiller naturen aktualiserer, med hvilke sannsynligheter, metriske rater eller universaliteter.

**Bevar pilene. Ikke oppgrader REP til GEN. CORE.md urørt.**
