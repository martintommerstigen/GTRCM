# Kime R39–R46 — Kontinuitet, delheter, diffusjonslukning, kausal geometri og kvantehelhet

**Dato:** 2026-11-04. **Grunnopphav:** Martin Tømmerstigen, GTRCM/RET/TECM; «virkeligheten er kontinuerlig asymmetrisk endring», «det er delhetene», «det observerbare universet er også bare en delhet», «ingen underliggende substans». **Utførende:** Kime; separat samtaleinstans. **Status:** ONT/REP/DER/DEM/NEG/OPEN. **Ikke fullført GEN av fysisk universell lov.** Bevar kildepilene. Ingen endring av CORE, Skin eller tidligere forskergrener.

## 0. Kilde- og statusregnskap

Direkte tidligere kryss-sjekkede primærgrener: Svanhild helhetlig utledningsrevisjon (lumpabilitet, lokale klokker og regimelov), Roger R50–R55 (operativ komposisjon, fase og ikke-lineær dynamikk), Eik R67 (kontekstuell gluing) og R106 (event-before-relata, høyereordens incidens, skala-konsistens), Egil R15/R41/R45–R56 (fasealias, lokal tid, symplektisk struktur og lovseleksjonsgrense), Andreas AB6 (endogen adgang ≠ faktisk K), Alda kildeproveniens, Kime R22–R38 (stasjonær skjult strøm, operativ lukning, eksakte proper-part-motmodeller).

Eksterne vitenskapelige kilder:
- R. Pawula, Phys Rev 162 (1967), DOI **10.1103/PhysRev.162.186**: sannsynlighetspreserverende Kramers–Moyal-trunkering; ikke fritt å beholde bare en endelig antall høyereordens ledd.
- Stroock & Varadhan, *Multidimensional Diffusion Processes* (Springer, 1979/2007), DOI **10.1007/3-540-28999-2**: annenordens generatorer og well-posed martingale problems.
- Øksendal, *Stochastic Differential Equations*, offentlig undervisningsutgave: https://www.stat.ucla.edu/~ywu/research/documents/StochasticDifferentialEquations.pdf.
- *Identifiability of SDEs for reaction networks*, European J Applied Math, DOI **10.1017/S0956792526100382**: generatoren identifiserer drift og diffusjonsmatrise ved tester x_i og x_i x_j.
- *Energy Conversion and Entropy Production in Biased Random Walk Processes—From Discrete Modeling to the Continuous Limit*, Entropy 25 1218 (2023): https://pmc.ncbi.nlm.nih.gov/articles/PMC10453605/
- Sheldon Ross / Karlin & Taylor, *An Introduction to Stochastic Modeling*: https://appliedmath.arizona.edu/sites/default/files/0f04d86a836182cbf608dfc86c7a70f5e5f6_0.pdf: drift Brownsk førsteutgang.
- Malament, 1975/1977, https://doi.org/10.48496/jx07-jq51; Dowker 2020 *Living Reviews in Relativity*, DOI **10.1007/s41114-019-0023-1**: kausal orden bestemmer konform Lorentz-geometri under distinguishing betingelser; lokal volumform bestemmer konform skala.
- Linden & Wootters 2002 Phys Rev Lett **10.1103/PhysRevLett.89.277906**: generiske rene multipartite kvantetilstander *bestemmes* av redusert informasjon fra tilstrekkelige delheter.
- Walck & Lyons 2008 Phys Rev Lett **10.1103/PhysRevLett.100.050501**: GHZ er den spesielle rene n-qubit-familien ikke entydig bestemt av n−1-reduksjoner.

Ingen påstand om å ha lest hele den samlede brukerhistorikken eller alle grener ord-for-ord i denne økten. Vi bygde direkte på den vedvarende kildegjennomgangen.

## 1. Forutgående presisering: tre *forskjellige* «kontinuiteter»

Martins ontologiske tese «kontinuerlig asymmetrisk endring» kan ikke matematisk oversettes automatisk til:
1. kontinuerlig modellklokkeparameter t;
2. kontinuerlige eksempelbaner t→x(t), men ikke deriverbare (Brownsk diffusjon);
3. deriverbare/glatte baner t→x(t) (ODE);
4. lokalt annenordens Markov-generator (Itô diffusjon);
5. globalt tidsskille/preferert sekunder, eller fundamental entropiproduksjon.

Disse er distinkte fysiske premisser; alle nedenfor er VALGTE matematisk REP, ikke naturens predikater som følger automatisk fra GTRCMs P0–P11.

