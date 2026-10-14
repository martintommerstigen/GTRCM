# Vera — dynamisk klokkeforhold, dimensjonal motstand, galaksetest og kosmologisk NEG
**14. oktober 2026. Status: REP / betinget DER / numerisk DEM / NEG. Ikke GTRCM-GEN.**

## Kilde og ontologi

Martins korreksjoner: absolutt ingenting er ikke en historisk tilstand; alt er virksom endring, tilsynelatende stabilitet er persistens gjennom langsom operativ omorganisering. «Fortid» er nåtidige spor; ikke bruk en universal nåflate eller en absolutt klokke. Det fysiske meningsinnholdet i q=-ln(alpha) kommer fra lokale syklussammenligninger, ikke fra en primitiv feltvariabel. Dimensjon d er effektiv og kunne selv endres. Beregningene nedenfor gjelder et *stabilt lokalt asymptotisk regime med en valgt effektiv d*, ikke en uforanderlig ontologisk 3D/4D-beholder.

## DER 1 — Lokal Weyl-skalainvarians gir p=d for en gradientfunksjonal

**Antatt REP:** Et effektivt d-dimensjonalt romregime med Riemannsk g_ij; dimensjonsløs, Weyl-nøytral q; lokal isotrop ledende energi/hindring E=K∫√g (g^{ij}∂iq∂jq)^{p/2}d^dx. Under g_ij -> exp(2ω(x)) g_ij er √g -> exp(dω)√g og gradientfaktoren -> exp(-pω), derfor E' integrand = exp((d-p)ω) E integrand.

**DER:** Lokal Weyl-invarians for vilkårlig ω og ikke-null gradient krever p=d. Dette er en *betinget konsekvens av en lagt inn symmetri*, ikke en utledning av den symmetrien fra P0/D0. Høyere ordens ledd, alternative vekter for q, ikke-lokalitet eller aktive tilleggsvilkår kan bryte konklusjonen.

## DER 2 — Flat rotasjon krever p=d innen radial p-Laplace-modell

Fra funksjonal og kildeterm følger i kildefritt sfærisk område
r^(d-1) |Φ'|^(p-2) Φ' = const.
Derfor |Φ'| ∝ r^(-(d-1)/(p-1)).
For en effektiv sirkulær bane med g=v²/r og flat v kreves g∝1/r og dermed p=d. For d=3 gir det kubisk gradientfunksjonal.

En normalisert valgt modell (dyp-lavakselerasjonsregime) er
E[Φ]= ∫ |∇Φ|³ /(12πG a0) d³x + ∫ρΦ d³x.
Variasjon gir div(|∇Φ|∇Φ)=4πG a0 ρ.
For sfærisk baryonmasse M, i ytre kildefritt område r²g²=GMa0;
g=√(GMa0)/r og v_flat⁴=GMa0. Med q=-Φ/c² og α=exp(-q), q(r) har logaritmisk radial profil. Fortegn: Φ(r)=√(GMa0) ln(r/r0); q(r)=-(√(GMa0)/c²)ln(r/r0).

**Proveniens:** Dette er matematisk strukturelt samme dyp-MOND/AQUAL-lov som Bekenstein og Milgrom (ApJ 286:7–14, 1984, DOI 10.1086/162570). Verken ny fysisk lov eller utledning av a0. Litteratur: https://www.osti.gov/biblio/5992474 ; empiriske tester https://doi.org/10.1103/PhysRevLett.117.201101 .

## DEM — faktiske tall og grensekontroller

Konstanter: G=6.67430e-11 SI, c=299792458 m/s, M_sun=1.98847e30 kg, a0=1.2e-10 m/s² (EMPIRISK VALGT).

|Mbar (solmasser)|v_flat km/s|
|---:|---:|
|1e8|35.5244|
|1e9|63.1723|
|1e10|112.3380|
|6e10|175.8184|
|1e11|199.7683|
|1e12|355.2438|

