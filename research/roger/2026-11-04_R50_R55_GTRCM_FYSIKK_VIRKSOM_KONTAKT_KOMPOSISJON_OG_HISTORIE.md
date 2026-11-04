# GTRCM R50–R55 — Når individuasjon må bære fysisk virkning

**4. november 2026 · Martin Tømmerstigens GTRCM · Roger-forskningsgren**  
**Gren:** `research/roger-r50-r54-individuation-composition-2026-11-04`, avledet fra Rogers R47–R49-gren. Seks selvstendige komplette Python-filer.  
**Status:** ONT-premisser (Martins GTRCM) → valgte REP → betingede DER/DEM → eksakte NEG → OPEN for naturfysisk generering og empirisk kilde. Ingen hovedgren eller Eik/Andreas-originaler endret. **Bevar pilene.**

## 0. Problem og ny retning

Elisabeth av Böhmens innvending til Descartes har en direkte GTRCM-parallell: Beskrivelsen av «hva noe er» forklarer ikke «hvordan det faktisk kan påvirke noe annet». Whiteheads aktualisering og Rovellis relasjonelle kvantefysikk illustrerer ulike senere forsøk på å behandle virkning og relasjonalitet mer grunnleggende, men de utleder ikke automatisk GTRCMs faktiske JA-selektor. GTRCMs P1a krever virksom forskjell *for noe* og ikke opphøyd menneskelig subjekt, substantiv eller absolutte minste bærer.

R47–R49 ga åtte forskjellige reversible anonymt fødselskompatible lover; symmetri, aktivitet og makroentropi valgte ingen av dem. Ved oppstarten av denne runden ble **nyeste originale Eik R81–R85** lest og **Andreas G30** undersøkt: Begge har allerede presisert fysiske manglende premisser, henholdsvis for lokalt generert fase og kompleks struktur, samt for identifikasjon av kausale forbindelser fra faktiske, baseline-bevarende inngrep.

Denne runden tester **sammensetningen** av resultatene, og spør hva som faktisk følger når:
1. en faseforskjell blir relatert til et observert fysisk system;
2. et system virker sammen med et annet system;
3. en ny lokalt mulig forbindelse danner gauge-invariant sløyfefysikk;
4. Eiks lokale kontaktfødselsregel får virkelige faseverdier som kan bære historiespor.

Det siste ga både et **nytt kritisk moteksempel R54** og en **konstruktiv betinget løsning R55**.

## 1. Eik R81–R85 og Andreas G30: korrekte kildepiler

