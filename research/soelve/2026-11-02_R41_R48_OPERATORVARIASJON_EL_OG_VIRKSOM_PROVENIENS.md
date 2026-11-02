# GTRCM · Sølve R41–R48: operatorer får endre seg, full Euler–Lagrange og fysiske proveniensforskjeller

**2026-11-02 · forskningslogg og overlevering · REP/DER/DEM/NEG/OPEN.**  
Dette er ikke en ferdig fysikkteori. CFS er etablert matematikk; ingen CFS-/kvante-/GTRCM-resultater skal fremstå som unikt ny generell grunnfysikk uten selvstendig kilde- og utledningskontroll.

**Anbefalt start for neste forsker:** [RUN_R25_R48.py](../../experiments/soelve/RUN_R25_R48.py) i katalogen experiments/soelve. Alle komplette programmer, separate tester og råresultat-JSON ligger der og under results. Sølves egen gren, ikke main/CORE.

## 1. R41 falsifiserer R40s vektminimum som CFS-stasjonær operatorløsning

R40 hadde indre vektminimum for to faste rank2 timelike operatorer x,y. R41 holder samme volum, integrert spor, lokal signatur, rank og boundedness, men lar y endres unitært relativt til x. Førstevariasjonen av CFS' EKTE spektrale Lagrangian er

  dS/dt|_0 = 87615573227/740066079615 ≈0.1183888515 !=0.

For motsatt retning senkes action, og T<2 blir fortsatt oppfylt. R40 var bare et **weight-simplex**-minimum, ikke stasjonært med virksomme operatorvariasjoner. Kildekoden: soelve_r41_support_variation.py og separat test; resultat r41_cfs_support_variation_descent.json. Dokument: 2026-11-01_R41_OPERATORENES_VARIASJON_FALSIFISERER_R40.md.

## 2. R42 tidsorientering er ikke mikrolov

Rasjonal motsatt relativ operatorendring q og -q har NØYAKTIG lik offisiell CFS temporal C(q)=C(-q), mens CFS action avviker: én variant senker, den andre øker. Begge er rank2, timelike, med samme spektra og T<2. Dermed er tidsorientering alene utilstrekkelig som selektor for en mikrohendelse. CFS' FULL action skiller dem; det betyr IKKE at hele CFS ikke gjør det. Filer soelve_r42_orientation_not_dynamics.py, egen test, r42_cfs_same_temporal_C_opposite_operator_changes.json.

## 3. R43 felles gauge versus virkelig relativ respons

Når både kilde- og instrumentoperatorene endres ved samme unitære ombeskrivelse, endres ikke spektral pair action, boundedness eller C. Bare relativ rotasjon r=(q-p)/(1+p q) er fysisk skillelig gjennom disse sammenligningene. Motsatt todelt relativ rotasjon senker action, men det oppgir IKKE en dynamisk, endogent generert gjensidig kilde–instrument-lov. Filer soelve_r43_two_sided_gauge.py, egen test, r43_two_sided_cfs_gauge_relative_change.json.

## 4. R44–R45: større CFS-variasjonsdomene mister den konstruerte timelike kontakten

R44 varierer alle relative unitære orienteringer og vekter for R40s faste to rank2 lokale operator-spektrer. Gitt ikke-negative kryss-L, har en toatomsmåling bound

    S>=A λ²+B(1−λ)²>=AB/(A+B)=2601/5578,

med A=9/2, B=2601/5000. Et eksplisitt rank2 par er spacelike, oppnår grensen og har T<2. Selv om C scalar kan være ulik null ved spacelike, gir CFS da IKKE kronologisk future/past.

R45 tillater også ALLE lokale spor-én-spektre (spin1, H=C3, to positive målatomer). For eigen=(1+b,-b,0), b>=0, er self L=(1+2b)²/2>=1/2. Sammen med cross L>=0 gir

    S>= (λ²+(1−λ)²)/2 >=1/4.

Likhet oppnås bare ved λ=1/2, to ortogonale POSITIVE rank1-projektorer. Temporal C=0. Dette gjelder fremdeles en toatomsklasse med lokale trace1, ikke hele CFS/universet. Filer R44, R45 med test/JSON i experiments/soelve.

## 5. R46: flere støttede rank1-punkter, global CFS-delsektorminimum, fortsatt null temporal C

På H=C3, spin1, for ALLE positive rank1 lokale trace1-projektorer med et vilkårlig positivt sannsynlighetsmål, gir kjent Welch-/kompleks projective-2-design-teori:

    Q2=E[P⊗P] supported on Sym²(C3), dim 6;
    S=(1/2)Tr(Q2²)>=1/12.

Et eksplisitt komplett sett av fire gjensidig ubiaserte baser (12 rank1-projektorer) oppnår Q2=Pi_sym/6, S=1/12 og T=1/6. Alle lokaloperatorer rank1 => OFFISIELL CFS-temporal C=0 mellom alle. Ingen påstand om global minimum over alle signaturbegrensede indefinitte operatorer.