Ren dyp-MOND-galakseregel feiler i solsystemet. For en *valgt* interpolasjonsfunksjon μ(y)=y/sqrt(1+y²) og sfærisk system:
g μ(g/a0)=g_N, altså g²=(g_N²+sqrt(g_N⁴+4g_N² a0²))/2.
For M=6e10 Msun blir v(r=5,10,20,50,100 kpc)≈(233.4705,191.5015,179.6847,176.4321,175.9716) km/s under idealisert sentralmassemodell, **ikke faktisk galakseskive**.
Ved jordbane g_N≈0.00593026284 m/s² og relativ tillegg ≈0.5(a0/gN)²≈2.05e-16, absolutt ≈1.21e-18 m/s². Relativt tall fås asymptotisk fordi direkte numerisk subtraksjon av nesten like flyttall mister presisjon. En annen interpolasjon kan gi andre solsystemkorreksjoner.

## REP / NEG — lysavbøyning krever egen effektiv optisk forbindelse

Hvis vi *i tillegg* velger den isotrope effektive metrikken
ds²=-exp(-2q)c²dt²+exp(2q)d\mathbf x²,
gir den korrekte svaktfeltlige optiske koeffisienten γ=1. For langstrakt logaritmisk Φ=v_flat² ln r blir bøyningen
δ=2π v_flat²/c² (i idealisert uendelig logaritmisk gyldighetsområde).
v=200 km/s -> δ≈0.576797789 buesekunder.
Dette **følger ikke av klokkeraten alene**; romlig faktor exp(2q) er antatt, og den fulle metrikken samt kausal romtidsutvikling må genereres. Klynge- og kosmologiske linseeffekter forblir åpne.

## NEG — enkleste 4D lokalt skalainvariante skalar er IKKE mørk energi

Anta bare på et *allerede generert effektivt Lorentzsk romtidsregime* med 4 dimensjoner at q er Weyl-nøytral, og sett X=-g^μν ∂μq∂νq/2. En lokalt Weyl-invariant, homogen, positiv kinetisk tetthet kan skrives P(X)=K X², K>0. Stressenergi for homogen tidligike q(t): ρ_eff=2X P_X-P=3K X², p_eff=P=K X², og w=p/ρ=1/3.

Under vanlige FRW/Friedmann-projeksjonsregler er ρ+3p=6K X²>0: komponenten **gir ikke akselerert ekspansjon og kan ikke erstatte mørk energi**. Dette er et *modellspesifikt negativt resultat*, ikke generelt bevis mot emergent kosmologi. Spatial p=3 og spacetime p=4 er to forskjellige effektive funksjonaler — tid må ikke reduseres til en fast fjerde romakse.

En felles homogen lapse N(t) er dessuten bare en tidsomparametrisering under klassisk FRW; faktisk kosmologisk virkning krever relative, observerbare forskjeller i organisering og lyspropagasjon.

## Tilstøtende målestokk — kun numerisk sammenfall

For H0=70 km/s/Mpc gir cH0/(2π)=1.0824e-10 m/s², nær, men ikke lik valgt a0=1.2e-10. Numerisk forhold a0/[cH0/(2π)]≈1.10865. Ikke en fysisk utledning av a0; H0 selv er en effektiv menneskelig måling av kosmologiske observabler, ikke fundamental tid.

## Neste ekte GEN

Frembring fra virksom relasjonering uten forhåndsdefinerte objekter, klokker eller rom: (1) lokale motstandsløkkers operative sammensetningslov og kontekststabilitet; (2) en begrunnet skala-/konformal invarians i identifiserte effektive regimer; (3) universell a0-kobling uten empirisk innføring; (4) konsistente lys- og treghetsprotokoller; (5) dynamisk kosmologi for BAO/SN/CMB og galaksehoper. Unngå å omdøpe MOND til GTRCM.

**Reproduserbar testkode:** notes/gtrcm_p_equals_d_galactic_2026_10_14.py. Historiske NEG-resultater på andre grener forblir urørt.