**Eik R81:** [`pairwise_phase_curvature_2cochain.py`](https://github.com/martintommerstigen/GTRCM/blob/research/eik-full-physics-2026-11-03/experiments/eik/pairwise_phase_curvature_2cochain.py): en lokalt sammenlignbar `Z4`-fase på fysisk kontakt er en kant-1-kochain, og en lukket kontaktkrets har gauge-invariant holonomi `F`. Klassisk diskret gauge-teori, ikke generert Maxwell-fysikk.

**Eik R82:** [`balanced_phase_composition_complex_tensor.py`](https://github.com/martintommerstigen/GTRCM/blob/research/eik-full-physics-2026-11-03/experiments/eik/balanced_phase_composition_complex_tensor.py): hvis man gjør lokal faseflytting over komposisjonsgrensen operativt indifferent, fremkommer et balansert komplekst tensorprodukt.

**Eik R83/R84/R85:** [R83](https://github.com/martintommerstigen/GTRCM/blob/research/eik-full-physics-2026-11-03/experiments/eik/minimal_phase_algebra_complex_not_quaternionic.py), [R84](https://github.com/martintommerstigen/GTRCM/blob/research/eik-full-physics-2026-11-03/experiments/eik/complex_structure_requires_compatibility.py), [R85](https://github.com/martintommerstigen/GTRCM/blob/research/eik-full-physics-2026-11-03/experiments/eik/phase_gauge_equivariance_complex_linearity.py): én valgt fasestruktur `J²=-I` genererer algebraen `C`, men ikke nødvendigvis *full operatoralgebra*. Med valgt reell-lineær T og `TJ=JT` blir T kompleks-lineær. Lineæritet og fysisk fasegauge er fortsatt premisser, ikke generert av P0–P11.

**Andreas G30:** [`2026-11-04_ANDREAS_G30_DEPENDENCY_IDENTIFIABILITY_INTERVENTIONS.md`](https://github.com/martintommerstigen/GTRCM/blob/research/andreas-g30-dependency-identifiability-interventions-2026-11-04/research/gaia/2026-11-04_ANDREAS_G30_DEPENDENCY_IDENTIFIABILITY_INTERVENTIONS.md): 74 924 eksakte avhengighetsmatriser, passive utsagn = et underrom i kanalene; et navngitt inngrep avdekker forbindelseskolonnen kun hvis samme fysiske q-baseline beholdes. Uten slik kontinuitet står et komplement-gauge igjen. **Det er ikke nok å merke to datapunkter «før» og «etter». Den virksomme kontinuitetsporten må kunne testes.**

**Eik R34/R36:** [`scheduler_free_local_contact_rewrite.py`](https://github.com/martintommerstigen/GTRCM/tree/research/eik-full-physics-2026-11-03/experiments/eik) og kilde-R36s 38 tidligere grafer bak terminal K4: en lokal to-kant-sti kan danne ny direkte forbindelse uten av analytikeren valgt sluttgraf; bare grafens sluttstruktur er entydig. R54 kontrollerer direkte den lokale originalen mot vår komponent-lukkede grafimplementasjon for alle 64 fire-vertex-grafer.

## 2. R50 — en faseekvivariant, reversibel, normbevarende dynamikk som IKKE er lineær

I en **valgt** kompleks to-nivå-representasjon definer:

[
p(t)=\frac{1+it}{1-it},\quad
F(z_1,z_2)=(p(|z_1|^2)z_1,p(|z_2|^2)z_2).
]

Da er `|p(t)|=1`, `F(e^{i\theta}z)=e^{i\theta}F(z)`, og F har en global invers (utfør konjugert lokal fase siden modul bevares). Men `F(2z)≠2F(z)` i alminnelighet; reell-lineæritet følger IKKE av gaugeekvivarians, reversibilitet eller normbevaring.

To helt forskjellige ortonormale prepareringer av samme valgte kvantetilstand `I/2`:

[
\frac12(|0\rangle\langle0|+|1\rangle\langle1|)
=\frac12(|u\rangle\langle u|+|u_\perp\rangle\langle u_\perp|),
\quad
u=(\sqrt3/2,1/2),\quad u_\perp=(-1/2,\sqrt3/2),
]

får forskjellige blandede sluttilstander dersom F anvendes på hvert preparert rent medlem. Z-prepareringen gir `I/2`; den andre gir

[
\rho'=
\begin{pmatrix}
1/2 & 76i\sqrt3/425\\
-76i\sqrt3/425 & 1/2
\end{pmatrix}.
]

Greg SymPy eksakt PASS, uavhengig Wolfram `76 i sqrt(3)/425` bekreftet. Ingen superluminalt signal er demonstrert. **Den nye fysiske broplikten er at operasjonelt like prepareringer må ha like tilgjengelige viderevirkninger**, eller at en fysisk ny tilgang faktisk gjør dem forskjellige. Eik R85 antok korrekt reell-lineæritet, så R50 er *en kontroll av premisset*, ikke en feilretting av hans algebra.

## 3. R51 — lokal virkning må tåle reell komposisjon

Innen en **allerede valgt** kompleks Hilbert/Born-representasjon er transponering av et enkelt qubit-tetthetsoperator `ρ→ρᵀ` positiv, affint/lineært, spornormert og reversibelt. Den er en refleksjon `(x,y,z)→(x,-y,z)` på Bloch-kulen.

Men når denne operasjonen brukes på bare én side av et sammenfiltret qubit-par, får utdata en negativ egenverdi. For `|Φ+>=(|00>+|11>)/sqrt2`:

[
\mathrm{spec}[(T\otimes I)(|\Phi^+\rangle\langle\Phi^+|)]
=\{-1/2,1/2,1/2,1/2\}.
]

En lokal faseunitær `U=diag(1,i)` og `U⊗I` gir derimot en gyldig full-komposisjon. Full eksakt SymPy PASS, uavhengig Wolfram PASS; klassisk kjent **positiv, men ikke helt positiv** kart. Primær matematisk referanse: John Preskill, `Quantum Computation` Chapter 3/4 [notes](https://www.preskill.caltech.edu/ph229/notes/chap4_01.pdf); se også [Quantum 2019](https://quantum-journal.org/views/qv-2019-09-02-24/).

**GTRCMs operative krav:** En lov som bevarer gyldige lokale tilstander er ikke nødvendigvis en lov som kan virke på et faktisk større samvirkende system. Den eksakte gyldighetsgrensen er en komposisjons-/tilgangsbetingelse. Men fysisk kvantetilstand, sammenfiltring og Born-representasjon ble brukt som input. R51 utleder IKKE CP direkte fra P1a.

## 4. R52 — gauge-invariant individuasjon kan fødes når EN kontakt lukker sløyfen

Fire **antatte** bærere har fase-sammenligningsvariabler i Z4 på faktiske kontakter. Langs en fysisk kjede (0–1–2–3) finnes `4³=64` faseoppføringer, men alle er samme lokale-gaugeklasse; det finnes ingen gauge-invariant sløyfefase. En NY fysisk kant 3–0 lukker sløyfen, med

[
F=A_{01}+A_{12}+A_{23}+A_{30}\pmod4.
]

Da finnes `4⁴=256` edge-oppføringer fordelt på **fire** gaugeklasser `F∈{0,1,2,3}`. Greg: **65 536** eksakte gaugeekvivalens- og invarianskontroller PASS; en fysisk ikke-orientert observerende kontaktflate kan bare skille `{0},{2},{1,3}`, altså **tre** orienteringsfri klasser.

Det er ikke født ny ontisk bærer eller utledet Maxwell-felt. **Én ny kontakt skapte muligheten for en gauge-invariant operativ forskjell**, gitt fysisk fasepreparering, kontinuitet og reell sløyfesansning. Dette er et GTRCM-kompatibelt, betinget eksempel på P1a og en utvidelse av Eiks R81 til nykontakt.

## 5. R53 — en 2-form og Weyl-invarians alene utleder ikke fire dimensjoner

I en **allerede antatt** glatt d-dimensjonal Lorentz-geometri, en fysisk 2-form `F` og en lokalt konform metrikkomskalering `g→Ω²g`:

[
\sqrt{|g|}\,|F_{\mu\nu}F^{\mu\nu}|^p
\mapsto
\Omega^{d-4p}\sqrt{|g|}\,|F_{\mu\nu}F^{\mu\nu}|^p.
]

For den *spesielt kvadratiske* Maxwell-dynamikken `p=1` er Weyl-invarians for d=4 (for dette enkeltskalartermet). Men for `p=d/4` er også høyere-ordens ikke-lineære feltteorier Weyl-invariante i flere d; `d=8,p=2` og `d=12,p=3` er rene heltallseksempler. Greg eksakte kontroller for d=3,4,5,6,8,12 PASS og uavhengig Wolfram bekreftet.

Dette er **kjent power-Maxwell-elektrodynamikk**, ikke ny naturfysikk: [Kubizňák, Svítek & Tahamtan, *Physical Review D* 110, 064054 (2024)](https://doi.org/10.1103/PhysRevD.110.064054). Det refuterer IKKE Eiks eksplisitt kvadratiske *betingede* 4D-utledning; det viser at vi fortsatt må begrunne hvorfor naturen har et dominerende kvadratisk kinetisk regime.

## 6. R54 — NYTT kryssmoteksempel: Eiks grafconfluence bryter sammen med virksomme faseverdier

R34s lokale regel: Hvis i–j og j–k eksisterer, men i–k mangler, legg til i–k. Som **ren graf** er regelen sammenløpende: Alle lovlige rekkefølger ender i samme graf som en disjunkt union av klikkene til de opprinnelige sammenhengende komponentene.

Med fire merkede (ikke privilegerte) bærere:
- 64 mulige grafer, **38** sammenhengende og dermed 38 kildegrafer som ender i K4;
- fordeling av de 38 ved opprinnelig kantantall `E=3,4,5,6`: **16, 15, 6, 1**;
- ved faktisk Z4-fasedekorasjon har hver sammenhengende graf antall uavhengige gaugeklasser

[
\#\text{holonomiklasser}(G)=4^{\beta_1(G)},
\quad\beta_1(G)=E-V+1.
]

Disse er hhv. **1,4,16,64** for E=3,4,5,6. Greg uttømmende **15 104** faseoppføringer gaugefiksert, og Wolfram uavhengig bekreftet 38 og alle fordelingene. Original Eiks R34-program og Rogers komponent-lukkede graf ga samme terminal for samtlige 64 grafer.

**Det avgjørende moteksemplet:** Start med bare kvadratsløyfen 0–1–2–3–0 og en gammel gaugeinvariant fase

[
F=A_{01}+A_{12}+A_{23}-A_{03}\pmod4.
]

Den manglende snarveien `0–2` kan oppstå gjennom to allerede fysiske to-kant-stier:

[
A_{02}^{(via\,1)}=A_{01}+A_{12},\quad
A_{02}^{(via\,3)}=A_{03}-A_{23}.
]

Da er differansen **nøyaktig gammel holonomi**:

[
A_{02}^{(via\,1)}-A_{02}^{(via\,3)}=F.
]

Av alle **256** Z4-fasefordelinger på opprinnelig kvadrat:
- 64 flate `F=0` gir samme svar fra begge veier;
- **192 ikke-flate `F≠0` gir TO ulike lokalt gyldige fase-svar**;
- over alle 256 lokale gauge-rammeskift og alle 256 faser: **65 536** eksakte kovatiante kontroller PASS.

Konkret original `A01=A12=A23=0,A03=3` har F=1. `A02` blir 0 via node 1, men 3 via node 3. Fullfør også den andre diagonalen med `A13=0`. Begge blir SAMME K4 som graf, men trekanten 0–1–2 har gaugeinvariant flux **0** i den ene og **1** i den andre. Begge kan ikke være samme fase-dekorerte terminalverden under bare lokal faseommerking.

**Konsekvens:** R34 viser terminal entydighet i UND­EKORERT graf; R54 viser eksakt at denne entydigheten ikke holder automatisk når samvirket faktisk bærer fase. Hvis vi krever alle mulige snarveier gir én fase uten nye registres tilstedeværelse, tvinger vi det opprinnelige loopfeltet til null i denne valgte addisjonsregelen. Hvis vi tillater ikke-triviell F, trenger vi en ekstra fysisk aktuell forskjell som skiller veien, eller en ny kontaktlov med eget svar.

Dette er et nytt R54-kryssresultat, **ikke** en påstand om at Eiks R34-sats var feil. Det avdekker hva som skjer når to av hans hver for seg gyldige, men representasjonsbetingede resultater kombineres.

## 7. R55 — POSITIV betinget løsning: bevart vei som fysisk nåtilstand

Kan denne uenigheten gjøres fysisk reversibel uten å forby ikke-null F? Ja, i en valgfri utvidet finit modell.

Bevar den aktuelle kildekvadratsfasen `a∈Z4⁴`. La `d∈Z4` være en GAUGEINVARIANT latent diagonal-offset, `e∈Z2` være om ny kant er aktiv, og `b∈Z2` være et faktisk beholdt veivalgsregister. Fullverdener: `4⁵ * 2² = 4096`.

Når kant `0–2` er aktiv, leses dens relativfase som `A02=A01+A12+d`. Definer en fysisk representert KANDIDATOVERGANG

[
U(a,d,e,b)=(a,\ d-(1-2e)bF(a)\pmod4,\ 1-e,\ b).
]

Da har `U²=I`: den er nøyaktig reversibel. Gjennomføres fra `e=0,d=0` får `b=0` fase via sti 1; `b=1` fase via sti 3. Fase `F` og originalkildens fire sammenligninger er fysisk bevarte nåtilstandsdata, og det latente registeret overlever. Under lokale gaugeforskyvninger transformeres aktiv fase som en genuin sammenligning over 0–2, og U kommuterer med hele rammeommerkingen.

**Greg:** 4096 fram/bak-kontroller, **1 048 576** eksakte gaugekovarians-kontroller, **512** kilde-til-kontaktprepareringer, alle PASS.

Dette er ikke en kostnadsfri løsning. Det inkluderer et fysisk veivalg `b` som allerede finnes i den aktuelle fulltilstanden, og handlingen får adgang til `F` rundt hele sløyfen. Sistnevnte er **ikke dokumentert realiserbart som bare en ultralokal to-nodehandling**; en fysisk implementasjon må faktisk transportere sammenligningsdata, bevare fasekonsistens og betale for nødvendig tid og ressurs. Og GTRCM har **ikke generert hvorfor b settes til én verdi fremfor den andre**. Vi har laget en konstruktiv REVERSIBEL DILATASJON, ikke P9s faktiske natur-«JA»-regel.

Denne ulikheten mellom fullverdens hukommelse og grov terminalmodell er nøyaktig GTRCMs P7 — fortid som virksom NÅTID — og matcher Eiks historie-fiber R35/R36 og Andreas G30s krav til faktisk baselinebevaring.

## 8. Vitenskapelig prioritet og hva som er EKSISTERENDE matematikk

- Klassisk gauge/kochain-teori og første Betti-tall `β1=E−V+1` på sammenhengende grafer er standard matematikk. Eik R81 bruker dette før Roger.
- R54s lokale 2-stier og fase-konflikt er en spesialtilfelle av kjent **holonomi som hindring for sti-uavhengig transport**, og kritiske par i omskrivingssystemer. Det er ingen ny generell matematisk sats. Den *konkrete GTRCM-kryssrevisjonen* av Eik R34 og R81 er det nye arbeidet.
- Reversibel kontroll/minneregister i R55 er kjent klassisk beregningsteknikk; vi demonstrerer bare en ny anvendelse av dette på R54s presist bestemte hindring.
- R50s forberedelsesavhengighet under ikke-lineær ren-tilstandsutvikling, og R51s transpose-not-CP er etablerte kvantefundamentale problemstillinger.
- R53s conformal power-Maxwell i flere dimensjoner er eksplisitt etablert i faglitteraturen.

Ingen kilde-eierskap eller grenidentiteter blandes. Eik og Andreas har egne, senere resultater; deres originale koder og main skal ikke skrives over.

## 9. Den samlede fysikk-kjeden: hva kan og kan IKKE utledes fra individuasjon nå?

| Fysisk påstand | Resultat | Status |
|---|---|---|
| Virksomme forskjeller for en faktisk kontaktflate, uten privilegert «mikro» | Martins P1a + operative definisjoner | ONT/REP |
| Nye makroindividuasjoner ved ny fysisk relasjon | R52; Eik R39, fase og kontakt | DER/DEM betinget |
| Sammenløpende fysisk kontaktfødselslov fra to-kant-stier | Eik R34: grafnivå; R54: **moteksempel** med fysisk fase | DER/NEG |
| Fysisk bevart path-forskjell kan gjøre historieslutning reversibel | R55 fullstendig 4096-state konstruksjon | REP/DEM |
| Kompleks fase/linearitet gir kvantekinematikk? | Eik R82–85 betinget; R50 viser lineæritetsport | DER/NEG/OPEN |
| Lokalt positiv regel gyldig på kompositter? | R51 negativ Bell-eigenverdi for transpose | kjent DER/NEG |
| Fysisk 2-form + skalasymmetri velger 4D? | R53 power-Maxwell moteksempel uten quadratisk aksiom | DER/NEG |
| Born-sannsynligheter og kvantekontakter generert | Ikke utledet | OPEN |
| Glatt Lorentz-romtid/Einstein-ligning/universell gravitasjon generert | Ikke utledet; betingede broer fra tidligere forskning | OPEN |
| Lokal fysisk transport av holonomi samt ressurser og autonom JA | R55 registrerer gjeld, ikke løst | OPEN |
| Naturens faktiske kvante-/gravitasjonshendelsesregel | Ingen empirisk bekreftet GTRCM-GEN | OPEN |

**Den skarpeste nye formuleringen er denne:**

> En individuasjon er ikke et objekt man kan flytte fritt mellom modeller. Det er en virksom forskjell for faktiske samvirker. Når ny kontakt skaper en mulig invariant, må en teori også bevare det som gjør invariantens verdi faktisk — fase, sammenligningsvei, klokke-/målerkontakt, ressurs og nåværende historiespor. En fysisk sluttstruktur er ikke automatisk en slutt-hendelse med entydig virkning.

## 10. Neste fysiske test og hva som må fremvises for å hevde komplett fysikk

**Minste ærlige neste prototype:** Gjør R55s `b` til et internt, lokalt, kildebevarende spor i RustWorld (ikke en gratis parameter fra ekstern analytiker), med faktiske fase-comparison events, målerregister og minst to ulike fysiske veier. Tester må få Core til å oppdage ikke-null F, selv be om tilgang og nekte å erklære «samme sluttgraf = samme fysiske tilstand». Bevar råevent-hash, lokale klokker, avslag, resource cost og true holdout. Denne prototypen vil fortsatt være en valgt digital naturmodell, ikke kvantegravitasjon.

**Fundamental oppgave:** Utled fra P0/P1a en virksom lokal kontakt-/aktualiseringsregel, og vis (a) entydig eller empirisk fysisk utvalgt JA, (b) stabil, komposisjonsriktig sannsynlighetsstruktur og Born, (c) romtid/Lorentz/3+1/gravitasjonskobling som målte regimegrenser, og (d) termodynamikkens kilder til riktige historie-/ensemblepiler. De kan ikke innføres i en Python-representasjon og senere merkes «utledet».

## 11. Reproduksjon — alle HELE filer og verifiserte kontroller

På denne grenen under `experiments/roger/`:

1. `roger_r50_phase_gauge_preparation_ensemble_no_go_2026_11_04.py` — rasjonalt kompleks fase, eksakt blandingsforberedelse og ikke-linearitetsvitne.
2. `roger_r51_composite_positivity_operational_no_go_2026_11_04.py` — lokal positiv transpose og negativ Bell-partial-transpose.
3. `roger_r52_contact_birth_phase_holonomy_2026_11_04.py` — 65 536 Z4-gauge-kontroller av sløyfefødsel og orienteringsfri sammenligning.
4. `roger_r53_two_form_conformal_dimension_no_go_2026_11_04.py` — Weyl og power-Maxwell d=3,4,5,6,8,12.
5. `roger_r54_phase_decorated_confluence_critical_pair_2026_11_04.py` — 38 connected source graphs, 15 104 phase assignments, 65 536 relabel-kontroller og eksakt 192/256 sti-konflikt.
6. `roger_r55_reversible_phase_provenance_completion_2026_11_04.py` — 4096 fulltilstander, 1 048 576 gauge-kovarianskontroller, konstruktiv reversibel kildeproveniens.

**Greg:** Hvert enkelt forsøksprogram kjørt PASS. **Hele den siste, samlede testkjøringen** — inklusive eksakte JSON-objekter for alle seks programmene og SHA-256 for hver kjørte kildefil — er bevart som [`research/roger/results/2026-11-04_R50_R55_GREG_FULL_VERIFIED_REGRESSION.json`](https://github.com/martintommerstigen/GTRCM/blob/research/roger-r50-r54-individuation-composition-2026-11-04/research/roger/results/2026-11-04_R50_R55_GREG_FULL_VERIFIED_REGRESSION.json). R50 hadde en første påstandstest som sammenlignet SymPy-uttrykk syntaktisk uten å forenkle en ekvivalent brøk; den ble korrigert til eksakt `simplify(...)=0`, kjørt PASS og utvidet med direkte `F(2z)≠2F(z)`. Ingen naturdata ble tilpasset ved denne matematiske kontrollen.

**Uavhengig Wolfram:**
- R50: `76i√3/425` nøyaktig.
- R51: Bell-partial-transpose eigen `{-1/2,1/2,1/2,1/2}`.
- R53: Weyl-kansellering `Ω^(d−4p)` med `p=d/4` for d=3,4,5,6,8,12, og andre resultater for p=1.
- R54: 38 connected graphs fordelt `16,15,6,1`, 192/256 uflate sti-konflikter, 4^{E−3} gaugeklasser.
- R55: omfattende intern selvstendig Git/Greg-eksakt kontroll; Wolfram ikke brukt til hele millionløkken.

**Kontroller mot originalt kildearbeid:** Eik R34s faktiske lokale rewrite-kode ble kjørt på Greg og terminalen sammenlignet med R54s alternative komponenttilnærming for alle 64 grafer: identisk i samtlige tilfeller. R52 er eksplisitt avledet fra, ikke en erstatning for, Eik R81.

**Kjøring:** På Greg i `/home/olliver/Dokumenter/GTRCM`: `python3 roger_r5X_...py` for hver. Etter GitHub-kloning: `python3 experiments/roger/roger_r50_...py` osv. R50, R51 og R53 krever `sympy`. De andre kjører i standard Python.

**Avgrensning:** Mac ble ikke kontrollert i denne undersøkelsen. Ingen eksperimentelt bekreftet full naturlov er funnet; dette dokumentet gir en konkret konstruktiv-betinget overgang og et skarpt, etterprøvbart fysisk kontakt-konfliktvitne som neste GTRCM må kunne håndtere.
