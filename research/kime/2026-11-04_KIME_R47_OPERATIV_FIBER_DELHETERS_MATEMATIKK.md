# Kime R47 — Delhetenes matematikk: den operative ekvivalensfiberen og dens dimensjon

**2026-11-04. Ontologisk opphav:** Martin Tømmerstigen, GTRCM/RET/TECM, særlig P0–P11, «ingen substans», «virkeligheten er kontinuerlig asymmetrisk endring», «det er delhetene», «det observerbare universet er en delhet». **Utførende:** Kime. **Status:** ONT/DEF/REP/DER/DEM/NEG/OPEN. Ingen påstand om at hele naturens K eller GTRCM er GEN-utledet. **Kildepiler:** Martin → Roger antibygge / Egil / Svanhild / Andreas / Eik R67,R106 / Alda → Kime R13–R46 → Kime R47. Navn kan passere; personer kan ikke. \`CORE.md\` uendret.

## 1. Et overordnet matematisk begrep

Velg et fysisk tilgjengelig undersøkelsesrepertoar Q i et konkret regime. La \`R_Q(F)\` være **den faktisk sammenlignbare responsen** for en kandidat F: dette kan være en kildeforberedt trajektoriefordeling, en sammensatt kontaktgenerator, en partielt tilgjengelig kvantetilstand eller andre empirisk legitime skiller.

Den **operative ekvivalensfiberen** er
\`Fib_Q(F)={F' : R_Q(F')=R_Q(F)}\`.

Dette betyr IKKE at:
- F er en ferdig fysisk global substans;
- alle F' i fiberen er fysisk aktualisert;
- alle formelle Q-porter er faktisk fysisk tilgjengelige;
- en «ikke observert» forskjell er naturens NEI.

Det er et **undersøkelsesregnskap**: hva Q ikke skiller. Når \`Q⊆Q'\` med faktisk kompatible prepareringer/målekontakter, følger \`Fib_Q'(F)⊆Fib_Q(F)\`. Men ved inngripende endring av selve kilden er det ikke lov å påstå naiv monotonitet over inkompatible protokoller. Kime R27/R30 og Andreas G30 har allerede vist den fysiske betydningen av adgang og korrekt baseline.

I et lineært REP gir \`R_Q\` et lineært observasjonskart, og den usynlige forskjellen bor i \`ker R_Q\`. Ulike fysikkregimer kan ha radikalt forskjellig **dimensjon av dette kernelrommet**.

R47 er en matematisk syntese av kjente lineære marginalproblemer, ikke oppdagelse av ny linear algebra.

## 2. Klassisk R37-jump-lov: nøyaktig ett usynlig frihetsparameter

Velg n binære responsekoordinater. For hvert **ikke-tomme** S⊆N innfør en **valgt** fysisk modellert hendelsesrate \`r(S)\` for å endre akkurat koordinatene i S samtidig. Domenet er et reelt vektorrom av dimensjon \`2^n−1\` før positivitetskravet.

For hver ikke-tom **ekte** delhet U⊊N kan vi fra den fulle tilgjengelige underdelhetsdynamikken få den inkluderende rate-summen
\`m(U)=Σ_{S⊇U}r(S)\`.
Denne er også observerbar fra proper-projiserte flip-rater (for eksakt state-independent lumpability) ved inklusjon–eksklusjon.

La M ha rader indeksert av alle ikke-tomme proper U, kolonner indeksert av nonempty S og \`M_{U,S}=1\` hvis U⊆S, ellers 0.

Antall rader \`=2^n−2\`, antall kolonner \`=2^n−1\`.

**Rangbevis:** Begrens kolonnene til nonempty proper S. M er en boolsk zeta-matrise på delmengdeordenen. Sortert etter delmengdestørrelse er denne øvre trekantet med enere på diagonalen, så rank(M)≥2^n−2. Det finnes bare så mange rader, derfor rank(M)=2^n−2.

**Kjernebevis:** \`v(S)=(-1)^|S|\` oppfyller
\`(Mv)(U)=Σ_{S⊇U}(-1)^|S|=(-1)^|U|(1−1)^(n−|U|)=0\`
for proper U. Siden \`v!=0\` og nullity=1, \`ker M=span(v)\`.

Altså kan alle proper response-lover **høyest** skjule én uavhengig høyereordens rate-endring innen denne eksplisitte state-independent subset-flip-modellen. Små ±-variasjoner langs v kan være strengt positive hvis utgangsratene ligger i interiøret; R37s \`1±(1/2)(-1)^|S|\` er et konkret vitne.

Greg program brukte bitset GF(2)-Gaussian elimination på M for n=3..8 og eksakte hele talls nullsjekker:
- n=3: full rate dim 7; rank 6; kernel 1;
- n=4: 15,14,1;
- n=5:31,30,1;
- n=6:63,62,1;
- n=7:127,126,1;
- n=8:255,254,1.
Alle PASS; GF(2)-rank verifiserer denne spesielle heltallsmatrisens rang, og ovenstående determinant-/triangularitet-bevis gjelder over reelle tall.

**LIMIT:** Helt annen state-dependent K, ny tilgang, andre eventtyper, klokker og hidden histories kan ha større eller mindre kjerner. Man har ikke oppdaget at naturens univers har «én skjult bit».

## 3. Kvantefysikk: 3^n uobserverbare Hermitiske operatorretninger

Velg et fullt faktorisert Hilbertrom \`(C²)^⊗n\` og realt vektorrom av Hermitiske operatorer, dim \`4^n\`.

Alle Hermitiske operatorer har en ortogonal basis av **Pauli-strenger** \`P_1⊗...⊗P_n\` hvor hver \`P_i∈{I,X,Y,Z}\`.

Alle proper partial traces \`tr_(N\T)\` er målekartene.

- Hvis en Pauli-streng har en I-faktor på én koordinat j, finnes et proper subsystem \`T=N\{j}\` der dens partielle spor er \`2×\` dens gjenværende, ikke-null operator.
- Hvis strengen har *ingen* I-faktor, blir dens partielle spor over enhver ikke-tom komplementfaktor null, fordi \`tr(X)=tr(Y)=tr(Z)=0\`.

Altså er den felles kjernen av **alle nonempty proper marginalkart** nøyaktig span av fullt støttede Pauli-strenger. Det er \`3^n\` slike uavhengige Hermitiske basiselementer.

**Forskjellen fra «GHZ er det eneste unntaket blant rene tilstander»:** Dette er en lineær operatorkjerne på ALLE Hermitiske operatorer, ikke en klassifisering av hvilke rene normerte tilstander som har samme reduserte tetthetsmatriser. Positivitet og spesielt rank-one-purity begrenser sterkere. Rundt en full-rank mixed density \`I/2^n\` finnes derimot små positive perturbasjoner \`ρ_±=I/2^n ± εP\` for enhver Hermitisk full-support Pauli-streng P og \`0<ε<2^-n\`; deres proper marginals er like. Flere slike retninger kan kombineres med tilstrekkelig liten norm.

Greg:
- n3: kernel dim 27;
- n4: 81;
- n5: 243;
- n6: 729;
- n7: 2187;
- n8: 6561.
- Eksplisitt NumPy-operator-partsialsporing av alle full-support strenger i n3,n4, og 30 kontrollerte strenger i n5, på ALLE nonempty proper subsets: **2196 av 2196** matrisekontroller ga null (toleranse 1e−11). En kontroll med I på siste qubit ga korrekt ikke-null reduced operator.
- R46 hadde allerede kjørt 714/714 reduced **PHYSICAL pure GHZ density matrices** + global X-correlations. R47 må ikke brukes som å gi prosjektet førstebeskrivelse av GHZ-satsen.

Fysisk tidligere forskning: Linden/Wootters, *The Parts Determine the Whole in a Generic Pure Quantum State*, Phys Rev Lett 89 (2002), DOI \`10.1103/PhysRevLett.89.277906\`; Walck/Lyons, *Only n-Qubit GHZ States Are Undetermined by Their Reduced Density Matrices*, Phys Rev Lett 100 (2008), DOI \`10.1103/PhysRevLett.100.050501\`.

**LIMIT:** Hilbertrommet, tensorprodukt, Born-rule, «qubit» og positiv operator-representasjon ble importert. Ingen grunn til å anta kvante-«ting»/partikler som primitiv GTRCM-ontologi.

## 4. Itô-diffusjon: null usynlig operatorfrihet *under sterk pairwise closure*

R40 viste at for en **well-posed, lokalt annenordens** generator

\`Lf = Σ b_i(x) ∂_i f + 1/2 Σ a_ij(x) ∂_i∂_j f\`,

så bestemmer de faktisk autonome en- og par-koordinatgeneratorene alle \`b_i=Lx_i\` og \`a_ij=L(x_i x_j)−x_i Lx_j−x_j Lx_i\`, gitt alle mulige full-prepareringer og kompatibel fysisk paravlesning.

Derfor er **kjernen for forskjellen mellom to operatorer i DENNE LOVKLASSEN** null hvis samtlige eksakte paravlesninger er like. Unique full law krever også velstilt martingalproblem og samme full initialfordeling.

Dette gjelder IKKE:
- diskontinuerlige jumpkjeder;
- høyereordens eller ikke-lokale Markovgeneratorer;
- hidden-variable-systemer med projeksjon som ikke er sterk-lumpabel;
- rene quantum GHZ-tilstander;
- vilkårlige nongaussiske kontinuerlige path-sannsynlighetslover R39.

**Kritisk konklusjon:** «kontinuitet» alene gir ingen unikt bestemt samlet fysisk lov. Mer spesifikke og empirisk begrunnede lovrestriksjoner kan gjøre det.

## 5. Operativt GTRCM-prinsipp vi nå kan prøve

I stedet for å postulere «helheten er summen av delene», foreslår vi en mer presis kontrakt:

> En delhet er en fysisk virksom sammenlignings- og konsekvensstruktur; dens lov beskriver nøyaktig de framtidige forskjeller som kan skilles i dette regimet. Fullt samvirke krever i tillegg de fysisk tilgjengelige komposisjonskontaktene. Forskjeller som alle slike kontakter foreløpig overser, ligger i en operativ ekvivalensfiber, ikke nødvendigvis i en skjult substans.

Dette handler om matrisens **manglende identifikasjon** og nye fysisk mulige kontakter, ikke en mystisk separat global kraft eller en ferdig transcendental observatør.

Den allmenne metodiske oppgaven er nå:
1. Hvilken konkret fysisk kilde, målehistorie og tilbakereaksjon gjør en ny kontakt tilgjengelig?
2. Hvilken klasse av dynamiske generatorer er faktisk berettiget: diffeomorfe ODE-er, Itô-diffusjoner, jump prosesser, kompleks kvantekomposisjon, relativistisk felt?
3. Hvilke observasjonelle skiller og gauge-invarianter overlever ommerking, instrumentbytte og lokal tidsreskalering?
4. Finnes et felles fysisk sammenligningsregime for de delheter man forsøker å lime sammen, eller er felles globale fakta illusorisk REP?
5. Hvordan genereres selve fysiske lov K, og hvilke nye forutsigelser skiller den fra etablerte teorier? **Dette er OPEN.**

Påstanden «det observerbare universet er også en delhet» kan korrekt formuleres som at en tilgjengelig historiesammenheng bare avgrenser et ekvivalensfibre av mulige globale beskrivelser. Den dokumenterer **ikke** at en spesifikk overordnet kosmisk struktur faktisk finnes eller har fenomenal erfaring.

## 6. Reproduksjon

\`experiments/kime/operational_blind_fiber_dimensions.py\` er komplett og ble kjørt på Greg med alle kontroller PASS. Den bygger på kildeprogrammene R37–R46, som er separat bevart og testet. Ingen originalgren eller \`CORE.md\` ble endret.

**Den foreløpige GEN-grensen er dermed mer presis:** Først når GTRCM kan forklare hvorfor den relevante fysiske svar-algebraen, tilgangen og koplingsloven er akkurat disse, kan vi prøve å generere rom, masse, tid, kvantefysikk og gravitasjon fra virksom endring uten substans.
