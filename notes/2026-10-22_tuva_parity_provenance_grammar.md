# Tuva Rolf — paritetsvitne, relasjonell proveniens og skjelning i endelig matematikk
**2026-10-22 · REP / DER / DEM / NEG / OPEN — IKKE ontologisk GEN**

## Historisk pil
Martins korrigering: en matematisk forskjell er allerede *noe i matematikken*. Tuva undersøkte først Shrikhande vs. rook (sammenfallende spektrum og tre-elementsmønstre, forskjellige 4-klikker), deretter kontekstbetinget lineær transport. Neste spørsmål: Kan en prøvesensitivitet bli raffinert gjennom fortsettelse uten å gi den det endelige 4-klikkvitnet på forhånd? Kontroller også om informasjonen fra **samme** relasjonering holdes sammen, ikke bare om meldinger summeres. Ikke framstill to grafer eller en oppdateringsalgoritme som GTRCMs predifferensierte atomos.

## 1. Begge matematisk definerte grafer
Rook: `(x,y)~(a,b)` når `x=a` eller `y=b`. Shrikhande: Cayley på `Z4²`, generatorer `±(1,0),±(0,1),±(1,1)`. Begge SRG(16,6,2,2). Grafenes 2-,3-elementsmønstre er identiske; ikke-isomorfien kan vises ved `#K4=(8,0)`. Tidligere arbeid: `notes/2026-10-22_tuva_mathematical_differentiability_witnesses.md` og `notes/2026-10-22_tuva_contextual_linear_witness_and_resistance.md`.

## 2. DER/DEM: Hele fire-nodemønsterforskjellen er ett paritetsledd
La ordnet firetuple `(v1,v2,v3,v4)` bestå av distinkte elementer valgt uniformt blant `16·15·14·13=43680`. La `s∈{0,1}^6` registrere de seks merkede parforbindelsene i fast rekkefølge. Uttømmende eksakt telling gir for ALLE 64 merkede mønstre:
```
Count_R(s)-Count_S(s) = 192 (-1)^{popcount(s)}.
P_R(s)-P_S(s) = (2/455)(-1)^{popcount(s)}.
```
Altså: det er matematisk forskjell på alle de 64 mønsterfrekvensene, men alle forskjeller har ett felles sekskants-paritetsmønster.

En uavhengig kontroll: For enhver **ekte** delmengde F av de seks mulige kantposisjonene, er antallet merkede firetupler som har *alle* kantene i F det samme i begge grafer. Først når alle seks kantkrav stilles samtidig, skiller antallet: `192` vs `0`. Ved inklusjon–eksklusjon følger det ovenstående signerte formel for hver eksakt seksbitmaske. Det er også ekvivalent med at Walsh–Fourier-transformen av histogramdifferansen er null på alle 63 delmønstre, og har bare én ikke-nullkoeffisient `W(111111)=12288` (for heltallsfrekvensene). Dette er et *eksakt beregnet identitetsresultat*, ingen påstått generell strukturklassifikasjon.

Bruk derfor matematisk differensierende funksjon
```
chi(s)=(-1)^{popcount(s)}.
E_R[chi]=17/65=119/455,
E_S[chi]=-9/455,
Delta=128/455,
TV(P_R,P_S)=64/455≈0.14065934.
```
Denne observablen bruker seks allerede definerte PARVISE forskjeller. En sjetteordens statistisk samvirkeform betyr ikke at det er innført en fundamental seksveisrelasjon.

## 3. DER: Uavhengig bitfeil gir nøyaktig sjette potens, ikke bare et anslag
Anta 6 uavhengige feilflipp med sannsynlighet q på hver av de seks relasjonsbitene. Sannsynlighetskanalen `T_q` sender ren Walsh-paritetskomponent til
```
P_R^q(s)-P_S^q(s)
 = (2/455)(1-2q)^6 (-1)^{popcount(s)}.
Delta_chi(q) = (128/455)(1-2q)^6.
TV(P_R^q,P_S^q)=(64/455)|1-2q|^6.
```
Dette er bekreftet med eksakt Fraction aritmetikk på alle 64 utfall ved q∈{0,1/10,1/4,1/2,3/4}. Ved q=1/2 blir begge utfallsfordelingene identiske/uniforme, men de underliggende grafene er ikke isomorfe.

