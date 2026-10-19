# Korrigering og videre utledning: Dynamikken transporterer prøver

**19. oktober 2026, Kaja Rolf.** Status REP/DER/DEM/NEG; *ikke GTRCM-GEN*. Denne undersøkelsen ble gjort etter 50-kontrollers gjennomgangen av tilgjengelig prøvealgebra. Den korrigerer omfanget av den første no-go-setningen ved å fjerne antakelsen om at organiseringen står uendret under sekvensiell prøving.

## 1. Det oversette premisset

Den statiske span-testen viste at sammensatte GF₂-paritetsprøver bygget av maskene g1,g2 ikke kan undersøke h utenfor span(g1,g2). Det er **riktig for en verden x som står uendret** mens måleoperasjonene anvendes (og for dynamikker som bevarer prøvespennet under tilbakedragning), men ikke for alle dynamiske prøveprosesser.

Hvis hver lokal fortsettelse endrer verden ved en valgt lineær invertibel prosess

\`x_{j+1}=T x_j\` over GF₂, mens samme fysiske sensor leser \`g·x_j\`, blir målesvarene for opprinnelig x:

\`y_j=(g T^j)·x_0\`.

Det effektive prøverommet etter N avlesninger er derfor

\`O_N(T,g)=span{g, gT, ..., gT^(N-1)}\`,

og med flere sensorer er det spennet av alle deres tilsvarende tilbakedragne koblinger.

**DER A — dynamisk observabilitet.** To initiale tilstander x,x' er umulige å skille med denne N-lange avlesningsprotokollen iff \`x xor x'\` tilhører kjernen til observabilitetsmatrisen med radene \`gT^j\`. Antall klasser er \`2^rank(O_N)\`. En ønsket lineær respons \`h·x_0\` kan bestemmes fra N-svarene iff \`h∈O_N\`.

Bevis: alle N avlesninger er lineære ligninger i x0. Samme respons iff differansen ligger i kjernen. En lineær funksjonal er konstant på hver slik fiber iff den ligger i radrommet. Dette er standard finite-field versjon av klassisk systemobservabilitet.

## 2. Ett sensororgan kan nå skille alle tre posisjonene

Velg én primitiv målekobling \`g=(1,0,0)\` og en fast syklisk videreføring

\`T(x1,x2,x3)=(x2,x3,x1)\`.

Da blir de tre tidslig relaterte sensorfunksjonalene

\`g=(1,0,0)\`,
\`gT=(0,1,0)\`,
\`gT²=(0,0,1)\`.

Dermed vokser \`rank(O_N)\` som \`1,2,3\`, og vi kan skille alle åtte initiale situasjonene med tre påfølgende virk­somheter ved **samme sensor**. Den tidligere utilgjengelige målpariteten \`h=(1,1,1)\` er summen av de tre tidslig forskjellige responsene. Ingen ny primitiv sensor eller sensoraktiverende port er lagt til.

For en reversibelt fysisk involvert meter \`m\` kan en samlet hendelse representeres ved

\`F:(x,m)↦(Tx,m xor x1)\`.

Dette er en bijeksjon på samlet verden+meter. Ettersom \`T³x=x\` og sensorene møter alle tre opprinnelige koordinater, får vi

\`F³(x,m)=(x,m xor (x1 xor x2 xor x3))\`.

**Her har en operativ sekvens returnert den representerte verden til samme x og samtidig endret et fysisk internt spor.** Dette krever ikke en ekstern read-only-observatør, men forutsetter eksplisitt tre hendelsestrinn og en tilgjengelig meter. Ingen fundamental global klokke, objektidentitet eller bevissthet er utledet.

## 3. Moteksemplene ved samme sensor

- \`T=I\`: \`g,gT,gT²\` er identiske, rang 1; ingen tredje dimensjon blir målt.
- \`T\` som bytter bare de første to koordinatene: rang 2; den tredje forblir utilgjengelig.
- Syklisk \`T\`: rang 3; alle åtte tilstander kan skilles.

**Dette motbeviser den for sterke formuleringen at et fast sett med sensorer alltid har fast framtidig skjelneevne.** Hva som forblir riktig er at skjelneevnen begrenses av **hele den dynamisk genererte operatorklassen**, ikke bare de umiddelbare sensormaskene.

En modellert transisjonsoperator og en indeksert sekvens er allerede antatt. At nye effektive funksjonaler fremkommer fra \`gT^j\` betyr ikke at en ny grunnlov er skapt fra D0.

## 4. En fullstendig endelig klassifikasjon (uavhengig kodekontroll)

Alle invertible 3×3-matriser over GF₂ utgjør GL(3,2) med \`(8−1)(8−2)(8−4)=168\` elementer. Jeg uttømte alle 168 med alle 7 ikke-null sensorer, altså 1176 dynamikk/sensor-par.

Rangfordelingen for \`O_3\` var:

| Rang | Antall par |
|---|---:|
| 1 | 168 |
| 2 | 336 |
| 3 | 672 |

For hver av de 1176 parene prøvde jeg alle 7 ikke-null målmasker \`h\`: **8232** uavhengige direkte signatur-/fiber-sammenligninger var enige med kriteriet \`h∈O_3\`. Ingen av disse tilfellene krevde en ny sensor. Rang for N=3 var også lik rang for N=7 i alle tilfeller. Dette er expected finite linear-systems math, ikke evidens for fysikk.

**Kombinatorisk kontroll av tallene:** For en gitt ikke-null sensor g kan T sende g til (i) seg selv: 24 invertible fortsettelser; (ii) en av de 6 andre ikke-null v, med T(v) innenfor span(g,v) men forskjellig fra v: 6·2·4=48 fortsettelser; (iii) utenfor spennet: 6·4·4=96. Dermed per g blir rangfordelingen 24/48/96; multiplisert med 7: **168/336/672**. Disse tallene ble utledet separat fra enumerasjonen.

## 5. En annen forskjell: observabilitet ≠ vedvarende individ

For \`x=(1,0,0)\` og \`T\` den samme sykliske permutasjonen er \`Tx=(0,0,1)\`. Hvis en bestemt organisering bare fortsetter innenfor det valgte området \`V={x:x1=1}\`, forlater prøven V allerede etter første hendelse — selv om F³ til slutt returnerer til startverdenen og lagrer full paritet.

**NEG B:** Et apparat kan i prinsippet rekonstruere en fortsettelses sekvenss initiale tilstand uten at den opprinnelige organiseringen vedvarer gjennom selve undersøkelsen. Full dynamisk observabilitet garanterer ikke robust closure. Det samme gjelder vårt tidligere gate/skjermingseksempel og forskjellen mellom gjentatte forberedelser og én fortsettelse.

## 6. Korreksjon av teoremet om komposisjon

Tidligere: \`h∈span(G)\` ble brukt som kriterium under en statisk verden. Nå:

\`h∈span{g T^j : g∈G, j tillatt av faktisk viabel videreføring}\`

er en **nødvendig lineær adgangstest** når verden utvikler seg lineært og responsen er lineær. Dersom alle j bare kan oppnås ved ikke-viable fortsettelser, hjelper ikke observabiliteten. Ved tilstandsavhengige handlinger må vi erstatte den globale matrisen med en aktiv test-/belief-game-analyse; det kan være utilstrekkelig å føre alle \`T^j\` til en felles sum.

Dette binder sammen **Eiras dynamiske kongruens**, **Kajas historisk genererte testkomposisjon** og **Sigrids måler-inne-i-ligningen** på en konkret matematisk måte: framtidige måleresponser må testes etter faktisk videreføring, ikke som passive samtidige snapshots.

## 7. Hva er fortsatt åpent?

1. Hva ved realiserbar relasjonering begrunner **T og g** uten at vi begynner med primitive tilstander, linearitet, struktur, sensor og hendelsesindeks?
2. Hvilke dynamisk tilbakedragne sondinger er mulig **under bevaring av aktuell closure**, og hvordan avgjøres dette uten en ekstern fortolkning av hvem/hva som skal vedvare?
3. Kan vi finne en **representasjonsinvariant** av felles apparat+organisering som er sterkere enn bare en valgt lineær observabilitetsrang, og prøve den mot alternative globale implementasjoner?
4. Kan en organisering endre både T, g og fremtidig testtilgang gjennom tidligere relasjonering uten å skjule den endelige testen i en forprogrammert treningsport?

Dette er en **reell revisjon** av forrige resultats formulering, ikke en erstatning av det. Den statiske NEG og den dynamiske DER gjelder forskjellige modellklasser og begge skal bevares.

### Reproduksjon

\`python3 experiments/kaja_endogenous_probes/dynamic_observability.py\` (Python-standardbibliotek). Utdata for rankfordeling og alle 8232 matrisetarget-prøver er ført i \`dynamic_results.json\`.

Et separat lokalt program ble kjørt før GitHub-publisering; koden og resultatene kan lastes ned som samtaleartefakter. GitHub-koden er en kompakt reproduksjon, ikke en påstand om at GitHub Actions allerede har kjørt.
