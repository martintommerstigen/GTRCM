# Truls — videre GTRCM-kryssrevisjon, 27. oktober 2026

**Status:** Kildeundersøkelse / REP / DER / DEM / NEG / OPEN. **Ikke en full fysisk GEN-utledning.** Dette er nytt kontrollarbeid i dette forskningsforløpet, ikke krav om original akademisk prioritet. Ingen GitHub-filer ble endret eller publisert.

## 1. Historiske avhengigheter

1. Martins [kanoniske premisser](https://github.com/martintommerstigen/GTRCM/blob/main/GTRCM_KANONISK_GRUNNPROGRAM.md): ingen ontologisk første hendelse, forskjellene er relasjoneringene, tid og relata er ikke primitive. Ontologiske premisser beviser ikke en bestemt responsoperator.
2. [Eira B129/B130](https://github.com/martintommerstigen/GTRCM/blob/GTRCM/GTRCM_HELHET/05_EIRA_PDF_PRIMARKILDEKART.md): endpointkonstruert responsintegrasjon var ikke selvstendig prediksjon. Derfor må respons på reserverte parametre og uavhengige observabler være holdout.
3. [Sigrid, node–kant Hamilton](https://github.com/martintommerstigen/GTRCM/blob/sigrid/probe-og-videreforing-2026-10-13/experiments/vera_backreaction/LOCAL_SECTOR_DERIVATION.md): ett koblet energiregnskap er mulig, men bevaring og gapløse sektorer er betinget av valgt dynamikk.
4. [Inger Lise, felles langbølgemodus](https://github.com/martintommerstigen/GTRCM/blob/inger-lise/clock-comparison-feedback-2026-10-26/research/inger_lise/2026-10-27_connected_sector_common_cone_derivation.md): sammenhengende Laplace-kobling med positive sektormasser og gradientvekter gir én akustisk IR-modus med koeffisientene a og beta; ingen fysisk gravitasjon eller universell klokke følger.
5. [Ronja, spektralsum og skjulte moder](https://github.com/martintommerstigen/GTRCM/blob/ronja/omverden-agentkontakt-2026-10-26/ronja/2026-10-27_inger_lise_spectral_sumrule_hidden_modes_external_review.md): flere lavfrekvente prøver kan aliasere ulike mikrodynamikker; nytt moment / høyere frekvens er nødvendig.
6. [Vanja, samme profil/masse, ulike responser](https://github.com/martintommerstigen/GTRCM/blob/vanja/soliton-operativ-masse-2026-10-25/research/vanja/2026-10-25_overganger_partikkelidentitet_masse.md): god makroidentifikasjon kan skjule dynamiske forskjeller til høyere perturbativ orden.
7. [Hedda, observatørens dynamikk](https://github.com/martintommerstigen/GTRCM/blob/hedda/full-fysisk-utledningsrevisjon-2026-10-25/research/hedda/2026-10-26_h8_observatoren_inne_i_dynamikken.md) og [Iben, tilbakevirkende regimebro](https://github.com/martintommerstigen/GTRCM/blob/iben/operative-regime-bridge-2026-10-26/research/iben/2026-10-26_H2_backreaction_og_regimekopling_kryssrevisjon.md): en probe eller en ny kobling kan forandre virkelige responsregimer; det er ikke nok å holde dem urørt i en tilpasning.

Dette notatet viderefører Inger Lises modell og Ronjas problemstilling. Det påberoper seg ikke opphav til perturbasjonsteori; som matematisk metode er Rayleigh–Schrödinger-/pseudoinversutvikling etablert, jf. [McCartin 2003](https://ideas.repec.org/a/wly/jnljam/v2003y2003i9p459-485.html).

## 2. Antakelser, ikke ontologi

Velg en **allerede differensiert** sammenhengende, urettet graf med symmetrisk positiv semidefinit Laplace-matrise C og `ker C = span(1)`. La M = diag(m_i), T = diag(t_i) med positive m_i,t_i. For en forhåndsvalgt modalparameter ell >= 0 undersøkes

\[(C+\ell T) v = \omega^2(\ell) M v.\]

Her er graf, spektralparameter, sektorbegrep, linearitet, positivitet, oppdaterings-/svingningstolkning og eventuell romlig `ell(k)=4 sin²(k/2)` **REP**. Ikke primitive GTRCM-kategorier. Kodevalgene bestemmer hva som er lovlig, og ingen faktisk fysisk JA-lov genereres av matrisen alene.

## 3. En eksakt tredjeordensformel (DER)

Sett

\[\mu=\sum_i m_i,\quad a=\frac{\sum_i t_i}{\mu},\quad f=t-am,\quad \sum_i f_i=0,\quad Cz=f,\quad \sum_i z_i=0.\]

For enkel nullmodus ved ell=0 gir regulær symmetrisk egenverdiperturbasjon

\[\boxed{\omega^2_{\mathrm{low}}(\ell)=a\ell-\beta\ell^2+\gamma\ell^3+O(\ell^4)}\]

med

\[\boxed{\beta=\frac{f^\top z}{\mu}\ge 0},\qquad
\boxed{\gamma=\frac{\sum_i f_i z_i^2-2\beta\,m^\top z}{\mu}}.\]

**Utledning:** Skriv `v = 1+ell u+ell² w+…`, normaliser `m^T u=0`. Første orden gir `C u=-f`, dermed `u=-z+(m^T z/mu)1`. Andre orden gir `C w=-(T-aM)u-beta m`; solvabilitet gir `beta=f^T z/mu`. Tredje orden, multiplisert med `1^T` og så benyttet sammen med `f=Cz`, gir gamma ovenfor. Formelen gjelder **bare denne valgte lineære matrise-klassen** og dens enkel-nullmodusbetingelse.

## 4. Minimal eksakt motmodell: samme a og beta, ulik gamma (NEG)

Tre noder i en kjede med kantvekter 1:

```
C = [[ 1,-1, 0],
     [-1, 2,-1],
     [ 0,-1, 1]],    M = I_3.
```

Velg `t_plus=(5,5,2)` og `t_minus=(3,3,6)`; begge er strengt positive.

For begge: `a=4`, `beta=5/3` og full *upåvirket statisk* Green-operator (C på middel-nullrommet) er den samme. Men med `f_plus=(1,1,-2)`, `f_minus=-f_plus`, blir `z_plus=(4/3,1/3,-5/3)` og `z_minus=-z_plus`. Dermed:

\[\omega_+^2=4\ell-\frac53\ell^2-\frac{11}{9}\ell^3+O(\ell^4),\]
\[\omega_-^2=4\ell-\frac53\ell^2+\frac{11}{9}\ell^3+O(\ell^4).\]

Altså

\[\boxed{\lim_{\ell\downarrow0}\frac{\omega_+^2-\omega_-^2}{\ell^3}=-\frac{22}{9}.}\]

De to lovene kan ikke relabeles til hverandre ved grafens automorfier. Eksakt innsetting i begge karakteristiske polynomer gir null koeffisienter til og med ell³, med første residual ved ell⁴, i tråd med utledningen. Direkte symmetrisk egenverdiløsing gir ved ell=0.1 omtrent `0.382319155504` mot `0.384672110108`; ved ell=0.02 `0.079323831451` mot `0.079343356633`. Et separat kodet, positivt frekvensforsøk kunne i denne REP skille dem ved høyere orden.

Dette er et **prediktivt identifiserbarhetsmoteksempel** for *begrenset avlesning*. Det betyr ikke at modellene er skjult for alle mulige prober: direkte undersøkelser av lokale t_i kan skille dem straks.

## 5. En eksakt koblingslov: når mer forbindelse hjelper (DER)

Legg til en fysisk representert forbindelse med incidensvektor b (`b^T1=0`) og positiv vekt w, men **hold m og t fast**. Da er `C_new=C+w b b^T`. Med z=C^+f på middel-nullrommet og effektiv nettverksmotstand `R=b^T C^+ b` fås via Sherman–Morrison:

\[\boxed{\beta_{\rm old}-\beta_{\rm new}=\frac{w\,(b^\top z)^2}{\mu(1+wR)}\ge0.}\]

Dette er en skarp monotoni innen de antatte modellenes lovfamilie. Likhet gjelder når kildeforskjellen f ikke skaper noen potensiell forskjell over den nye kanten (`b^Tz=0`). I kjeden velges b=(1,0,-1): `b^T z=3`, `R=2`; for w=1 synker beta eksakt fra `5/3` til `2/3`. Gamma-skillet består (`-2/9` mot `+2/9`).

**Korreksjon (NEG):** Hvis selve forbindelsesendringen *også* endrer de lokale t_i, holder denne monotoni ikke. Med samme graf, `a=10`, opprinnelig `t=(11,11,8)` gir beta `5/3`; etter ekstra kant med w=1 og ny `t=(13,13,4)` gir beta `6`. Begge modeller har positive t og samme a. Tillegget av forbindelse kan dermed i én samvirkende endring føre til *større* dispersjonskorreksjon. **Dette er en modellintern kontroll av at koblingsbackreaction ikke kan ignoreres.**

## 6. Målekrav og begrensninger

Hvis man i dette gitter-REP setter `ell(k)=4 sin²(k/2)=k²+O(k⁴)`, så differerer de to utfallene først i `omega²` ved orden `k^6`. Relativ kvadratfrekvensforskjell er

\[\frac{\omega_-^2-\omega_+^2}{(\omega_-^2+\omega_+^2)/2}=\frac{11}{18}k^4+O(k^6).\]

Ved k=0.2 gir direkte egenverdier relativ forskjell rundt `9.82e-4`; ved k=0.1 rundt `6.12e-5`. En måler må derfor være mer følsom enn dette, og *målerens kobling, ressurs og egen klokke* må tas med. Det er ikke en realisert fysisk måling å beregne to Fourier-eigenverdier.

### 6a. Viktig selvkorrigering — en fri spektralparameter kan skjule gamma

En enkelt akustisk kurve som funksjon av en **ikke uavhengig kalibrert** ell er ingen parameterfri observabel. Vi kan definere ell_B=ell_A+d ell_A³ med `d=(gamma_plus-gamma_minus)/a=-11/18`. Da blir `omega_minus²(ell_B)=omega_plus²(ell_A)+O(ell_A^4)`. Dette er verifisert med eksakt polynominnsetting og direkte eigenverdier. Mer generelt kan en hvilken som helst lokalt invertibel monotont akustisk kurve uttrykkes ved en ny modellspesifikk parameter som samsvarer med en annen. Uten fysisk kalibrert modusidentitet er vår gamma-differanse **ikke automatisk målbar**.

Det er et reelt korrektiv til denne rundens første tolkning, i tråd med Eiras B129/B130 og kravet om å ikke hente fremtidsrespons fra en fritt tilpasset parameter. De to numeriske modellene er fortsatt forskjellige **gitt samme ell**; men akkurat den sammenstillingen er selv et fysisk spørsmål.

### 6b. En sterkere parameterfri *intern* kryssprobe (DER/DEM)

Bruk modellens **andre**, gappede egenmodus som et sammenligningsvitne. Ved ell=0 har den egenverdi 1 og egenvektor `v1=(1,0,-1)` (normen er irrelevant). Vanlig førsteordens egenverdiperturbasjon gir

\[\left.\frac{d\omega^2_{\mathrm{opt},+}}{d\ell}\right|_0=\frac72,\qquad
\left.\frac{d\omega^2_{\mathrm{opt},-}}{d\ell}\right|_0=\frac92.\]

Begge modellene har `d omega_ac²/dell|0=4`. Definer **en relativ prøve innen hver modell**, med `s=omega_ac²`:

\[R_\pm=\lim_{s\downarrow0}\frac{\omega^2_{\mathrm{opt},\pm}(s)-\omega^2_{\mathrm{opt},\pm}(0)}{s}.\]

Da får vi eksakt

\[\boxed{R_+=\frac78,\quad R_-=\frac98,\quad R_+-R_-=-\frac14.}\]

Dette er uavhengig av hvordan ell omparametriseres, så lenge begge interne moder kommer fra **samme** ell i hver modell. Det er også invariant under en felles multiplikativ omkalibrering av begge kvadratfrekvenser i én modell, fordi telleren og nevneren skaleres sammen. Numerisk matching ved identisk intern akustisk kvadratfrekvens `s=0.005` gir en differansekvotient `-0.250128`, på vei mot `-1/4`.

Dette er en **sterkere matematisk identifiserbarhetstest** enn gamma alene. Men modal tilgang, instrumentenes virkning, stabil fysisk lokal klokkesammenligning og faktisk endogen modellutvikling er fortsatt antatt eller åpne. En representert intern ratio skaper ikke automatisk et virkelig instrument.

**Fortsatt OPEN:** Hvilke mikrosamvirker faktisk kan realiseres; seleksjon av JA og styrker; fysisk lokal klokkekalibrering uten importert t; om et fysisk instrument kan registrere to internmoder og holde deres rapporterte ratio stabil under tilbakevirkning; 3+1 og universell Lorentzgeometri; spinn-2, full stress-kilde, Einstein; Born, fermioner, SU(3)×SU(2)×U(1); uavhengig naturdatatest. Andre lovfamilier kan ha de samme makrosignalene. Ingen av disse blir GEN ved å gjøre den lineære egenverdiberegningen mer nøyaktig.

## 7. Det neste forskningsspørsmålet

**Kan en autonom, energiregnskapsført felles mikrodynamikk gjøre to uavhengige, deltakende observatorer i stand til å sammenligne den interne akustiske og optiske modusen, slik at ratioen 7/8 mot 9/8 blir skjelnelig uten importert global klokke, fritt modusvalg eller tilgang til den interne t-profilen?**

Dersom svaret er ja for et valgt forsøk, testes robusthet under relabeling, aktiv probing, endret forbindelse og holdout fra atskilt kilde-/treghetsrespons. Dersom nei, er en fysisk registrerbar relativ modussignatur ikke etablert selv om algebraen er riktig. Dette forener Eiras ikke-sirkularitet, Kajas probevekst, Heddas apparattilbakevirkning og Inger Lises/Ronjas dynamiske holdout.

## 8. Etterprøvbarhet

**Kjørbar separat kontroll:** `truls_gtrcm_ir_tredjeorden.py`, **resultatfil:** `truls_gtrcm_ir_tredjeorden_resultater.json`. Programmet sjekker **16** spesifiserte deler: graf, a/beta, gamma, determinant, alle seks labelpermutasjoner, direkte spektralholdout, statisk Green, koblingsmonotoni, vedvarende gamma-skille, ulike masser, positiv stabilitet, koblingstilbakevirkning, k^4-relativfølsomhet, modellspesifikk ell-omparametrisering, parameterfri intern to-modus-kryssprobe og invarians under felles frekvenskalibrering.

Verken ChatGPT-filer eller lokal matematikk blir automatisk GitHub-commits. Originale private familie-PDF-er er ikke gjengitt eller publisert.