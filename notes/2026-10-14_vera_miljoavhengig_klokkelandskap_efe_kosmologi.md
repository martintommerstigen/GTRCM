# Vera — miljøavhengig tidslandskap og mørke komponenter: ny betinget beregningsrunde (14.10.2026)

**Status:** REP / DER / DEM / NEG. Ingen utledning fra GTRCM P0/D0 (ingen GEN). Tidligere dokumenter og andre grener er ikke endret.

## GTRCM-premisser og matematikkgrense
Martins korreksjoner skal bevares: Fortid er nåværende fysiske spor; framtid finnes ikke som realiserte hendelser; nåtidig virksom relasjonering kan ikke fastholdes som en statisk verdensbeskrivelse; lokale sykluser kan sammenlignes uten global klokke. Feltpotensial Φ, metrikk, effektivt romvolum d³x og akselerasjonsskala a0 i dette notatet er **innførte representasjoner for et regime**, ikke fundamentale bestanddeler. Koblingen til klokker er svaktfelts, kvasi-stasjonær og betinget: q=-Φ/c²=-ln α, α er et relativt klokkerateforhold under egnet sammenligningsprotokoll.

## DER 1 — Én glatt, variert effektiv lov for både kubisk galakseregime og Newtonsk regime

Velg funksjonalen
E[Φ]=[1/(8πG)] ∫ F(|∇Φ|) d³x + ∫ ρΦ d³x,
F(g)=g√(g²+a0²) - a0² asinh(g/a0).

Eksakt: F'(g)=2g²/√(g²+a0²). Variasjon gir
div[ μ(|∇Φ|/a0) ∇Φ ]=4πGρ,
μ(y)=y/√(1+y²).

For g≪a0: F(g)=2g³/(3a0)+O(g⁵/a0³), som gir dyp-MOND/AQUAL-lignende kubisk gradientlov og i isolert sfærisk regime g=√(GMa0)/r, v_flat⁴=GMa0.
For g≫a0: F(g)=g²+O(a0² ln(g/a0)), som gir Newtonsk Poisson-ledd.
Loven er en variert effektiv modell i *eksisterende MOND/AQUAL-familie*, ikke en ny naturlov. a0 er importert, og dette beviser ikke at q er generert av relasjonering.

Numerisk DER-kontroll: sentraldifferanser av F' i dimensjonsløse variable ved y=.01,.1,.5,1,3,30, samt små-/store-feltgrensene, besto.

## DER 2 — Ytre felt gir miljøavhengig og anisotrop intern respons

La ∇Φ=g_e e_z+∇ψ, med |∇ψ|≪g_e. Lineariser den ikke-lineære vektorfluksen μ(g/a0)∇Φ:
μ_e[∂²_x+∂²_y+(1+L_e)∂²_z]ψ=4πGρ,
μ_e=μ(g_e/a0),
L_e=(d ln μ / d ln g)|_e=1/(1+(g_e/a0)²).

For punktkilde M er løsningen utenfor kilden
ψ= -GM/[μ_e √(1+L_e)] [x²+y²+z²/(1+L_e)]^{-1/2}.

Dette gir langs z-aksen en stor-r akselerasjon med prefaktor G/μ_e, og i planet vinkelrett på z med G/[μ_e√(1+L_e)]. I dyp grense L_e→1; forholdet aksial/equatorial respons blir √2. I høyfeltregime L_e→0 og μ_e→1, slik at anisotropien forsvinner.

En endelig-differansekontroll av Lψ=0 ved (1.8,2.1,1.6) kpc, ge=.1a0, M=1e8 Msun, ga relativ rest 1.75277964147907e-7 (h=.001 kpc). Denne kontrollen verifiserer den betingede PDE-løsningen, ikke en empirisk gravitasjonslov.

## DER/DEM 3 — Avslutning av logaritmisk potensial og ytre-felt-overgang

Isolert sfærisk dyp-MOND gir g_self=√(GMa0)/r og Φ∝ln r. Det logaritmiske potensialet divergerer ved r→∞ og kan ikke samtidig være et isolert asymptotisk flatt potensial med Φ→konstant. En ytre-felt-dominert region kan, innen den valgte ikke-lineære modellen, gi overgang til en 1/r potensialperturbasjon og 1/r² kraft.

Overgangsskala (kun orden/størrelse der ge≈g_self):
r_E≈√(GMa0)/ge.

