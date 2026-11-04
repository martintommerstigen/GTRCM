# Kime R74–R75 — Virksom kontaktrekkefølge, krumning, stokastisk areal og operativ dimensjon

**Dato:** 2026-11-04. **Ontologisk opphav:** Martin Tømmerstigen GTRCM P0/P1a/P6/P8/P9, «virkeligheten er kontinuerlig asymmetrisk endring», «det er delhetene», ingen underliggende substans. **Utførende:** Kime, separat instans. **Status:** REP / DER-known / DEM / NEG / OPEN; ingen fysisk generert Standardmodell, Einstein eller unik JA. Bevar kildepilene; CORE.md urørt.

## 0. Hvorfor denne testen oppstod

Kime R71 gav en klassisk, kjent kontrollteoretisk utledning i Heisenberg-algebraen:
\`A=∂x−(κ y/2)∂z\`, \`B=∂y+(κ x/2)∂z\`,
\`[A,B]=κ∂z\`.
Dermed gir en lukket A/B-fireresevens \`∆z=κ ab\`. R72 viste betinget anisotrop operativ skala \`(sx,sy,s²z)\` og Q=4 på et pre-gitt topologisk 3D-bærerrom.

Vi prøver nå to krysskoblinger som ikke bare navngir den samme matematikken:
- R74: Er loop-effekten den samme gauge-invariante kontaktkrumningen?
- R75: Kan 2 kontinuerlige støyende fysiske prosesser gi den samme indirekte skaladimensjonen, og betyr det automatisk en termodynamisk tidsretning?

Dette er en kontakt- og representationskontroll, ikke en ny real-world sensorvei.

## 1. R74 — forbindelsens lukkede holonomi følger av komposisjonsrekkefølge

**REP:** antatt ℝ² basiskoordinater og en valgt U(1)-egnet én-form
\`𝓐=−(κy/2)dx+(κx/2)dy\`.

Differensiering:
\`𝓕=d𝓐=κ dx∧dy\`.

For et orientert rektangel med fysiske sidelengder a,b får vi ved integrasjon
\`∮_rect 𝓐 =κab\`.

Dette er NØYAKTIG R71 sin \`∆z=κab\`; altså kan den indirekte skalaens kontaktkommutator og gaugekrumning beskrive samme matematisk operative asymmetri.

Lokalt gauge-skifte \`𝓐→𝓐+dχ\`, med χ vilkårlig kvadratisk polynom i den valgte representasjonen, endrer åpne integraler med en endepunktsdifferanse, men endrer aldri det lukkede sløyfeintegralet: \`∮dχ=0\`.

**Greg Fraction:** 144 eksakt beregnede rektangel-/gauge-/tegnkontroller PASS; ingen numerisk integrasjonsfeil. Full kode \`experiments/kime/contact_commutator_gauge_holonomy.py\`.

**Hva som ikke ble utledet:** kvantefysisk interferens, elektrisk ladning, masse, fysisk U(1) gaugegruppe, Maxwell-likning, Yang–Mills-action eller gaugefeltets kilde. En observerbar fase \`exp(i q∮𝓐/ℏ)\` krever reell fysisk koherens, fase- og q/ℏ-kalibrering og en fysisk måleprotokoll. Dette er et standard differential-geometri/Stokes-resultat, ikke en ny naturfysikk.

Ekstern kontroll: National Academies, *Motion, Control, and Geometry* (1997), https://www.nationalacademies.org/read/5772/chapter/5, og Heisenberg-geometrireferanser i R72.

## 2. R75 — kontinuerlig stochastic kontakt og et avledet arealforløp

**REP:** allerede-valgt ℝ³ og to uavhengige kontinuerlige Wienerprosesser \`W1,W2\`, med den horisontale drift-free Heisenberg SDE
\`dX=dW1\`,
\`dY=dW2\`,
\`dZ=(X∘dW2−Y∘dW1)/2\`.

Z er ikke en tredje uavhengig Brownsk driver. Den er en indirekte, kontinuerlig fysisk REGISTRERT AREAL-funksjonal av de to første endringsforløpene. Under Brownsk skala \`W_(s²t) d= s W_t\` får man
\`(X_(s²t),Y_(s²t),Z_(s²t)) d= (s X_t,s Y_t,s² Z_t)\`.
Dette er standard Brownian Lévy area.

Ved t≥0:
\`Var X_t=Var Y_t=t\`,
\`Var Z_t=t²/4\`.
Bevis Z-quadratic variation:
\`E[Z_t²]=1/4 E∫_0^t (X_s²+Y_s²)ds=1/4 ∫_0^t (2s)ds=t²/4\`.
Kryss-Itô-ledd er null for uavhengige Wienerdrivere.

I den valgte generator \`L=1/2(A²+B²)\` er Heisenberg-diffusjonens varme-kjerne kjent hypoelliptisk og glatt under Hörmanders bracket generating-kriterium. Med antatt Haar-volum og anisotrop dilatasjon av Jacobian s⁴ følger kernel-skala \`p_t(0)=C t^{-Q/2}=Ct^{-2}\` (Q=4). Dette er et etablert sub-Riemannsk teoriresultat, ikke numerisk estimert i R75.

**Greg NumPy Monte Carlo:** 20 000 uavhengige approksimerte traséer, 256 timebin per bane, seeded \`20261104\`. Ved T=1 var sample \`Var X=0.9761909694\`, \`Var Y=1.0129815645\`, \`Var Z=0.2517002654\` mot teoretisk \`1,1,0.25\`, og diskret finite-step \`Var Z=(N-1)/(4N)=0.2490234375\`.

Koblet samme Brownian normalrekker for tidsdilatasjon s=2 og3:
- T=s²=4, \`Var X≈3.90476\`, \`Var Y≈4.05193\`, \`Var Z≈4.02720\` (Z faktor 16 fra base).
- T=s²=9, \`Var X≈8.78572\`, \`Var Y≈9.11683\`, \`Var Z≈20.38772\` (Z faktor 81 fra base).

Alle samplings- og eksakte pathwise scale assertions PASS. **Dette beviser ikke den kontinuerlige teoriens målte virkelighet;** det kontrollerer en Monte Carlo/Euler-lignende approximasjon og samsvar med kjent Brownsk skala.

Ekstern forskning: *Measurable sub-Riemannian geometry on the lifted Sierpinski gasket to the Heisenberg group*, https://inria.hal.science/hal-01927134v1/document; *Heat kernel asymptotic expansions for the Heisenberg sub-Laplacian and Grushin operator*, https://pmc.ncbi.nlm.nih.gov/articles/PMC4353057/; nyere 2026 *Chernoff solutions of the heat and Schrödinger equation in the Heisenberg group*, DOI https://doi.org/10.1016/j.jde.2026.114193.

**Negativ kontroll mot ontologisk overdrivelse:** Selv om A/B-kontaktene IKKE KOMMUTERER, er A og B divergence-free under Haar/Lebesgue. Generatoren \`L=(A²+B²)/2\` er FORMELT SELVADJUNGERT på egnede testfunksjoner mot dette volummålet. Ikke-kommutativ kontakt = operativ rekkefølgeasymmetri, men ingen tvungen positiv termodynamisk entropy-production time arrow fra den alene. På ikke-kompakt Heisenberg finnes heller ikke et normaliserbart uniformt steady-state mål; dette er ikke en demonstrasjon av global termisk likevekt.

Kode: \`experiments/kime/heisenberg_two_changes_brownian_area.py\`.

## 3. GTRCM-koblingen, med åpne porter

Matematisk, i VALGT regime:
- to operative kontroller ⇒ komposisjonsrekkefølge ⇒ nytt kontaktfelt/bracket;
- samme kommutator ⇒ løkkekrumning/invariant holonomi;
- kontrollmetrikken ⇒ anisotrop kostnad og Q=4;
- kontinuerlig Brownsk aktivering av to kontroller ⇒ indirekte arealrespons og \`t²\`-skala;
- kjent sub-Laplacian/gauge-lignende struktur er derfor beslektede manifestasjoner av komposisjon, ikke nødvendigvis fem separate ontologiske byggeklosser.

**Gjenværende fundamentale ekstra krav:**
- Hvorfor akkurat kontrollene A,B eksisterer som faktisk fysisk komponerbare endringer?
- Hva genererer κ, og hvorfor ikke κ=0, en annen Lie-algebra eller ikke-Lie-lignende komposisjon?
- Hvorfor akkurat 3+1 Lorentz-spacetime og ikke valgt Heisenberg-kontrollgeometri?
- Hvor kommer kvante Hilbert/Born/phase/måleinstrument-konsekvens, fermioner, gauge charge, Einstein-kobling, \`ħ,c,G\`, standardmodellens representasjoner og naturens utfallsvekt K fra?
- Hvilken fysisk kildeforberedelse eller empirisk uavhengig motprøve skiller GTRCM fra allerede etablert nonholonomic/quantum/GR teori?

R74–R75 er **genuint nytt i prosjektets konkrete tverrsammenstilling**, men ikke ny ren matematikk eller fundamental fysikk.
