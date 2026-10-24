# Vilde Rolf — Seleksjonskandidat: endelig ytre transportkostnad OG radialt stabile bundne videreføringer

**24. oktober 2026. Status:** ONT (GTRCMs start), REP (radialt, representert regime), DER (betingede ulikheter), DEM (kjørt kode), NEG (moteksempler), OPEN (fysisk generator/lovseleksjon). Dette er IKKE en full avledning av fysikk eller en ny etablert lov.

## Kilder og sammenheng

- GTRCM: main/GTRCM_KANONISK_GRUNNPROGRAM.md, METHOD.md, OPEN_PROBLEMS.md, NEGATIVE_RESULTS.md, notes/2026-10-05_source_law_from_local_transport.md.
- Tuva: tuva/clock-holonomy-response-2026-10-21; NEG: reversibilitet, mønsterutvalg og operativ sammensetning velger ikke generelt fysiske lover.
- Kjente bestanddeler: Ehrenfest 1917/1918 om orbital stabilitet i vilkårlig dimensjon; https://www.lorentz.leidenuniv.nl/IL-publications/Ehrenfest.html ; MIT *Structure and Interpretation of Classical Mechanics* kapittel 5, https://mitp-content-server.mit.edu/books/content/sectbyfn/books_pres_0/9579/sicm_edition_2.zip/chapter005.html
- Motstand til uendelig / transiens: Grimmett, *Probability on Graphs*, https://www.statslab.cam.ac.uk/~grg1000/books/pgs-rev3.pdf ; Lyons/Peres, https://link.springer.com/chapter/10.1007/978-3-030-27968-4_2
- Viktig kritikk av dimensjonsbevis: https://www.sciencedirect.com/science/article/pii/S1355219804000802 ; 4D-stabile ringer i ikke-punktsymmetriske kilder: https://doi.org/10.1103/PhysRevD.101.124064 .
- Prioritet: Ehrenfest/effektiv motstand er kjent fysikk. Det nye arbeidet her er en eksplisitt GTRCM-krysskobling med et *uavhengig testbart* krav og synlige moteksempler. Ingen påstand om matematisk førstegangspublisering.

## Seleksjonskandidat, uten fundamental d

Et *allerede differensiert, isotropt* regime har radial shellkapasitet C(r)>0 for en bevart stasjonær flux J (som måles separat). Konstitutiv lov: q'(r)=-J/C(r), med rand ved uendelig når integralet eksisterer. Transportkostnad per enhet processparameter, normalisert: W_out=J²∫_{r0}^∞ dr/C(r). Dette er kvadratisk transportkostnad, ikke automatisk fysisk joule.

ANTAKELSE (sterk, avgjørende): den samme lokale q-gradienten gir kraft på en annen closure, f(r)=-g/C(r) radielt innover med g>0; sentralt konservativt testobjekt med treghetsparameter m>0 og angularmomentum ell. Verken m, g, K, konservativ respons eller varighet er utledet fra P0/D0.

Anta i et skalaregime C(r)=C0 r^nu med C0>0 og r>r0.

1. W_out endelig ⇔ nu>1 (integralet av r^(-nu) konvergerer).
2. f=-k/r^nu med k=g/C0. Ueff=ell²/(2mr²)+U(r), U'=k/r^nu. Sirkulær radius r0: ell²=mk r0^(3-nu). Radial egenfrekvens² kappa²=Ueff''/m=(3-nu)k/(m r0^(nu+1)). Omløpsfrekvens² Omega²=k/(m r0^(nu+1)). Streng lineær radial stabilitet ⇔ nu<3.

**Betinget utvalgsvindu:** 1<nu<3.

I en asymptotisk homogen, ikke-degenerert, normal isotrop d-dimensjonal Euklidsk kontinuerlig regime med lokale K→K0∈(0,∞), shellareal ~r^(d-1), gjelder nu=d-1. Da 2<d<4, som for heltallig d≥2 velger d=3.

Dette er *en seleksjon av en klasse effektive regimer*, ikke universets ontologisk fundamentale dimensjon. Normalt diffuse romregimer og euklidsk skallvekst er antatt. Finithet av energikostnad krever enkelt monopollignende kilde og ubegrenset ytre område; nettonøytrale 2D-systemer og endelige rom kan unnslippe.

## Uavhengig, parameterfri kryssprøve

Definer ytre motstand Rtail(r)=∫r^∞ du/C(u). Da f∝-Rtail'(r), og en sentral svakfeltbane gir

    kappa²/Omega² = 3 + r Rtail''(r)/Rtail'(r)
                  = 3 - d ln C / d ln r.

