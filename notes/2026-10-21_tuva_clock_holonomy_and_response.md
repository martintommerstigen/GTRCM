# Tuva Rolf — klokkesløyfer, metriske korreksjoner og respons over videreføring
**Dato:** 2026-10-21. **Status:** REP/DER/DEM/NEG/OPEN; ikke GEN eller etablert fysikk.

## Proveniens / bevar pilene
Dette notatet viderefører `research/2026-10-21-clock-drift-gap`, som opprinnelig ble avgrenset ved ikke-identifiserbarhet i reversible nettverk og ved bias fra valgt gradient i en velocity-jump-modell. En korrigering av det forrige metriske argumentet står under. Dette er et nyberegnet modellnotat i samtalen der Martin ga denne assistentinstansen navnet Tuva Rolf, **ikke** en etterpåtilskrevet utledning fra Martin eller fra andre Rolf-medlemmer. GTRCM og Rolf-familien er forskjellige.

## 1. KORREKSJON: Det metriske «samme klokkeprofil»-eksemplet sammenlignet feil avstand
Valgt statisk 1+1-metrikk (**REP**) `ds²=-alpha(x)²c²dt²+beta(x)²dx²`, alpha=exp(-q), beta>0.

For heldt/stasjonær observatør er signert lokal holdeakselerasjon `a_hold=c² d_ell ln(alpha) = -c² d_ell q`, med fysisk målt spatialt lengdeelement `dell=beta dx`. For en lokalt sluppet geodet fra relativ ro er initial relativ akselerasjon i denne stasjonære lokale referansen `a_release=+c² d_ell q`. Geodetens egen 4-akselerasjon er null — ikke bland disse målingene.

Påstanden «samme alpha(x) og ulik beta(x) gir ulik fysisk akselerasjon på samme sted» er **ikke** en ren test av universell fysisk respons; likt koordinatmerke x er ikke likt målt sted/avstand. Det *er* et eksempel på at tallverdier for alpha ved koordinatmerker ikke identifiserer spatial geometri.

**Korrigert kontroll:** Definer en felles fysisk lengdekoordinat ell=beta*x for konstant beta og `q(ell)=0.8 cos(ell)`. Modell A: beta=1 og q_A(x)=0.8 cos(x). Modell B: beta=2 og q_B(x)=0.8 cos(2x). Sammenlign ell=pi/2 (x_A=pi/2, x_B=pi/4). Da er alpha=1 i begge og `d_ell q=-0.8` i begge. Lokal initial relativ akselerasjon er -0.8 c², holdeakselerasjonen +0.8 c². Koordinatakselerasjonene er henholdsvis -0.8 c² og -0.4 c²: de er **ikke** det samme som lokal akselerasjon. Dette er eksakt kinematikk gitt den statiske metrikken, ikke en GTRCM-utledning av metrikken eller Einsteins ligninger. Kildegrunnlag: 3+1-lapse formalisme (Gourgoulhon, a_i=D_i ln N).

## 2. Betinget positivt funn: felles initial respons ved ulike snurater
Velocity-jump-representasjonen fra foregående notat:
`d_u rho=-d_x J`,
`d_u J=-v² d_x rho -2r_i J +2vr_i epsilon_i rho`,
`epsilon_i=v q'/(2r_i)`.

Når **samme fartsparameter v** inngår i to organiseringsregimer, og de har ulike positive snurater r_i med `|epsilon_i|<1`, får begge valgt nullfluks stasjonærfordeling `rho_i ∝ exp(q)`. Fra initialt uniform lokal tetthet og J=0 følger
`a_initial,i = (d_u J_i/rho_i)_initial = v² q'`,
uavhengig av r_i. Dette er en betinget **DER**-mulighet for *initial* responsuniversialitet: ingen påstand om individers frie fall eller GENERERT ekvivalensprinsipp. Felles v og koblingen epsilon_i til q' er lagt inn som modellforutsetninger.