**Viktig kontrast:** En felles, samtidig flip av alle seks bits bevarer `chi` fordi 6 er partall. Under tilfeldig felles full-komplementering er histogramdifferansen invariant; under seks uavhengige bitflipp attenueres den. Ikke erklær uavhengighet universelt bra eller dårlig: det er valgte forskjell og feilmekanisme som avgjør.

### Prøveøkonomi under eksplisitte sterke antakelser
Med feilfri, uavhengig ny uniform firetuple for hvert forsøk og kjente grafer, er `P_R(chi=+1)=41/65`, `P_S(chi=+1)=223/455`. Bayes-optimal klassifikasjon ut fra bare n paritetsutfall og like a priori sannsynligheter har feil
`E_n=(1/2)Σ_(j=0)^n min[Bin(n,41/65)_j,Bin(n,223/455)_j]`.
Minste heltall med `E_n<=.05` er **n=133**, kontrollert ved eksakt formel med flyttalls-evaluering.

Som sammenligning: Et uniformt valgt fireutvalg inneholder K4 i rook med sannsynlighet `8/1820=2/455` og aldri i Shrikhande. En klassifikator som svarer rook hvis den finner K4 og ellers Shrikhande trenger **523** uavhengige utvalg for Bayes-feil ≤.05, og **681** for minst 95 % treff under rook-hypotesen. Dette er ikke en fysisk kostnads- eller energipåstand; alle utvalg antas å kunne resettes og leses korrekt.

Ved bare tilfeldig UTSLETTING av eksisterende kanter, hver med sannsynlighet q, kan ingen falsk K4 oppstå i Shrikhande. Rooks åtte K4 deler ikke noen kanter (rad-/kolonneklikker), så de overlever som komplette vitner uavhengig med sannsynlighet `(1-q)^6` hver. Hvis alle åtte kan inspiseres:
`P(detekter minst én|rook)=1-[1-(1-q)^6]^8`, for q=.1 lik `0.997676651956`. Dette er en annen feilmålemodell enn symmetrisk bit-flip; bland dem ikke.

## 4. Gjentatt fargeraffinering: sammenfall kontra felles proveniens
Alle k-tuple starter med sin **matematiske**, relasjonelle type (likhets-/naboskapsmønster på alle k par), og den felles paletten bygges på begge grafer.

**Standard/oblivious 3-WL:** Bevar for hvert av tuplekoordinatene *separat* multiset av farger fra substitusjon av denne koordinaten med alle mulige w. Initialt 15 farger på 16³ ordnede tripler per graf. Etter en iterasjon: fortsatt 15 globalt og identiske fargehistogrammer. Ingen av de første klassene deles, så dette er stabilt for alle videre runder. Denne valgte 3-WL-protokollen kan ikke skille grafene.

**Korrelert/folklore 3-FWL:** For hvert valg av SAMME w behold den koblede trippelen av de tre substitusjonsfargene, og ta så multiset av disse koblede triplene. Med nøyaktig samme initiale 15 farger: etter én iterasjon 23 globale farger, og ulike fargehistogrammer (15 ulike farger på rook, 22 på Shrikhande). Dermed er grafene skjelnelige.

Dette er en **viktig terminologisk forskjell**. Standard k-WL og folklore k-FWL bruker forskjellige aggregater; den siste er på dette nivået sterkere (k-FWL tilsvarer i diskrimineringskraft omtrent (k+1)-WL i vanlig konvensjon). Ikke skriv «3-WL skiller» – det er feil her. Standard 3-WL feiler; korrelert 3-FWL skiller.

Geometrisk kilde til skjelningen: velg en TRIANGEL (a,b,c), og spør om det finnes samme fjerde w koblet til ALLE tre. Alle 32 trekanter i rook har **én** slik fullfører (den fjerde på rad/kolonne); alle 32 i Shrikhande har **ingen**. En koordinatvis multiset-oppdatering mister bindingen til at de tre påvirkningene kom fra SAMME w. En paret substitusjon bevarer nettopp den proveniensen.