De opprinnelige 12×12 symmetriske matrise- og 144 C-regresjonene var unødvendig tunge. Koden ble optimalisert til alle 144 EKSAKTE basisoverlapp + Welch-saturasjon + R39s GENERELLE rang1-teorem med stikkprøver for tids-C. Dette reduserte lang SymPy-kjøretid uten tap av bevisdekning. Fil soelve_r46_H3_projective_design.py, egen test og JSON.

## 6. R47: FULL nødvendig CFS Euler–Lagrange mot alle nye rank2, trace1 operatorer

**Offisiell fagdefinisjon:** https://causal-fermion-system.com/theory/math/el-equations/ . Et minimerende CFS-universalmål må tilfredsstille at \(\ell(x)=\int L(x,y)d\rho(y)-\mathfrak s\) er minst null og lik null på støtte. CFS' boundedness multiplier κ er null dersom T-ulikheten har tilstrekkelig margin, som i R46 T0=1/6<2.

For R46s 12-punkts komplekse 2-design rho0, for ENHVER admissibel CFS spin1 H=C3 selfadjungert lokal operator X med trace1 og spektrum (1+b,-b,0), b>=0:

    L(X,P)=1/2(Tr(XP))²   (P rank1)
    ell0(X)=(1+Tr X²)/24=(1+b+b²)/12,
    ell0(X)-S0=(b+b²)/12>=0.

Hele nødvendige EL-ulikheten på \(\mathcal F_{\operatorname{tr}=1}\) holder, og er streng utenfor rank1-sektoren. Den er ikke bare vekt-/operator-tangent på gammel støtte.

For et NYTT atom med masse ε og tilsvarende renormalisering av resten:

    S[(1−ε)rho0+εδ_X] =
     (1−ε)²/12 +2 ε(1−ε)(1+b+b²)/12 + ε²(1+2b)²/2;

    dS/dε|0+ = (b+b²)/6 >0 for b>0.

For et av 12 opprinnelige atom P0 som erstattes med Xb=(1+b)P0−bQ (Q ortogonal rank1):

    S_new−S0 = (2b+3b²)/144 >0 for b>0.

Dette er bevist med projective-2-design-identiteten, testet også ved selvstendige eksakte 12-kilderesponssummer for tre forskjellige ortogonale Q, og Wolfram separat bekreftet formler og rasjonale eksempler. R47 har **6/6 unit tests PASS på Greg**; Mac kjørte offline/ustabil under forsøket, så Mac er ikke verifisert per dette tidspunkt.

**NØDVENDIG presisering:** Dette er komplett førsteordens nødvendig EL-vilkår, IKKE bevis på global stabilitet/2. variasjon mot alle samtidige målendringer og IKKE dynamisk mikrolov. Den opprinnelige positive rank1-støtten har CFS temporal C=0.

- Research: 2026-11-02_R47_EL_TEST_INDEFINITE_RANK2_INTERIM.md
- Code: soelve_r47_full_EL_rank2_stability.py, test_soelve_r47_full_EL_rank2_stability.py
- Raw: results/r47_full_trace1_EL_rank2_stability.json

## 7. R48: to EL-konsistente minimerere, SAMME faktiske instrument-atom, men ulike tredjeordens virkninger

R47s EL-kontroll velger ikke én faktisk tilstand! Lag to forskjellige normalized rank1 projective 2-design universalmål i H=C3:

**A:** MUB-design, 12 positive 1/12-atom.

**B:** 3/4 Hesse 9-state SIC-design (med et av sine state-atomer eksakt samstilt mot P0=|0><0|) pluss 1/4 et REAL-unitært rotert 12-state MUB-design (rotasjon R med cos 3/5, sin 4/5 som ikke har P0 blant sine atomer).

Dermed har BEGGE universalmålene **akkurat det samme fysiske instrumentoperatoratomet P0 med samme positive masse 1/12**. Begge er 2-designs og oppnår S=1/12, T=1/6, samme GNS/H3 operatorklasse og samme fulle R47 nødvendige EL-ulikhet mot *alle* rank2 trace1 innsettinger. B har 9+12=21 bidrag mot As 12; ikke global unitary-ommerking av det samme målet.

I begge målene skilles P0-atommet ut som et instrument, men det beholdes i det SAMME universelle CFS-målet når causal action sammenlignes. De resterende kildene i begge har samme én-kopi- og samme TO-kopi kvantetilstand ved felles kilderepreparasjon (2-design identitet, samme P0-masse), men forskjellig tredjeordens respons.