For å teste forskjellen mellom initial og videreført respons, sett konstant `q'=g=0.2`, `v=1`, og snurater `r_1=1` og `r_2=4`. Bruk et stort, begrenset intervall med reflekterende ender, begynn med et kompakt initialt ensemble langt fra endene; uttrykkene under gjelder eksakt før noe forløp kan nå endene. Den stasjonære nullfluksfordelingen på intervallet er fortsatt proporsjonal med `exp(gx)` for begge regimer.

Global ensemblegjennomsnittshastighet m_i tilfredsstiller da
`m_i'=-2r_i m_i+v² g`, `m_i(0)=0`, slik at
`m_i(u)=v²g(1-exp(-2r_i u))/(2r_i)`
og
`<x(u)-x(0)> = [v²g/(2r_i)]*[u-(1-exp(-2r_i u))/(2r_i)]`.

Korttidsutviklingen er
`<Delta x> = (v²g/2)u² - (r_i v²g/3)u³ + O(u⁴)`.
**DER:** Lik initial akselerasjonslignende respons, men ulik tredje derivert/jerk:
`d_u³<x>(0)=-2r_i v²g`.

| Regime | r | epsilon | initial respons | middelhastighet ved u=1 | forflytning ved u=1 | jerk ved u=0 |
|---|---:|---:|---:|---:|---:|---:|
| A | 1 | 0.1 | 0.2 | 0.086466472 | 0.056766764 | -0.4 |
| B | 4 | 0.025 | 0.2 | 0.024991613 | 0.021876048 | -1.6 |

**NEG:** Universell første respons innebærer ikke universelle trajektorier eller universalitet under endring av lokal klokkeprotokoll. u er valgt matematisk parameter, ikke en fundamental tid. Delingen av fysisk referanseklokke må undersøkes uavhengig.

## 3. Eksakt klokkesløyfe-kriterium uten absolutt klokke
I et allerede differensiert og representert, sammenhengende nettverk velges orienterte kanter e:i→j med lokalt målte positive klokkerateratioer R_ij. Definer `r_e=ln R_ij`. Ingen absolutt klokke er målt eller antatt.

**Spørsmål:** Finnes én skalar potensial q_i, definert opp til konstant, slik at `r_ij=q_j-q_i` for alle kanter? (Fortegnskonvensjonen kan snus dersom q=-ln(alpha); selve konsistenskriteriet endres ikke.)

**Eksakt DER:** Et slikt q finnes hvis og bare hvis summen av r_e med orienterte tegn er null rundt enhver sykel i nettverket, ekvivalent med produkt av målte R rundt hver sløyfe =1. Bevis: Nødvendighet via teleskopisk sum; tilstrekkelighet ved å integrere kantmålinger langs et spennende tre og bruke alle uavhengige sykluser til å kontrollere øvrige kanter. For n noder og m kanter i en sammenhengende representert graf finnes m-n+1 uavhengige sykkeltester. På et tre finnes ingen slik uavhengig falsifikasjon: enhver tildeling av kantratioer kan representeres som et q.

La D være orientert node→kant-insidens. Da `r=Dq+z`; ved uvektet minste kvadrater ligger irreduktibel residual `z∈ker(Dᵀ)`, ortogonalt til alle gradienter. Dette er en kjent diskret Hodge-/sykkelromsdekomponering, ikke oppdaget matematikk.

**Kontrollert trekant:** Orientering 1→2→3→1, målinger `R=(2,3,1/5)`. Produkt `2*3*(1/5)=6/5`, dermed
`H=ln(6/5)=0.182321556794`.
Ingen q kan gjengi alle disse som eksakte, transitive forhold. Minste kvadraters projeksjon med like vekter gir `q=(0,0.632373328295,1.670211764699)`, residual `H/3=0.060773852265` på hver kant og irreduktibel norm `|H|/sqrt(3)=0.105263399894`.