For Rtail∝r^(-chi), chi=nu-1:

    kappa²/Omega² + chi = 2.

Dette er en *test av sammekanal-broen*: Rtail må måles med en uavhengig transportprobe, mens Omega og kappa må måles via bevegelse av et annet testobjekt, uten å refitte kildekoblingen eller kalibrere én måling mot den andre. Den er ikke en ny universell naturlov og feiler uten svakfelt sentralbevegelse og f∝q'.

## Numeriske tester og moteksempler

Kjørbar DEM: to Python-filer ble laget og kjørt i denne samtalens /mnt/data/gtrcm_vilde_20261024: vilde_selection_window.py (standardbibliotek) og selection_test.py (SciPy). Publisering av selve kodefilene på GitHub ble avvist av verktøyets sikkerhetskontroll, så ingen ikke-eksisterende repo-fil skal lenkes. Kode og resultater er tilgjengelige som samtaleartefakter. Radial ODE, analytisk potensialkurvatur og skallintegral ble kontrollert.

For K(r) konstant:
d=2 => exterior kostnad divergerer; kappa²/Omega²=2 (stabil, men ikke lokaliserbar monopolkostnad).
d=3 => kostnad endelig; ratio=1 (begge).
d=4 => kostnad endelig; ratio=0 (marginal, ingen radiell restoring).
d=5 => kostnad endelig; ratio=-1 (radial ustabil).

Direkte radialODE m=ell=k=1, start (r,r')=(1.05,0.002), t opptil 80: d=2 r∈[.95383,1.05002], d=3 r∈[.95451,1.05005]; d=4 r øker lineært til1.21; d=5 r når4 ved t≈9.2548. Dette er modelldynamikk, ikke universets historie.

**Moteksempel 1: variabel K.** Med K(r)∝r^a er nu=d-1+a. d=2,a=1; d=4,a=-1; d=5,a=-2 gir alle nu=2 og passer begge krav. Kravet genererer derfor **ikke** geometrisk d=3 uten ekstra premiss om homogen ikke-degenerert asymptotisk K. Ved d=3.5, a=0 passer også begge krav: heltallstopologi er et eget antatt regimevilkår.

**Moteksempel 2: flere krefter.** I d=4 kan den ellers marginale Ueff bli Ueff=-A/r²+b/r^4, A,b>0, med stabilt minimum ved r*=sqrt(2b/A). Dermed er «ingen stabile 4D-baner» falskt uten begrensningen **ett skalafritt lokalt flux-mediert samspill uten ekstra kortdistanseledd**. Ved A=b=1 er r*=sqrt2 og Ueff''=1. Dette samsvarer med mer generelle modellstudier av andre kildegeometrier i høyere dimensjon.

**Moteksempel 3: annen fysikk i tilleggssektor.** Hvis modell M oppfyller kravene, gjør også M×N og M×N' det for vilkårlige observasjonelt utestede, dekoblede dynamikker N og N'. Derfor selekterer ikke prinsippet Lorentz-symmetri, GR-metrikk, Born-regel, gauge-gruppe eller partikkelparametere. Å påstå full naturlovseleksjon ville være et nytt skjult premiss.

## Etterprøvbar testprotokoll

1. Generer lokale fluxnettverk med varierte mikroskopiske regler/topologier, uten å legge inn ønsket d eller nu.
2. Mål C(r) og Rtail med selvstendig kontrollert inn-/utfluks.
3. Bind et sondesystem gjennom samme felt uten å sette inn ønsket orbitalfrekvens, og mål Omega og kappa.
4. Test *før kalibrering* om kappa²/Omega² + chi=2 for power-law regime, eller generalisert derivativeform for ikke-potenslov.
5. Undersøk om langvarige, robuste, isolerte lukninger opptrer selektivt når 1<nu<3. Varier størrelse, rand, anisotropi, K(r), nettverksfraktalitet og fysisk responstype.
6. Bryter sammekanal-kryssprøven, avvis akkurat denne kandidaten. Opptrer effektiv nu=2 bare fordi tre koordinater var satt inn, teller det ikke som GEN.
7. Prøv om et *uavhengig* prinsipp velger dynamikk/quantum/Lorentz fremfor uobserverte ekstra sektorer. Foreløpig OPEN.

**Konklusjon:** Et etterprøvbart prinsipp har her forkastet konkrete, alternative *effektive langdistansebindinger* under synlige vilkår. Det velger **ikke** alle naturlovene og genererer ikke første relasjonering. La CORE.md stå urørt.