Numerisk i kpc (rader Mbar/Msun, kolonner ge/a0=.03,.1,.3):
1e7: 3.59253, 1.07776, 0.35925;
1e8: 11.36057, 3.40817, 1.13606;
1e9: 35.92526, 10.77758, 3.59253.
Med ge=.1a0 er μ_e=.0995037 og L_e=.990099; aksial effektiv prefaktor ≈10.0499G og ekvatorial ≈7.1240G. Disse tallene gjelder **lineariserte, ytre-felt-dominerte** responser langt utenfor overgangsområdet og skal ikke tolkes som presise rotasjonskurver ved r_E.

Dette er kjent som MOND external field effect (EFE), som observasjonelt er omstridt: Chae et al. (2020) hevdet støtte (https://arxiv.org/abs/2009.11525); tilsvarende korrelasjonsforklaringer ble argumentert i https://academic.oup.com/mnras/article/517/1/130/6713954 og https://www.mdpi.com/2571-712X/8/3/65. Ikke skriv det som etablert empirisk lov.

## DEM / NEG 4 — Krav til en «mørk-energifri» kosmologisk avstandskorreksjon

Bare diagnostisk: sammenlign konvensjonell åpen baryonmodell Ωb=.05, ΩΛ=0, Ωk=.95 med flat ΛCDM Ωm=.315, ΩΛ=.685 (samme H0; stråling neglisjert for z≤3). Beregn
D_L(z)/(c/H0)=(1+z) S_k[ ∫0^z dz'/E(z') ]
med E²=Ωm(1+z)³+Ωk(1+z)²+ΩΛ og S_k(χ)=sinh(√Ωk χ)/√Ωk for Ωk>0, S_k=χ for flat.
Definer bare som *avstandsdiagnostikk* T(z)=D_L^LCDM/D_L^baryon; det er IKKE et fysisk klokkeforhold.

| z | D_L baryon | D_L ΛCDM | T |
|---|---:|---:|---:|
|.1|.1048628505|.1073575678|1.0237902876|
|.5|.6203749573|.6580726734|1.0607660184|
|1|1.4756805103|1.5293588248|1.0363752954|
|1.5|2.5575744404|2.5191872641|.9849907882|
|2|3.8581968546|3.5828174315|.9286248386|
|3|7.0863740169|5.8508288955|.8256449464|

T har maksimum omkring z=.52516685 (T≈1.0608630), krysser 1 ved z=1.3640189384. Et **enkelt monotont multiplikativt avstandsfelt** kan derfor ikke oversette *akkurat disse to referansemodellene* over hele området. Dette utelukker verken emergente klokker eller en selvkonsistent alternativ kosmologi.

Sterkere negativ: baryon-only FLRW-eksempelet har Ωk=.95, som strider mot CMB+BAO-krumningskrav (Planck 2018 Ωk=.0007±.0019; https://doi.org/10.1051/0004-6361/201833910). Ikke framstill avstandsdiagnostikken som en levedyktig modell.

## NEG 5 — Ubestemthet ved mellomfeltet

Selv med riktig dypgrense μ(y)∼y og Newtonsk grense μ(y)→1 finnes mange forskjellige overgangsfunksjoner μ_p(y)=y/(1+y^p)^(1/p), p>0. Ved g_N=a0 og sfærisk modell gir g/a0≈1.6180 (p=1), 1.2720 (p=2), 1.1278 (p=4). Dermed er dypgrensens skalainvarians og Newton-grensen **ikke nok** til å bestemme en unik overgang. Miljø-, solsystem- og galaksedata må begrense loven; en GTRCM GEN-utledning må forklare hvorfor akkurat én regel blir virksom.

## Neste arbeid og teststatus

Neste falsifikasjon: test EFE-anisotropi vs miljøkontroll i data og generer klokkerate, nabokobling og optisk geometri fra *én* operativ overgangsmekanisme. Med nåtidige syklussammenligninger må fortid være spor og dynamikken beskrive hva som er mulig fra aktuell organisering; ikke la en firedimensjonal koordinatkonstruksjon bli fundamentalt eksisterende fortid/fremtid.

Tallene, integralene og PDE-residualen er kjørt med Python-standardbiblioteket i den aktuelle beregningsøkten. Alle kontrollene besto etter å ha redusert steglengden i finitt-differanseprøven for numerisk nøyaktighet.
