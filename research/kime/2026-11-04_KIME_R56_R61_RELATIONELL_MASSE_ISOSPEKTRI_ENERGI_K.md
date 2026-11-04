# Kime R56–R61 — masse som relativ respons; ny kontakt, energiregnskap, isospektri og manglende lovutvelgelse

**Dato:** 2026-11-04. **Ontologisk opphav:** Martin Tømmerstigen, GTRCM/RET/TECM og antibygge. «Masse, informasjon og relasjonering kan være samme virkelighet» og «virkeligheten er kontinuerlig asymmetrisk endring, universet er en delhet». **Utførende:** Kime, separat lokal gren. **Status:** ONT/REP/DER/DEM/NEG/OPEN, ingen fysisk fullført GEN. **Bevar kildepilene**, og ikke rediger CORE eller andre forskningsgrener.

## 0. Kildebevissthet

Bygger på \`GTRCM_KANONISK_GRUNNPROGRAM.md\`, \`NEGATIVE_RESULTS.md\` (særlig \`∫φ² != ∫|∇φ|²\` som generell inertiallov), Eik R106 event-før-relata, Roger antibygge/fase, Svanhild lumpability, Egil relativitet/symplektisk arbeid, Andreas adgangsoppkomst, Kime R17 to-foton invariant masse, R18 spin-2 soft Ward universalitet, R20 nullstråling graviterer, R24 like tettheter/ulik kinetisk koeffisient, R31 syklusaffinitet, R37–R47 delhetskomposisjon.

Ekstern kilde:
- PLOS One (2020), *Metrics for graph comparison: A practitioner’s guide*, DOI **10.1371/journal.pone.0228728**: graf-Laplacian og normalmodale vibrasjonsfrekvenser.
- Oxford QJM 2024/2025, *Exponentially Many Graphs Are Determined By Their Spectrum*, DOI **10.1093/qmath/haae030**: grafers Laplacian-spektre identifiserer ikke generelt topologi.
- Discrete Mathematics 2025/2026, *Which Laplacian cospectral graphs have the same degree sequences?*, https://www.sciencedirect.com/science/article/pii/S0012365X25003280: Laplacian-kospektralitet med forskjellig gradsekvens eksisterer.
- Dirichlet/Courant-Fischer minmax for selfadjungerte PSD-matriser: generell kjent spektralteori.
- Ikke lineære, lokale Lorentz-invariante skalære \`φ^4\`-felt er standard klassisk feltteori; her bruker vi bare homogen modellsektor og numerisk kontroll, ikke noen effektive QFT-loop-masser.

## 1. R56 — avledede massegap fra forskjellskobling; ingen bare individual mass

**Antatt, IKKE GTRCM-generert REP:** n real scalar fields på en allerede gitt 1+1 Minkowski-manifold; felles lokale kinetiske ledd; en VALGT graf av positive forskjellskoblinger. Lagrangian

\`ℒ=1/2 Σ_i ∂_μφ_i∂^μφ_i − κ/2 Σ_(i,j)∈E (φ_i−φ_j)²\`.

Legg merke til at den fullstendige ℒ INNEHOLDER massegivende relative potensialledd; «ingen bare mass» gjelder hver ukoblede feltkomponent, ikke den koblede normalmoden.

Med \`L_E=\sum_{e=(i,j)}(e_i-e_j)(e_i-e_j)^T\` følger de valgte E-L-feltlikningene
\`φ_tt−φ_xx+κ L_E φ=0\`.

Et normalmodesignal \`φ=u exp[i(kx−ωt)]\` med \`L_Eu=λu\` har
\`ω²=k²+κλ\`, dvs. \`m_eff²=κλ\` i enheter ℏ=c=1. Siden \`L_E1=0\` har en forbundet graf én felles gapless mode; relative modes blir gapped.

Greg eksakte SymPy-egenverdier med \`κ=3/2\`:
- path4 Laplacian \`(0,2−sqrt2,2,2+sqrt2)\`, m² \`(0,3−3sqrt2/2,3,3+3sqrt2/2)\`;
- cycle4 \`(0,2,2,4)\`, m² \`(0,3,3,6)\`;
- K4 \`(0,4,4,4)\`, m² \`(0,6,6,6)\`;
- one edge + two isolated \`(0,0,0,2)\`, m² \`(0,0,0,3)\`.

**64/64** eksakte og uavhengige numeriske spektral-/dispersjonskontroller PASS.

**Korrekt påstand:** masselignende normalmode-spektral respons kan genereres av relasjonens forskjellskobling, med masseløse ukoblede bidrag. Ikke bevis at faktisk foton, Higgs, baryon, gravitasjon eller Standardmodellen er denne grafen.

Kode: \`experiments/kime/relational_mass_spectrum.py\`.

## 2. R57 — en ny positiv kontakt kan ikke senke disse modell-massene

Legg til en ny positiv differanseenergi på en kant \`e=(i,j)\`. Da \`L_{E+e}=L_E+b_e b_e^T\`, og \`b_e b_e^T\` er positiv semidefinit.

Fra Courant-Fischer minmax følger ordnet \`λ_k(L_{E+e})≥λ_k(L_E)\` for alle k. Siden \`m_k²=κλ_k\`, når κ>0 stiger eller beholdes hvert ordnet m².

Kernel-dimensjonen er lik antall tilkoblede komponenter. Ved å knytte tidligere frakoblede deler sammen reduseres nullmodus-antallet med én.

Greg exhaustive:
- n=3: alle 8 labeled graphs, 12 mulige nye positive kanter;
- n=4: alle 64 grafer, 192 kanter;
- n=5: alle 1 024 grafer, 5 120 kanter;
- **5 324/5 324** minmax-spekter-monotonikontroller PASS, samt alle nullitet-komponent-kontroller.

**Fysisk forbehold:** Dette er *ikke* generell monoton massesats under gravitasjonsbinding, negative interaksjoner, nettverksforskyvninger, nonlineære felt, forskjellige kinetiske ledd eller renormalisering. Vi må ikke bruke «positiv ny kant gir økt mass» som universell GTRCM-lov.

Kode \`experiments/kime/new_contact_mass_spectrum_monotonicity.py\`.

## 3. R58 — samme ALLE massemoduser betyr IKKE samme operative kontakt

Greg enumererte en del av 2^15 labelled graphs på 6 kontaktloci, og fant etter 954 undersøkte masker et **eksakt Laplacian-kospektralt ikke-isomorft par**. I matematikk er kospektrale grafer godt kjent; ingen ny prioritetsoppdagelse hevdes.

A edges:
\`{(0,2),(0,3),(0,4),(0,5),(1,4),(1,5),(2,3)}\`,
gradsekvens sortert \`(2,2,2,2,2,4)\`.

B edges:
\`{(0,2),(0,4),(0,5),(1,2),(1,4),(1,5),(2,3)}\`,
gradsekvens sortert \`(1,2,2,3,3,3)\`.

Ulike gradsekvenser beviser graph NONISOMORPHISM. Likevel har de IDENTISK eksakt heltall-karakteristisk polynom
\`p(z)=z(z−3)^2(z−2)(z²−6z+4)\`.

Begge har spektral modal m² ved κ=1:
\`(0,3−sqrt5,2,3,3,3+sqrt5)\`.

Et globalt, kilde-uoppløst masse-/resonansspektrum er derfor IKKE full individuell identitet for kontaktstrukturen i denne REP-fysikken.

Kode \`experiments/kime/isospectral_mass_relations.py\`.

## 4. R59 — aktiv/kildeforankret kontakt bryter isospektral alias

Fra R56 wave equation på spatial wave k=0, velg \`φ(0)=e_i\`, \`φ_dot(0)=0\`. Da lokal initial-akselerasjon
\`φ_ddot_i(0)=−κL_ii=−κ deg(i)\`.

Derfor vil de to kospektrale, men gradsekvens-ulike strukturer reagere ulikt på en kildeforberedt lokal påvirkning. Flere *konkrete* skiller blir fysisk tilgjengelige. Det forutsetter at individuelt kildelocus kan adresseres; ikke et eksternt metadata-triks.

Som **uavhengig, separat dynamikkinstrument** testet Greg heat semigroup \`exp(-τL)\`, med τ∈{.01,.1,.5}. Begge har identisk total trace (fullt spektalt aggregat), men sorted \`diag(e^{-τL})\` er forskjellige:
- τ=.01: maks forskjell 0.0098023,
- τ=.1: 0.0821398,
- τ=.5: 0.1981453.

**Heat semigroup og wave field er forskjellige lovregimer!** Vi anvendte ikke heat-distribusjon som fysikken til samme wave system. Begge illustrerer at source-resolved respons inneholder mer enn et samlet eigenvalue-list.

Kode \`experiments/kime/cospectral_mass_local_contact.py\`.

## 5. R60 — effektiv masseskaping krever energibokføring i dynamisk koblet system

To felt med tidsavhengig positiv coupling κ(t) og anslått homogen kinetisk handling:
\`E(t)=1/2(v_1²+v_2²)+κ(t)/2(φ_1−φ_2)²\`;
\`m_rel²(t)=2κ(t)\`.

E-L dynamics gir
\`dE/dt=κ_dot(t)/2 (φ_1−φ_2)²\`.

Dette er et konkret **work/energy control**: En forsterket positiv relasjonell gap krever i denne valgte eksternt kontrollerte protokollen en kilde til arbeid. Ikke utled «masse fra informasjon gratis».

Greg \`solve_ivp\` 4 coupling ramp rates κdot∈{0,.1,.3,1}; 101 tidssteg i hver = **404** integrerte energy-work checks PASS, max avvik 3.74e−11 (modelltid/energi). Ingen egentlig GTRCM-endogen kontaktgenerering: κ(t) var valgt av laboratoriet.

Kode \`experiments/kime/mass_contact_work_balance.py\`.

## 6. R61 — viktig lovseleksjons-NEG selv etter Lorentz, positiv energi, ingen bare masse og reversibilitet

Dette spørsmålet er det skarpeste mulige advarselsskiltet mot å erklære GTRCM fullført etter å ha utledet noen generiske symmetrier.

To lokale scalar relativistic actions på samme ANTATTE Minkowski:
\`ℒ_λ=1/2∂_μφ∂^μφ−λφ⁴/4\` med λ=0 og λ>0.

Begge er Lorentz-kovariante, lokale, C∞ evolusjoner, tidsrevers-invariante og gir positiv kanonisk klassisk energi. Begge har \`V''(φ=0)=0\`: ingen bare mass ved vakuum og samme principal lightcone.

Velg spatial homogen sektor og SAMME initial state \`φ(0)=0, φ_dot(0)=v>0\`.
Da \`φ_ddot=−λφ³\`.
Ved korttids-Taylor:
\`φ_λ(t)=vt−(λv³/20)t⁵+O(t⁹)\`;
\`φ_0(t)=vt\`.

Dermed er **derivertrespons gjennom fjerde orden identisk ved t=0**, men femteordens response lar dem skilles.

Greg \`solve_ivp\` for \`v=.7, λ=.4\`: (φ_0−φ_λ)/t⁵ ved t=.05,.1,.2,.3 → ca. 0.00686, korrekt analytisk \`λv³/20=0.00686\`. 202 energibevaring-kontroller og fire asymptotikontroller PASS.

**NEG med tydelige fysiske premisser:** Kontinuitet, lokalitet, Lorentz, masseslessness about one vacuum, positive energy, time reversibility og samme første fire tidsderiverte fra én state velger ingen entydig nonlineær lov. En virkelig kilde-/amplitudefølsom kontakt med holdout er nødvendig for å bestemme λ.

Kode \`experiments/kime/lorentz_symmetry_does_not_choose_nonlinear_K.py\`.

## 7. Den nåværende beste fysikkbroen, uten substans

Vi kan gi en kontrollert, *betinget* bro:

(1) Virksomt sammenlignbare forskjeller (ontologisk GTRCM) → (2) i en fysisk VALGT kontinuerlig Lorentz-field regime, relativ forskjellskobling → (3) positive Laplacian-response moduser → (4) effektive mass²-eigenverdier → (5) lokale probingreaksjoner som skiller også isospektrale organiseringer → (6) energibalanse under faktisk endring av koblingen.

Det introduserer ingen primordial «massestoff» som egen primitive. Men det INTRODUSERER:
- fysiske feltkoordinater,
- eksisterende kontaktloci og valgt graf,
- romtid/klokke,
- positive κ,
- kanoniske kinetiske og potensielle ledd,
- eksternt aktiverte kontaktprober,
- masseidentifikasjon via relativistisk dispersion.

Det er derfor DER/DEM og en **kandidat til fysikalsk sammenstilling**, ikke GEN av virkeligheten fra P0/P1a.

En virkelig full GTRCM må generere disse restriksjonene fra sin egen virksomhet, vise hvilke kontaktbaserte instrumenter som gjør dem målelige, produsere kvante-Hilbert/CP/Born/GR fra kompatible lokale prosesser (eller angi og empirisk underbygge NYTT prinsipp) og teste en unik K i et reelt blindt dataregime.

**Ingen grener eller CORE.md modifisert utenom Kimes egen forskningsgren.**