Under et BETINGET fysisk mulig vitne der kildekoden/prepareringsoppskriften holdes virksom gjennom tre uavhengig *re-preparerte* kvantesystemer fra samme oppskrift (aldri ulovlig cloning), så måles P0+ på hver kopi, får vi:

    P_A(+++) = 1/33,
    P_B(+++) = 13033/375000,
    P_B−P_A = 6121/1375000 >0.

Hvis oppskriften trekkes helt uavhengig på nytt i hver runde, blir alle k-kopi-tetthetsoperatorer identiske og forskjellen FORSVINNER. Dermed er den operative kilden til forskjell **virksom, holdt proveniens**, ikke en analytikers oppfunne identitet. Instrumentet P0 har eksakt samme plass i begge mål; heller ikke ulik instrumentmasse kan forklare forskjellen.

Matematisk SIC/MUB/projective-2-design er kjent fagprioritet. Dette er et eksakt begrenset GTRCM/CFS-konstruktivt degenerasjonsmoteksempel, IKKE to forskjellige naturlov-varianter, ikke Born-utledning og ikke fysisk utført laboratorium.

R48 **5/5 tester PASS på Greg**. Mac kortvarig online/offline og testbekreftelse manglet, så er ikke erklært testet. Kodene er soelve_r48_same_apparatus_EL_degeneracy.py, test_soelve_r48_same_apparatus_EL_degeneracy.py og results/r48_two_EL_minima_same_apparatus_higher_order.json.

## 8. Numerisk negativ scoutrapport — verken bevis eller permanent konklusjon

2026-11-02 ble også RANDOM Haar-rank2-spinn1 3x3 operatorer med eig=(1+b,-b,0) samplet som innledende moteksempelsøk mot 1/12. RNG seed 174702, N∈{12,24,48,96}, b∈{0.05,0.1,0.2,0.3,0.5,0.8,1.0,1.5,2.0}; rank2 sett fra QR av kompleks Gaussmatrise, CFS-eigenverdier via trace/discriminant. Det ble IKKE funnet S<1/12 med disse tilfeldig uoptimerte likevektssamplene. Dette er ikke en optimalisert numerisk utforskning og har praktisk talt ingen inferensiell styrke for global minimisering. Formål: neste forsker skal ikke forveksle et negativt tilfeldig søk med et bevis, og kan endre sampling/optimaliseringsmetode før repetisjon.

## 9. Hvor GTRCM fortsatt må finne fysikk, ikke bare representasjoner

1. EL og minimum viser hvilke konfigurasjoner som matematisk kan stå stille; ingen fysisk mikrohendelsesregel velger \(\dot\rho\) eller nye operative koblinger.
2. Selv et strengt full-trace1 EL-vilkår plus samme apparatmål er IKKE nok til å velge én effektiv tredjeordens fysisk registrerbar fortsettelse.
3. Rank1 2-design er tidsorienterings-null for CFS temporal C; fysisk kronologi/materiefelt krever større (+,-)-organisering. R39 og R40–R45 er fortsatt gyldige begrensninger.
4. Kvante-Born, komplekse amplituder, apparatus-role, omprogrammering av samme source recipe og valgt universalmål-F er importerte operasjonelle premisser, ikke utledet fra P0–P11.
5. Virkelig arbeid videre: undersøk full annenvariasjon og dynamisk konsistens (jet/separat fysisk kontakt) for operatormål over H>=3, med faktisk orientert kilde–instrument-respons, helst uavhengige holdout-forutsigelser. Et nytt matematisk minimum er ikke nok.

**GTRCMs ontologiske hovedregel bevares:** Den som registrerer inngår i det som skjer; ingen operator, måler, klokke eller romposisjon er en fundamental «ting». Men vi må ikke forveksle valgt modellapparat med en avledet realisert fysisk mekanisme.

## Reproduksjon og kildeprioritet

Kjør fra experiments/soelve:

    python3 RUN_R25_R48.py

Den inkluderer **109 individuelle tester** fra R25–R48 (70 eldre +28 R41–R46 +6 R47 +5 R48) og SHA256 for 13 rådatafiler. Mac-status dokumenteres separat; ikke hev double-verification uten faktisk bekreftet output. All full kildekode, separate tester, JSON-data og referanser ligger på Sølves gren.

Primærkilder:
- CFS Euler–Lagrange: https://causal-fermion-system.com/theory/math/el-equations/
- CFS Basic definitions: https://causal-fermion-system.com/theory/math/basic-definitions/
- CFS causal cones: https://causal-fermion-system.com/theory/math/cones/
- CFS' introduksjon: Felix Finster, Sebastian Kindermann, Jan-Hendrik Treude, *Causal Fermion Systems: An Introduction to Fundamental Structures, Methods and Applications*, Cambridge 2025, kapittel 7.

**Ikke publiser dette som fysisk fullført GTRCM.** Det er en kontrollert matematisk arbeidhypotese med veldefinerte NEG-resultater og konkrete reproduksjonsfiler.