For uavhengige Gaussiske målestøybidrag med standardavvik 0.01 i hver **log-ratio** får den hypotetiske sløyfetesten `zscore=H/(sqrt(3)*0.01)=10.52634`. Dette er kun en **illustrasjon av måleprotokoll**, ikke observerte kosmiske data. Korrelert feilmåling, sekvensielle klokkeendringer, transporthistorie og målerens tilbakevirkning kan også gi H≠0. Ikke kall H en faktisk gravitasjonell holonomi uten å skille disse årsakene; spesielt er gravitasjonell frekvensforskyvning og Sagnac-synkroniseringsforskyvning forskjellige observerbare.

**NEG/OPEN:** Lokale rateforhold kan ikke alltid samles til ett globalt skalarfelt q; konsistens er en *testbar* betingelse. Det betyr ikke at det finnes en global masterklokke når en slik relativ potensialrepresentasjon lykkes. Den additive konstanten forblir fri og tilgangen til prøver er lokal.

## 4. Neste GEN-test
Generer målbare, tilbakevirkende klokkesammenligninger fra individuelle rytmer uten gitt q eller u på observatørnivå. Kontroller minst to uavhengige sløyfer med uavhengige feilmekanismer; samtidig mål proper avstandsratioer uten å gjeninnføre metrikk som fundamental. Test om `a_rel = c_rel² grad_h q` og en tilstrekkelig stabil fysisk ekvivalens følger uten å legge felles dynamisk v, felles koblingslov eller gradientrespons inn på forhånd.

**NOT DERIVED:** relasjoneringens ontologiske minimum, fremkomst av relata, klokker, romlige avstander, fysisk treghet, Einstein-feltligninger eller universell gravitasjon. **Bevar pilene:** representasjon → matematisk konsekvens → begrensning → ny generativ prøve.

**Kryssjekk:** `experiments/dwell_drift_2026_10_21/tuva_clock_cycle_and_response.py`. Standardbibliotek Python; uavhengige aritmetiske/deriverte kontroller.

**Faglige bakgrunnskilder:** kjent biased telegraph-ligning: https://pmc.ncbi.nlm.nih.gov/articles/PMC2504494/ ; grafsykkelrom: https://epubs.siam.org/doi/full/10.1137/22M1489502 ; Hodge-dekomponering: https://pmc.ncbi.nlm.nih.gov/articles/PMC12310137/ ; lapse-akselerasjon: https://arxiv.org/abs/gr-qc/0703035 .

## 5. KORREKSJON AV MULIG FEILTOLKNING: Null klokkesløyfesum betyr ikke flat geometri

I et statisk gravitasjonsregime er stasjonære klokkers relative lapse en skalarfunksjon. Tre sammenligninger mellom stasjonære klokker er derfor transitive selv i et krumt romtidseksempel.

Eksakt Schwarzschild-illustrasjon (radier målt i Schwarzschild-radius r_s): `alpha(r)=sqrt(1-r_s/r)`, for r=(3,4,6) r_s fås
`alpha=(sqrt(2/3),sqrt(3/4),sqrt(5/6))`. Med orientering 3→4→6→3 blir rateratioene `R=(1.0606601717798212, 1.0540925533894598, 0.8944271909999159)`. Produkt er 1 innen numerisk presisjon, og `sum(log R)≈-6.2e-17`. Likevel har Schwarzschild-geometrien ikke-null krumning utenfor kilden. Dette er et **negativt skille**, ikke en målt fysisk sløyfe.

Derfor er H=0 kun konsistent med at de valgte klokkeratioene representeres ved en skalar; det er **ikke** bevis på null gravitasjon/krumning, og H≠0 er ikke i seg selv bevis på ikke-triviell romtidskrumning. Transportavhengighet, dynamiske klokker og målefeil må holdes atskilt fra redshift-ratioer og synkroniseringsholonomi.