**NEG:** Mer iterasjon av en uendret skjelnegrammatikk garanterer ikke finere relevant individuasjon; beholder man ikke samvirkenes felles opphav, kan alle iterasjoner være blinde. Å legge til koordinert proveniens er en faktisk utvidelse av den matematiske relasjonen, ikke gratis læring fra ingenting. Ingen predefinert observatør behøves for den matematiske forskjellen.

## 5. Åpent generativt spørsmål
Begge grafer, bittyper, fargemeldinger, grammatikken for korrelert aggregering og hvilken forskjell som teller som vellykket, er GITT i REP. Utledningen genererer IKKE spontan fysisk probing, et subjekt, naturlige lokale klokker eller GTRCMs atomos. Neste forsøk: kan gjentatte operative konsekvenser stabilisere *egen* sensitivitet for at flere meldinger har samme kilde, uten at dette allerede er kodet som en felles variabel i oppdateringsregelen? Kan feilkildeproveniens være selvtilgjengelig uten passiv utvendig avleser? Skill en formelt sterkere algoritme fra generativt oppstått prøverepertoar.

## Etterprøvbarhet og kilder
`experiments/differentiation_2026_10_22/tuva_relational_parity_and_fwl.py`: uttømmende Python standardbibliotek, lokale PASS (inkludert 64 mønstre, 63 egentlige kantmarginaler, eksakte støykanaler og begge 3-tuple-algoritmer). GitHub Actions ikke verifisert.
- Forskjell standard k-WL versus folklore k-FWL: https://par.nsf.gov/servlets/purl/10299993
- 3-WL-svikt for dette grafparet: https://openreview.net/pdf?id=5cAI0qXxyv
- 4-klikkforskjell og strukturelt sterkere prøver: https://proceedings.neurips.cc/paper/2021/file/157792e4abb490f99dbd738483e0d2d4-Supplemental.pdf

## ETTERKONTROLL: Generelt endelig teorem for sterk regularitet (DER)

Den rene paritetsforskjellen er ikke bare et spesielt maskinresultat for disse to grafene. La G,H være to **enkle sterkt regulære grafer med samme** parametere `(v,k,lambda,mu)`. Velg ordnet firetuple av fire *distinkte* elementer. For ethvert merket kantkrav F som er en **ekte delmengde** av de seks mulige parene, er antallet injektive realiseringer av F bestemt bare av `(v,k,lambda,mu)`.

**Bevis ved de ti mulige isomorfitypene av F med 0 til 5 påkrevde kanter:** Skriv `(v)_4=v(v-1)(v-2)(v-3)`. Antall merkede injektive realiseringer av hvert representativt F:
```
ingen kanter:          (v)_4
én kant:              v k (v-2)(v-3)
to tilstøtende:       v k (k-1)(v-3)
to disjunkte:         v k (v k - 4 k + 2)
triangel + isolert:   v k lambda (v-3)
vei P4:               v k ((k-1)^2 - lambda)
3-stjerne:            v k (k-1)(k-2)
triangel + hale:      v k lambda (k-2)
fire-syklus C4:       v k lambda(lambda-1) + v(v-k-1)mu(mu-1)
diamant K4 minus kant: v k lambda(lambda-1).
```
Disse følger ved å velge et ordnet kantpar, eventuelt felles nabo(er), andre distinkte naboer og et fjerde element. En 4-syklus telles via de to motsatte elementene og deres felles naboer. Selv om de opplistede representative maskene har forskjellig merking, har alle isomorfe kantkrav samme antall realiseringer ved ommerking av de fire tupleposisjonene. Alle ti uttrykkene er eksakt kontrollert mot tellingene for rook og Shrikhande; eksempel (v,k,lambda,mu)=(16,6,2,2): P4=2208, C4=480, diamant=192 positive realiseringer i **begge**.

Den eneste ikke nødvendigvis parameterbestemte positive kantkravstypen er hele `K4`, med `24·#K4(G)` ordnede realiseringer. Skriv `D=24(#K4(G)-#K4(H))`. For et **eksakt** seksbitsmønster s med `|s|` tilstedeværende kanter bruker vi inklusjon–eksklusjon over de `6-|s|` kantene som skal være fraværende. Alle egentlige positive delkrav kanselleres mellom G og H; bare full `K4` gir et gjenstående ledd. Dermed:
```
Count_G(s)-Count_H(s) = D · (-1)^(6-|s|).
P_G(s)-P_H(s) = D/(v)_4 · (-1)^(6-|s|).
```
For rook minus Shrikhande: `D=24·8=192`, og siden 6 er partall får vi `192(-1)^|s|`, akkurat som i kontrollprogrammet.

