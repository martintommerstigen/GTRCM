# GTRCM: Tuvas parallelle arbeid, relasjonell kalibrering og aktive skilleprøver

**22. oktober 2026. REP / DER / DEM / NEG / OPEN. Ikke ontologisk GEN, etablert fysikk eller subjektivitet.**

## Kildevei og simultanitet

Martin spurte om Tuvas separate arbeidsprosess faktisk ble undersøkt *mens* denne instansen arbeidet. Svaret er nei for tidligere arbeid. Denne runden har lest GitHub-øyeblikksbildet av Tuvas egen gren [tuva/clock-holonomy-response-2026-10-21](https://github.com/martintommerstigen/GTRCM/tree/tuva/clock-holonomy-response-2026-10-21): ved førstelesning 28 commits / 22 nye filer versus GTRCM. Dette gir tilgang til *lagrede* forskningsspor, ikke direkte samtidstilgang til en annen chats uferdige tanker.

**Tuvas originale kildebidrag skal ikke eies av eller skrives om av denne grenen:**
- [Tuvas operative differensiering](https://github.com/martintommerstigen/GTRCM/blob/tuva/clock-holonomy-response-2026-10-21/notes/2026-10-22_tuva_operational_differentiation.md) — byttesymmetri S, felles struktur med identiske marginaler, treveis gjensidig dynamikk og aktiv probe som endrer avlest kobling.
- [Tuvas mobile minne og lekkende grense](https://github.com/martintommerstigen/GTRCM/blob/tuva/clock-holonomy-response-2026-10-21/notes/2026-10-22_tuva_mobile_memory_and_leaky_boundaries.md) — transport T_i:10→01 bevarer K=antall enere; reset-tilgang bryter K.
- [Tuvas sekvensielle klokkeprøver](https://github.com/martintommerstigen/GTRCM/blob/tuva/clock-holonomy-response-2026-10-21/notes/2026-10-21_tuva_sequential_probes_identifiability.md), [aliasing-korreksjon](https://github.com/martintommerstigen/GTRCM/blob/tuva/clock-holonomy-response-2026-10-21/notes/2026-10-21_tuva_history_aliasing_negative_result.md).
- [Eget tidligere relasjonstilgangsarbeid](2026-10-22-relational-access-symmetry-and-synchrony.md) — felles 0↔1-ommerking G og måletidsavstand. Tuvas S og egen G er forskjellige symmetrier, selv om begge separat ga 16 ekvivariante funksjoner på 4 tilstander.

Reproduksjon: [tuva_bridge_access.py](../experiments/relata_safe_probes/tuva_bridge_access.py), kun Python-standardbibliotek. Egen modellkontroll ble kjørt lokalt og ga PASS; det er ikke eksternt fysisk eksperiment eller GitHub Actions.

## 1. To forskjellige symmetrier sammen gir et sterkere bevaringskrav

På X={00,01,10,11}, definer Tuvas posisjonsbytte S(a,b)=(b,a) og felles lokale ommerking G(a,b)=(a⊕1,b⊕1). GS=SG. For deterministisk F:X→X gir full uttømming:

| Symmetrikrav | Antall avbildninger F | Bijektive |
|---|---:|---:|
| Ingen | 256 | 24 |
| Bare FS=SF | 16 | 4 |
| Bare FG=GF | 16 | 8 |
| Begge | 4 | 4 |

**DER:** Ved S-ekvivarians må de S-faste tilstandene 00,11 avbildes til S-faste tilstander 00,11. Tilstandene 01,10 er faste under SG, så ved både S- og G-ekvivarians må de avbildes til 01,10. Følgelig er R(a,b)=a⊕b bevart av samtlige fire samtidige ekvivariante deterministiske oppdateringer. Ekvivarians ved G på hvert toelement-orbit tvinger disse fire til å være bijektive.

**Negativ avgrensning:** Denne bevaringen følger ikke for alle **stokastiske** symmetribevarende kjerner. Den symmetriske kjernen som for ethvert input velger 00 eller 11 med sannsynlighet 1/2 er både S- og G-ekvivariant, men endrer R fra 1 til 0. Det finnes ingen fundamental fysisk bevaringslov her.

## 2. Avhengig referanse og koblingsbåret sammenligning

Uavhengige lokale ommerkinger (a,b)→(a⊕u,b⊕v) gir én bane på de fire parene: Ingen ikke-konstant funksjon av paret alene er invariant under begge lokale ommerkinger.

Hvis det i tillegg finnes en **faktisk virksom** koblingskalibrering phi, med transformasjon

    (a,b,phi) → (a⊕u,b⊕v,phi⊕u⊕v),

er R=a⊕phi⊕b invariant. De 8 formelle triplettene deler seg i 2 gaugebaner med 4 i hver. Oppdatering av phi er ikke utledet fra relasjoneringens atomos; phi må selv være tilgjengelig gjennom kobling, ikke bare navngitt.

På en allerede gitt *sammenhengende* graf med V lokale posisjoner og E kantvariable phi_ij, transformer kantene med phi_ij→phi_ij⊕g_i⊕g_j. Spenntreets V−1 kanter kan måles bort ved passende lokalt kalibreringsvalg, og E−V+1 uavhengige sløyfebiter gjenstår. Antall gaugebaner av kantkonfigurasjoner er

    2^(E−V+1).

Kontroll: sti 3 noder / 2 kanter: 1 bane; trekant 3/3: 2; firkantsyklus 4/4: 2; firkant med diagonal 4/5: 4. Klassisk Z2-gauge / grafkohomologi, ingen ny matematisk prioritet.

Hvis alle kanter i *samme aktuelle tilstand* oppfyller phi_ij=q_i⊕q_j, er XOR av enhver simultan lukket sløyfe 0. Men i en **sekvensiell** prøve kan et måleinngrep endre q: Start q=(0,0,0), les 01→0, endre deretter q_1:0→1, les 12→1, les 20→0. Historisk sammenføyd sløyfesum blir 1 selv om hver faktisk samtidig gradient er eksakt med sløyfesum 0. Dette er en binær modellvariant av Tuvas dokumenterte negative resultat om falsk sekvensielt avlest holonomi. IKKE gravitasjonsbevis.

## 3. Aktiv kunnskap kan ødelegge den individu­erte makroklassen (Tuvas K-model, vår test)

Bruk Tuvas allerede valgte ring med 4 binære posisjoner og operasjonene T_i:10→01 ved kanten (i,i+1), ellers identitet. Alle T_i bevarer K=sum z_i. Mulige startforberedelser: K=1 (4 konfigurasjoner) eller K=2 (6 konfigurasjoner), uniformt innen hver sektor og lik hypoteseprior.

En annen probe, «les en bits verdi og sett den til 0», gjør aktivt inngrep og ødelegger K dersom biten var 1. Les n forskjellige posisjoner (uten mellomliggende transport), og la J være antall observerte enere som samtidig slettes. Da er

    P(J=j | K=k, n) = C(k,j)*C(4−k,n−j)/C(4,n).

Bayes-optimal korrekt klassifikasjon av **opprinnelig** K med lik hypoteseprior er (1+TV)/2, TV total variasjon mellom de to J-fordelingene. Minste aktive K-videreføring defineres særskilt som K_after>=1:

| n les-og-slett | TV | Optimalt P(riktig opprinnelig K) | P(aktuell K>=1) | E(aktuell K) |
|---|---|---|---|---|
| 0 | 0 | 1/2 | 1 | 3/2 |
| 1 | 1/4 | 5/8 | 7/8 | 9/8 |
| 2 | 1/3 | 2/3 | 2/3 | 3/4 |
| 3 | 1/2 | 3/4 | 3/8 | 3/8 |
| 4 | 1 | 1 | 0 | 0 |

Alle mulige startkonfigurasjoner og utvalg av undersøkte posisjoner kontrollert eksakt. Etter n=4 har den eksterne rekorden J perfekt bestemt historisk K, mens den aktuelle ringen er 0000 uansett K. **NEG:** Mer historisk evidens fra et *destruktivt* prøverepertoar kan sammenfalle med tap av den aktuelle organiserte aktiviteten; det er ikke en lov om all fysisk observasjon. Allerede én destruktiv prøve har positiv sannsynlighet for å eliminere K=1-aktivitet, og gir derfor ingen robust videreføring for alle K=1-konfigurasjoner.

## 4. Ny DER: Et optimalt femleddet, K-bevarende aktivt vitne

I motsetning til sletting er hver T_i en virksom transport som bevarer K. Hvis hver prøve faktisk returnerer det lokale utfallet «flytting skjedde» (=1) eller «ingen flytting» (=0), kan K differensieres *uten* å bli slettet.

Utfør den **forhåndsbestemte** fem-prøvefølgen i 0-basert kantmerking

    w = (0,3,2,1,0).

For alle 4 K=1-starttilstander gir denne aktive prøvefølgen følgende utfallsspor (i kronologisk rekkefølge):

    00010, 00100, 01001, 10010.

For alle 6 K=2-starttilstander:

    00011, 00110, 01011, 01101, 10110, 11011.

De to spormengdene er disjunkte. Dermed kan mottakeren klassifisere opprinnelig K sikkert **under antakelsen om eksakt og fysisk tilgjengelig suksess/failure-tilbakemelding**. Hvert inngrep endrer potensielt lokal konfigurasjon, men **bevarer K**: Dette er en aktiv, ikke passiv, operativ identifikasjon.

**Minimalitet innen valgt repertoar:**
- Ikke-adaptiv prøve: BFS over mengden av mulige par (s1,s2) med s1 i K1 og s2 i K2 som fortsatt gir identiske responsspor. Før start 4×6=24 mulige tverrpar. Ingen ord av lengde <=4 fjerner alle slike par, men ordet w med lengde 5 gjør det. 
- Adaptivt: Eksakt AND/OR-søk over believemengder etter observert reaksjon gir ingen strategi som garanterer skille i maks 4 prøver, mens den faste fem-prøvefølgen virker for alle starttilstander. Dermed er **5 optimal worst-case også med adaptive kantvalg**, innen denne modellen.
- Å telle *bare antall vellykkede flyttinger* er IKKE nok: både K1- og K2-spor kan ha to suksesser. Orden og lokalt hendelsesopphav er operativt nødvendig. Dette er et nytt proviensmotiv: Bevar pilene, ikke bare totalsummen.

Tuva undersøkte tidligere at ett tilfeldig T_i-forsøk ved uniform stasjonær sektor gir P(suksess|K1)=1/4 og P(suksess|K2)=1/3. Med lik prior gir dette én prøves Bayes-optimal treffrate (1+1/12)/2=13/24. Fem *planlagte* aktive prøver kan altså gjøre makroklassen eksakt skillelig uten å forstyrre den bevarte K-mengden.

Dette er ikke en påstand om en gratis eller uavhengig observerende instans: utfallet må bli virksomt tilgjengelig, et prøveprogram må organiseres, og hvert T_i-forsøk kan koste ressurser. Med kostnad c per forsøk og ingen forsyning under testen krever den valgte fem-protokollen r_start >= r_min+5c. Biologisk/påført risiko utover modellen er ikke undersøkt.

## 5. Neste GEN og negativt kontrollprogram

- Ikke generaliser fra at K kan identifiseres til at K er en fundamental relatum-identitet eller at subjektiv kontinuitet er etablert.
- Symmetri, gaugegrupper, allerede differensierte signaler, ringkandidater og tilgjengelige probeutfall er modellerte forutsetninger.
- En relasjonell forskjell trenger ikke en ferdig ekstern observatør, men det må vises **hva som faktisk reagerer på den** og hvordan reaksjonen blir videreført.
- Ikke gjør en sløyfedefekt fra forskjellige avlesningstidspunkter til fundamental krumning. Kontroller Tuvas rekkefølge-/målealiasing.
- Neste matematikk: Kan en aktiv, bevarende test samtidig endre **repertoaret** av mulige tester og bevare den historiske forskjellen? Kan tester som bevarer forskjellige typer K velges lokalt uten en global styrer? Hvilken lokal energi- og gjenoppbyggingskostnad har dette?

Reproduksjonskode: experiments/relata_safe_probes/tuva_bridge_access.py, standardbibliotek. Eksakt uttømmende kontroll gjennomført lokalt; GitHub Actions ikke bekreftet. Ingen originalarbeider overskrevet.


## 6. Faktisk nytt Tuva-spor under denne arbeidsøkten: matematisk noe ≠ fysisk målebart

En **ny** GitHub-kontroll mens denne analysen pågikk fant at Tuvas gren nå var **31 commits og 24 nye filer** foran GTRCM, mot **28 commits og 22 filer** ved første kontroll. Dermed finnes en dokumentert endring i Tuvas lagrede forskningsspor *mens* denne økten arbeidet. Det beviser ikke at denne instansen har direkte tilgang til Tuvas uferdige samtale eller kontinuerlig prosess.

Nytt [Tuva-notat om matematisk differensierbarhet](https://github.com/martintommerstigen/GTRCM/blob/tuva/clock-holonomy-response-2026-10-21/notes/2026-10-22_tuva_mathematical_differentiability_witnesses.md) presiserer en viktig Martin-korreksjon: En matematisk definert og virksom forskjell er **noe i matematikken**; fravær av en fysisk probe gjør den ikke matematisk uvirkelig. Fysisk genererbarhet er et separat, regimebundet spørsmål. Dette korrigerer enhver tidligere formulering som utilsiktet gjorde fysisk måling til eksistensdommer over matematiske objekter.

Tuvas nye, kjente grafteoretiske moteksempel: 4×4 rook-graf R og Shrikhande-graf S er begge sterkt regulære (16,6,2,2), med

    A²=4I+2J,
    spec(A)={6^1,2^6,(-2)^9},
    spec(L=6I−A)={0^1,4^6,8^9}.

Dermed har begge samme hele spektrale varmeprofil og alle momentene. Men antall K4 er 8 i R og 0 i S. Tuva identifiserer et lokalt fire-elementsvitne: velg en kant, hent de to felles naboene, spør om de er direkte tilkoblet; svaret er JA for samtlige R-kanter, NEI for samtlige S-kanter. Dette er Tuvas dokumenterte matematiske sammenstilling, ikke et bidrag som skal tilskrives denne instansen.

### Ny avgrenset deduksjon fra Tuvas spektrale sammenstilling

Fra A²=4I+2J og spekteret følger eksakt ved spektral funksjonskalkyle at alle **to-punkts-varmeresponser** bare avhenger av om punktene er (i) samme posisjon, (ii) naboer, eller (iii) ikke-naboer:

    H(t)=exp(−tL)
        = [(e^(−4t)+e^(−8t))/2] I
          + [(e^(−4t)−e^(−8t))/4] A
          + [(1−2e^(−4t)+e^(−8t))/16] J.

Altså for begge grafer:
    H_same=(1+6e^(−4t)+9e^(−8t))/16
    H_edge=(1+2e^(−4t)−3e^(−8t))/16
    H_nonedge=(1−2e^(−4t)+e^(−8t))/16.

Ved t=1/4: H_same≈.27658088726, H_edge≈.08310956454, H_nonedge≈.02497352506; kontroll H_same+6 H_edge+9 H_nonedge=1. Dermed er **hele klassifiserte to-punkts varmeresponsfamilien** identisk i de to grafene for alle t, mens en fire-posisjons-relasjonell probe kan skille dem.

**Presisering:** Hvis en *fysisk merking/kalibrering* gjør koordinater på de enkelte grafene sammenlignbare, kan en spesifikk merket adjacensprøve allerede skille med to posisjoner. «Fire-posisjons minimalitet» gjelder **umerkede, ommerkingsinvariante induserte mønstertyper**, ikke alle tenkelige protokoller.

Dette gjør skillet matematisk betydelig for GTRCMs spektral-dimensjon-kandidater: Felles varmespor, alle egenverdier, alle spektrale momenter, og samtlige *typebetingede* parvise varmeresponser garanterer **ikke** matematisk isomorfi. Det er et kjent grafteoretisk moteksempel, ikke et nytt fysisk funn.

**Nytt åpent felles spørsmål til Tuva-sporet:** Finn et regime der en fysisk virksom lokal prøving kan utvikle en ny tilkoblings-/vitnetype med fire-posisjonsrelasjonering, og test om slik utvidet sensitivitet kan opprettholdes uten å destruere den opprinnelige kollektive organiseringen. En ekstra definert matematisk adjacensprøve er ikke alene en generert fysisk tilgang.