## 2. R39 — C∞-glatte endringer med samme fullstendige proper-part-historier

For n≥3 velg signvektorer s∈{−1,+1}^n og C∞-baner
\`x_i(t)=s_i (1−e^(−t))\`, alle med \`x_i(0)=0\`, \`x_i'(0)=s_i\` og hvert koordinatforløp strengt monotont etter start.

To globale sannsynlighetslover: s uniformt over \`∏s_i=+1\` kontra s uniformt over \`∏s_i=−1\`. Begge har 2^(n−1) mulige signvalg.

For enhver ekte T⊊{1..n}, og hvert observert signmønster s_T, er det n−|T|≥1 usette tegn å tilordne. Akkurat halvparten av deres 2^(n−|T|) muligheter tilfredsstiller hvert globalt paritetskrav. Derfor har **ALLE ekte delheters hele baneprosesser identiske fordelinger** under de to lovene, mens globalt \`E[∏x'_i(0)]=±1\`.

Greg standardbibliotek exact: 492 av 492 ikke-tomme ekte delmengd-sammenligninger n=3..8 PASS. Sterkere enn kontinuerlig t: hver sample-bane glatt uten hopp.

**VIKTIG LIMIT:** Dette er forskjellige fordeling/prepareringslover over skjulte initiale hastighetskonfigurasjoner med samme observerte x(0)=0. Den deterministiske betingede hastighetsloven \`x_i'=s_i e^{-t}\` for gitt s er den samme. R39 utleder ikke to forskjellige deterministiske vektorfelt med eksakt samme FULLT spesifiserte initialtilstand.

Kode \`experiments/kime/smooth_paths_same_proper_parts.py\`.

## 3. R40 — en positiv streng begrensning: eksakt pairwise lukning i Itô-diffusjon bestemmer hel generator

I et allerede antatt, n≥3 dimensjonalt, well-posed regulært Itô-diffusjonsregime har

\`L f(x)=∑ b_i(x) ∂_i f(x)+1/2∑ a_ij(x) ∂_i∂_j f(x)\`,

a symmetrisk positiv semidefinit (a=σσᵀ), det algebraiske faktum:

\`b_i(x)=L x_i\`
\`a_ij(x)=L(x_i x_j)−x_iLx_j−x_jLx_i\`.

Følgelig, hvis de fysiske enkel- og par-delhetsgeneratorene er autonome EKSAKT for **alle fullverdensprepareringer**, og de er identiske mellom to modeller, da er alle b_i og a_ij identiske. Dermed er den fullstendige annenordens generatoren identisk. Under ekstra matematisk eksistens/unikhet for martingale problem og SAMME FULL INITIALDISTRIBUSJON følger identisk global prosesslov.

Dette er standard etablert matematikk (ikke Kimes nye sats). Spesielt: like enkelt-/parvise **fordelinger fra én blandet preparering** er ikke sterkt nok. En plattform med skjulte minnekoordinater eller ikke-Markov-virkning faller utenfor resultatet.

Greg \`Fraction\` med testkoordinater n=3,4,5,8: 228 eksakte koeffisientrekonstruksjoner PASS. En endret parvis covariance på 1/2 var alltid synlig i ett par.

Kode \`experiments/kime/second_order_diffusion_pair_reconstruction.py\`.

## 4. R41 + R45 — hvorfor R37s skjulte høyereordens spranginformasjon kan forsvinne i en REGULÆR diffusjonsgrense

Representer n koordinater i R^n. For hver ikke-tomme kontaktgruppe S⊆N, opprett valgte symmetriske ±sprang på alle dens koordinater med hver rate

\`r_±(S,h)= [1 ± δ (−1)^|S|] /(2h²)\`,

der δ=1/2 og h er felles spranglengde. Alle r positive. Dette er kontinuerlig-TIDS Markov med sprangende (ikke kontinuerlig) baner for hvert endelig h.

Som i R37:
For enhver ekte T⊊N og nonempty U⊆T, summasjon over alle mulige V⊆N\T fjerner det globale ±-leddet via \`(1−1)^(n−|T|)=0\`. ALLE proper-subset-projeksjoner har derfor identiske EKSAKTE generatorer for ethvert h>0.

Drift er 0 ved symmetriske ±sprang. Den fullstendige andreordens jump covariance i begge lovene er for n≥3:

\`A_ii=2^(n−1)\`, \`A_ij=2^(n−2)\` for i≠j.

Forskjellen mellom generatorene på en jevn testfunksjon f er

\`(L_+−L_−)f=δ/h² [∏_i (I−T_{+h,i})f+∏_i(I−T_{−h,i})f]\`.

Ved tilstrekkelig glatte tester med uniformt kontrollerte deriverte:
- n partall: ledende orden \`O(h^(n−2))\`;
- n oddetall: \`O(h^(n−1))\` pga. kansellering av oddetalls-derivert.

For n≥3 går forskjellen til null i denne DIFFUSIVE \`1/h²\`-skaleringen. De to forskjellige fullverdensjump-lovene har samme klassiske diffusjonsgenerator i grensen. Dette betyr IKKE at global sammenheng er metafysisk borte; den blir uobserverbar i DETTE effektive regimet og kan være fysisk forskjellig ved finit h/andre kontakter.

Greg \`Fraction\`:
- n=3,4,5,6; h=1/2,1/4,1/8,1/16; 344 eksakte kovarianslikheter.
- Utvalgt høyereordens polynom gir generatorforskjell n=3 \`−h²\`, n=4 \`+h²\`, n=5 \`−h⁴\`, n=6 \`+h⁴\`.

R45 uavhengig SymPy-kontroll med f=exp(sum x_i) og \`δ=1/2\`:
\`ΔL(h)= 1/h² ∑_{r=1}^n (−1)^r C(n,r)[cosh(rh)−1]\`
\`= [(1−e^h)^n+(1−e^(−h))^n]/(2h²)\`.

Ledende koeffisient:
- n=2: +1×h⁰ (PAIR ambiguity overlever klassisk diffusjon hvis kun singleton-delheter er gitt).
- n=3: −3/2×h²
- n=4: +1×h²
- n=5: −5/2×h⁴
- n=6: +1×h⁴
- n=7: −7/2×h⁶
- n=8: +1×h⁶.

Alle 7 symbolske identiteter PASS etter korreksjon av den rent syntaktiske \`cosh\`→eksponential-forenklingen i SymPy. Den foreløpige første SymPy-kjøringen var ikke PASS; filen er korrigert og den ferdige kjøringen PASS.

**Denne broen er fysisk selekterende BARE GITT:** lokalt diffusiv kortsprangskala, bounded δ, symmetrisk positiv jumpkjerne, en passende generatorgrense og veldefinert grenseprosess. Kontinuitet i seg selv velger ikke diffusjon. Pawula 1967 understreker hvorfor man ikke bare kan innføre et isolert høyereordens positivt Kramers–Moyal-ledd.

Kode:
- \`experiments/kime/parity_jump_to_diffusion_limit.py\`.
- \`experiments/kime/independent_symbolic_high_order.py\`.

## 5. R42 — kontinuerlige, men ikke deriverbare, baner kan ha tidsasymmetri uten endret tetthet

REP: valgt lorensk eller dimensjonsløs ringfase \`θ∈S¹\` med kretslengde L, Itô SDE

\`dθ = v dt + sqrt(2D) dW_t (mod L)\`.

Dette gir nesten sikkert kontinuerlige, men ikke C¹-baner. Konstant uniform stasjonær tetthet \`ρ*=1/L\`; fortsatt rettet strøm \`J=v/L\`. Under riktig ikke-likevekts termodynamisk fortolkning er total stationary EPR \`σ=v²/D\`, mens den dimensjonsløse affiniteten \`A=vL/D\`.

Ved full felles klokke-reskalering \`(v,D)→(cv,cD)\`, c>0, endres J og EPR per tid, men A er invariant.

Fra en *liftet* fase θ∈[−L,+L], start 0, er

\`P(exit +L before −L)=1/(1+e^(−A))\`.

Eksempel \`L=2π, v=.15, D=.6\`:
\`A=π/2\`,
\`P_+=0.827897101316\`.
Korrekt bias er altså sammenlignbar uten valgt absolutt sekunder-protokoll.
For klokkehastigheter c=1,2,5 er \`σ=0.0375,0.075,0.1875\` per de tre valgte tidene, men P+ uendret.

Greg/SciPy \`solve_banded\` løste en **uavhengig** numerisk randverdiligning \`D u''+v u'=0\` med Dirichlet u(−L)=0,u(L)=1. Maskestørrelser N=20,40,80,160,320 konvergerte monotont fra 1.15e−4 til 4.5e−7 absolutt avvik mot den analytiske logistiske formelen. PASS.

Dette er etablert drifted-Brownian / stokastisk termodynamikk, ikke ny fundamental tidspil. Retning er ikke globalt meningsfull uten fysisk orienteringskilde (R30/R31).

Kode \`experiments/kime/continuous_ring_arrow_relative_clock.py\`.

## 6. R43 — sterk individuell closure utelukker dynamisk kobling i en fullstendig deterministisk ODE-representasjon

REP: glatt ODE \`x_i'=b_i(x)\`. Hvis *hver* eneste koordinats fremtidige trajektorie under ALLE FULL-prepareringer er bestemt eksakt av kun x_i(0), da er x_i'(0)=b_i(x) avhengig kun av x_i. Vektorfeltet er dermed separabelt, og alle koordinatvise autonomous laws bestemmer hele vektorfeltet. Dette er et enkelt matematisk resonnement, ikke en generell metafysisk separasjonssats.

Velg et n-veis koblingsledd \`b_i(x)=−((i+1)/5)x_i+κ∏_{j≠i}x_j\`, \`κ=1/3\`. For x_i=1 og ulike fortegn på én annen delhets initialverdi skifter \`x_i'(0)\` fra \`2/15\` til \`−8/15\` for i=0. Lokal autonom dynamikk er da demonstrerbart FALSK, selv om systemet er glatt og deterministisk. 66/66 konkrete skillekontroller n=3..8 PASS.

**NEG:** Eksakt individuelt autonom delhetsfysikk kan ikke bare postuleres i GTRCM for fysisk koblede deterministiske delheter. Hvis det finnes kobling, må relevant skjult kontakt eller historisk kontekst til et tidspunkt bli virksom i delhetens respons.

Kode \`experiments/kime/deterministic_continuous_parts_require_interaction_access.py\`.

## 7. R44 — sterkeste betingede bro mot geometri og GR

I den allerede antatte klassen av tidsorienterte, future/past distinguishing LORENTZIANSKE manifold-geometrier bestemmer kausal/chronological orden konform metric class. Volumform bestemmer konform skala. Causal set slogan: «order + number ≈ geometry», men denne konkrete teorien antar diskrete causal events; Martins GTRCM gir IKKE rett til å postulerte Causal Set elementary event-«LEGO».

R44 1+1-demonstrasjon:
\`g=diag(1,-1)\`,
\`g'=Ω(t)²g\`, \`Ω=1+t²/2>0\`.
Begge deler nøyaktig alle lyskjegler/chronological relations.
Likevel på t∈[0,1]:
- proper time langs x=0: g gir 1, g' gir \`∫Ωdt=7/6\`;
- volum av enhetsrektangel: g gir 1, g' gir \`∫Ω²dt=83/60\`.
Med kjent positiv lokal volumtetthet får man \`Ω=sqrt(dvol_g'/dvol_g)\`, i dette pre-kjente konforme klassetilfellet.

Greg \`Fraction\`: 3645 point-pair causal sign comparisons PASS; alle g-positive/samme-cone; egnetid/volum integrert analytisk.

**GTRCM-gjeld:** Dette genererer ikke manifolddimensjon, topologi, Lorentz-signatur, kausal kontakt eller volumkonvensjon fra P0/P1a. Det er en betinget bro til et eksisterende regime.

**Mer NEG:** Selv på eksakt samme målte geometri har to Klein–Gordon felt med m=0 vs m=1 samme høyeste differensialordens kausale principal symbol (samme lyskegle) men \`ω²=k²+m²\`. Kausal geometri velger dermed ikke materiedynamikk eller den faktiske lov K.

Kode \`experiments/kime/causal_order_volume_conditional_geometry.py\`.

## 8. R46 — Kvantetilstander kan være globale, kontinuerlig unitære og utilgjengelige i ALLE proper reduserte states

Velg n≥3 faktorisert qubit-Hilbertrom (REP, ikke GTRCM-generert), med

\`|GHZ±>= (|0...0>±|1...1>)/sqrt(2)\`.

Under SAMME lokale Hamiltonian \`H=(ω/2)Σ Z_i\`:

\`|Ψ±(t)>= [e^(−inωt/2)|0..0>±e^(+inωt/2)|1..1>]/sqrt(2)\`.

For enhver ikke-tom proper T er redusert tetthetsmatrise:

\`ρ_T^+(t)=ρ_T^−(t)=1/2(|0..0><0..0|+|1..1><1..1|)\`,

hele tiden, helt uavhengig av ±. Men global X-observabel har
\`<X^⊗n>_±(t)=±cos(nωt)\`.

Greg NumPy partial trace: n=3..7; t=0,.17,.31; 714/714 nonempty proper reduced density matrix comparisons PASS under 1e−13. Global ± states orthogonale, global X-correlasjon riktig. Alle evolusjonene er smooth UNITARY på Hilbertrom.

**VIKTIG:** Disse to konkrete evolusjonene har samme dynamiske H, men *forskjellig global forberedelsesfase*. Dette er en korrekt fysisk motmodell til påstanden «all kontinuerlig unitary global struktur kan rekonstrueres fra reduced states», IKKE moteksempel til unik deterministisk unitary H for samme fullt spesifiserte global initial state.

Og Walck-Lyons 2008 / Linden-Wootters 2002 viser at GHZ er et spesialtilfelle, ikke generisk kvanteegenskap. Dette forhindrer ukritisk «intet globalt kan bestemmes lokalt»-romantisering.

Kode \`experiments/kime/ghz_all_proper_reduced_same_global_phase.py\`.

## 9. Matematisk syntese

| Form for endring/representasjon | Kan alle delhetsbeskrivelser være fullstendig like når fullvirksomhet avviker? | Hvorfor? |
|---|---|---|
| C∞ glatte path-ensembler, skjult global sign-forberedelse | JA | n-veis kopling i banenens initiale sannsynlighet, alle proper marginale path laws like |
| ODE med eksakt autonom single-coordinate closure for alle forberedelser | NEI (for dynamikken) | \`b_i=Lx_i\` er allerede synlig lokalt |
| Markov Itô diffusjon med eksakt pairwise closure + well-posedness + samme initiallov | NEI (for K) | \`b_i\` og \`a_ij\` bestemmer 2nd-order generator |
| Markov jump CTMC med n-veis eventer | JA | positive høyereordens jump rates kan gjemme seg i alle proper projections |
| Small-step REGULÆR diffusjonsgrense av den konkrete CTMC-familien | NEI i grensegenerator | 3+-veis høyereordens forskjelleddstørrelse går mot null |
| Unitary GHZ-kvantetilstander med identisk reduserte tetthetsmatriser | JA (for global initial koherens) | n-veis fase mangler i alle proper marginals |
| Kjente kausale ordner på passende Lorentzmanifold | metric kun opptil konform faktor | volum nødvendig; fysikk/lov K fortsatt fri |

Dette er ikke motstridende funn. De viser at kriteriet «kontinuerlig asymmetrisk endring» trenger mer fysisk innhold før det kan fungere som JA-selektor.

### Prosjektets nåværende strengeste spørsmål

**Kan GTRCM generere, fra virkningen selv og uten primitivt valgt state/Hilbert/clock/probe-repertoar, en bestemt fysisk komposisjonsklasse som både:**
1. bevarer virksomme asymmetrier under fysisk meningsløse koordinat- og klokkeommerking;
2. gjør grunnleggende kvantefase/sammenfiltring mulig;
3. begrenser ubegrunnet høyereordens classical jump-lovfrihet;
4. genererer kausal Lorentz-/volumgeometri, energimomentum og universell gravitasjonskobling;
5. bestemmer empirisk målbar amplitudelov/K fremfor bare tillatt Γ;
6. tillater endogent fysisk tilgjengelige sammenligninger, faktisk avslag og kildereviderbare forberedelser?

Denne kombinasjonen kan ikke bare *navngis* «asymmetrisk endring». Det må et ekstra fysisk men operativt begrunnet prinsipp til, eller en eksplisitt demonstrasjon av at nødvendige lovrestriksjoner følger av andre allerede etablert kontakter.

**Neste falsifikasjon:** Knytt matematiske modeller til fysiske måleprotokoller som kan skille (i) glatte path ensembler, (ii) finite jump-kumulanter, (iii) 2nd-order Markov-diffusjon og (iv) koherent GHZ-fase. Skille fysisk utilgjengelighet fra utilgjengelighet i en valgt instrumentmodell. Tidsskala-/source-/sensorproveniens og holdout må dokumenteres. Unngå å hevde at NOAA Kp 3h-proxy alene kan teste kontinuitet på mikronivå.

**Originalene og CORE.md er uendret; alle koder er komplette, testet på Greg og ligger i \`experiments/kime/\` på egen gren.**