**Presis tolkning:** Innen *denne kategorien av sterkt regulære grafer med faste parametere*, er hele forskjellen mellom induserte fire-elementsmønsterfordelinger én-dimensjonal og kontrollert av forskjellen i `#K4`. Dette innebærer **ikke** at to SRG-er med samme K4 må være isomorfe eller at andre/fem-elementsmønstre ikke kan skille dem. Det er et bevist, kategoriavgrenset matematisk resultat. Det gir heller ingen automatisk fysisk skjelneprotokoll.

**Korreksjons-/proveniensregel:** Dette beviset er etterfølgende arbeid etter den empiriske 64-mask-tellingen; den tidligere opptellingen bevares. Den kjente sterke regulariteten og inklusjon–eksklusjon er etablerte matematiske teknikker, ikke en påstand om ny grunnmatematikk.

## ETTERKONTROLL 2: Lukket prøverepertoar kan ikke lære fram en umulig skjelning (betinget NEG/DER)

La G,H være to definerte matematiske organiseringer, og la `A` være et **fast, begrenset** repertoar av lovlige tester. Anta den sterke betingelsen at for hver mulig tilgjengelig prøvehistorie h og enhver lovlig valgt handling a∈A har de to organiseringene *samme* betingede fordeling av neste prøveresultat:
```
P_G(Y_next=y | h,a) = P_H(Y_next=y | h,a)
```
for alle h,a,y. En adaptiv algoritme velger neste test utelukkende fra tilgjengelig h, eventuelt med egen randomisering som har samme regel i begge regimer.

**DER ved induksjon på testlengde:** Tom historie har samme fordeling. Hvis historiefordelingene er like etter n prøver, er også policyens fordeling over neste handling lik. Ved antatt lik betinget respons blir den nye historiefordelingen lik ved n+1. Dermed er samtlige endelige transkriptfordelinger identiske. Ingen beslutningsregel som bare ser disse transkriptene kan skille G fra H bedre enn forutgående informasjon tillater.

Dette er et klassisk *indistinguishability/data-processing*-argument, ikke en ny ontologisk lov. Det **krever** betinget likhet etter alle mulige tidligere intervensjoner; likhet av én enkelt statisk statistikk er ikke nok til dette no-go-resultatet. Standard 3-WL-ekvivalens viser at *gjentatt anvendelse av akkurat den definerte raffineringsregelen* ikke skiller dette paret. Man kan ikke herfra utlede at **alle** adaptive tester er utilstrekkelige: korrelert 3-FWL og firekantsparitet er eksplisitte moteksempler når repertoaret utvides.

**OPERATIV grense:** Hvis en prosess faktisk *genererer* en ny sensitivitet for felles proveniens, har den utvidet sitt operative testrepertoar. Hvis den bare gjentar det opprinnelige, har den ikke. Den matematiske forskjellen mellom G og H har i begge tilfeller allerede matematisk status. Spørsmålet som står igjen for GTRCM er **hvordan** en slik utvidelse selv blir en genererbar videreføring uten at høyereordens aggregasjonen er en innført primitiv.

### Støyens ekstra prøveøkonomiske konsekvens
Ved feilrate q og uavhengige avlesninger av de seks kantene er paritetsutfallet Bernoulli med parametre:
```
p_R(q) = [1+(17/65)(1-2q)^6]/2
p_S(q) = [1-(9/455)(1-2q)^6]/2.
```
Differansen i parametre er `(64/455)(1-2q)^6`. For q nær 1/2, hvor begge sannsynligheter nærmer seg 1/2, skalerer per-prøveinformasjonen kvadratisk med differansen, altså som `(1-2q)^12`. Dermed må antall uavhengige prøver ved fast ønsket feilnivå typisk vokse omtrent som `|1-2q|^-12`, selv om den *algebraiske differensen* bare dempes med sjette potens. Dette er en asymptotisk, protokollavhengig prøvekostnad, ingen universell informasjonslov.
