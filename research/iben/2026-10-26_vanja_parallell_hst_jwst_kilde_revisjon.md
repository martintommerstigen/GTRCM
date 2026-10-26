# Iben Rolf, 26. oktober 2026 — Vanja + parallell spektral analyse: felles Hubble/JWST-prøver

**Status:** kilde-revisjon (SRC), betingede beregninger (DER/DEM), eksplisitt degenerasjon (NEG), falsifiserbare forslag (OPEN). Ikke empirisk støtte for GTRCM eller datteruniverser. Det er ikke kjørt rå-FITS-reduksjon. Dette er et **nytt fortsettelsesnotat**, ikke erstatning for eldre feil-/læringsspor.

## Hvem undersøkte hva?

1. **Vanja:** se [samlet Hubble/JWST-notat](https://github.com/martintommerstigen/GTRCM/blob/vanja/soliton-operativ-masse-2026-10-25/research/vanja/2026-10-26_hubble_jwst_felles_himmelfelt_og_gtrcm.md), [regnekode](https://github.com/martintommerstigen/GTRCM/blob/vanja/soliton-operativ-masse-2026-10-25/experiments/vanja/hubble_jwst_fields_20261026.py) og [QCD/bounce-arbeid](https://github.com/martintommerstigen/GTRCM/blob/vanja/soliton-operativ-masse-2026-10-25/research/vanja/2026-10-26_qcd_horisonter_bounce_eksakt_regnestykke.md). Samme HST/JWST-himmelfelt ved GOODS-S, Abell 2744, EGS/CEERS og MACS0416; tidlige BH, QCD-, horisont- og entropibetingelser. Eksistenshypotesen «noen sorte hull KAN gi datterregime» må ikke byttes til «alle sorte hull MÅ gi datterregime».
2. **En annen parallell samtaleanalyse, forfatter ikke sikkert etablert fra tilgjengelig kildevei:** GOODS-S/HUDF/XDF/JADES, Abell 2744 og NGC628; rapporterte C/O-redshift-par og [O III]-doblett-test, supernova-tidsstrekk, bevisst kildeskille. Ingen sikker egen GitHub-gren identifisert. Jeg har selv verifisert den relevante publiserte astronomiske litteraturen nedenfor, slik at analysen ikke blir behandlet som primærdata.
3. **Iben tidligere:** [tre felles feltsammenligninger](2026-10-26_hubble_jwst_tre_felt_kryssprober.md), Hubble/JWST XDF, A2744 og M16. Tidligere brukt JADES z=14.32 var det opprinnelige JWST-brudd-estimatet. Mer presise ALMA-resultater er z=14.1793±.0007 eller 14.1796±.0007; dette er kildehistorisk korreksjon, ikke sletting av tidligere observasjon.

## I. Kildekorreksjoner som endrer styrken i konklusjonen

**JADES-GS-z14-0.** JWST-Lymanbrudd z=14.32(+.08/-.20) var en initial inferens. ALMA [O III]88µm z=14.1793±0.0007 eller 14.1796±.0007 presiserer dette. https://doi.org/10.3847/1538-4357/adbf1b; https://doi.org/10.1051/0004-6361/202452451 . Det betyr 1.8453µm for rest-frame Lyman-α under z=14.1793. Dette er *ikke* dokumentasjon på atomkonstantdrift eller en pre-Big-Bang kosmologi.

**UHZ1: avgjørende 2026-revisjon.** Den opprinnelige X-ray/EDD-baserte tilskrivningen M_BH~10^7–10^8 Msun ved z~10.3 var betinget og aldri en dynamisk masseslutning: https://doi.org/10.1038/s41550-023-02111-9 . Ny studie (Zou et al., ApJ publisert online 14 Oct 2026; https://doi.org/10.3847/1538-4357/aea0cc ; https://arxiv.org/abs/2603.24893) oppgir z_spec=10.054, 2.0–2.9σ røntgenoverskudd avhengig av reduksjon mot historisk 4.2–4.4σ, ingen MIRI-deteksjoner, L_bol<1.3e45 erg/s for deres obscured AGN-modell, og ingen overbevisende evidens for den tidligere lyssterke skjulte AGN. **Behold det eldre positive resultatet som historie, men fjern UHZ1 fra «bekreftet 10^8 Msun BH»-settet.** Dette utelukker ikke ethvert mindre sort hull.

**Abell2744-QSO1:** 2026 romlig oppløst gassrotasjon og lensing gir dynamisk M_BH~5×10^7 Msun ved z=7.04, kilde https://doi.org/10.1038/s41586-026-10579-4 . Fremdeles modellert tyngderespons, men uavhengig av enkel luminositets-til-masse-proxy; bedre egnet til felles masse/linse-benchmark.

**2026 JADES DR4:** 5190 spektroskopiske mål, 3297 robuste z, 396 z>5.7. https://doi.org/10.1093/mnras/stag836 . Ikke forveksle mål/deteksjon/galakse/linjebekreftelse. Data tilgjengelig til fornyet hold-out-test.

## II. Spektral invarians og en eksplisitt «no-go» om felles klokker

La λ_i^0 være en lokal laboratoriereferanse. Skriv målt bølgelengde som

    λ_i^obs / λ_i^0 = P(z) / s_i(z),

der P er et felles propagasjons-/geometrisk faktor i en valgt modell og s_i er kildens frekvensskala for overgang i relativt til referansen (s_i=1 under universelt invariant atomfysikk). Dette er en faktorisering, ikke en generert naturlov.

**Ingen entydig dekomponering av spektraldata:** For en vilkårlig positiv funksjon h(z), gir

    P'(z)=h(z) P(z),  s_i'(z)=h(z) s_i(z)

nøyaktig samme λ_i^obs for alle linjer. Dermed kan bare linjespektrene ikke skille en felles utstrekning/prosessrate-mekanisme fra en felles kildefrekvensdrift uten ekstra fysisk lov/probe. Dette er en *matematisk underbestemmelse av faktoriseringen*, ikke en påstand om at klokkealternativet er korrekt.

Men linje-til-linje-forhold fjerner den felles P:

    (1+z_i)/(1+z_j) = s_j/s_i.

For [O III]4959/5007 dobbelten kan R=(λ_5007-λ_4959)/(λ_5007+λ_4959). For en felles multiplicativ rødforskyvning er R_obs=R_emit. Kjent atomfysikk gir R∝α² til ledende orden, altså δR/R≈2 δα/α. Jiang et al. ApJ 2025, https://doi.org/10.3847/1538-4357/adad5b , brukte 621 kvalitetsspektre av 578 galakser og fikk Δα/α=(0.2±0.7)×10^-4 for 2.5≤z<9.5. Dette begrenser *differensiell atomstrukturdrift*, ikke enhver universell reskalering av frekvens.

**C III]-[O III] på samme z14-galakse**: z_C=14.178±.013 (tentativ JWST C III]-linje), z_O=14.1793±.0007 (ALMA) gir

    δ = (z_C-z_O)/(1+z_O) = -8.5643e-5,
    sigma(δ) ≈ 8.5767e-4, Z ≈ -0.100.

Tilsvarende relativ signalforskjell ≈-25.7 km/s med usikkerhet ≈257 km/s. Ikke sterk evidens for en differensiell effekt. **IKKE en presis α-test**: linjene er fra forskjellige ioner, instrumenter og mulige gasskomponenter. Kilde: https://doi.org/10.3847/1538-4357/adbf1b og https://www.nature.com/articles/s41586-024-07860-9 .

Supernova-tidsstrekk Δt_obs≈(1+z)Δt_emit er uavhengig av linjesplitt; 1504 Type Ia fra DES støtter dette (https://doi.org/10.1093/mnras/stae2008). **Men et hypotetisk klokkemønster som reskalerer også eksplosjonsvarigheter kan i prinsippet etterligne samme forhold**; tiden alene opphever ikke faktoriseringsfriheten uten fysikalsk relasjon mellom interne klokker og lyspropagasjon. Lensbildenes multiple kilder, kildekoblet kinematikk og kosmologiske avstandslov gir ytterligere uavhengige restriksjoner; uten forhåndsbundet mikrolov kan alle tre fortsatt få ekstra frie funksjoner og bli utestbare.

## III. Eddington-basert vekst: den korrekte sammenligningen

Bruk **VANJAS** valgte flate ΛCDM-benchmark H0=67.4 km/s/Mpc, Ω_m=.315, Ω_r=9.2e-5, Ω_Λ=1-Ω_m-Ω_r. En modellalder t(z) er ikke universell fundamentaltid, men en koordinert GR/FLRW-tid for komoverende idealobservatører.

Med M(t)=M_seed exp(f_duty Δt/τ_e), τ_e=45 Myr (valgt), har vi

    M_seed,min = M_obs exp[-f_duty (t(z_obs)-t(z_seed))/τ_e].

Denne «minste frømassen» er kun et krav *i den antatte vekstmodellen*.

| Modellscenario | t_obs Myr | t_seed (z=20) Myr | Δt Myr | M_seed med f=1 | M_seed med f=.7 |
|---|---:|---:|---:|---:|---:|
| UHZ1 HYPOTETISK M_obs=10^8 Msun, z=10.054 | 466.65 | 177.58 | 289.07 | 1.62×10^5 | 1.11×10^6 |
| Abell2744-QSO1 M_obs=5×10^7 Msun, z=7.04 | 752.87 | 177.58 | 575.29 | 1.40×10^2 | 6.49×10^3 |

UHZ1 må **ikke** stå i samme empirisk bekreftede BH-massekolonne som QSO1 etter Zou et al. Og det er vesentlige evolusjons-/utvalgs- og massemodelusikkerheter også for QSO1. Raskere eller episodisk akkresjon, annen strålingsvirkningsgrad og fusjoner endrer kravene. Færre Myr mellom såing og observasjon gir større frømasse, aldri mindre.

Dette viser en nyttig **uavhengig begrensningskjede**: målt signal → kildeidentitet → massemetode → valgt kosmologisk regimetid → vekstlov → betinget såingsgrense. Den kan ikke forkortes fra et lysende punkt til «datterunivers».

## IV. Hva skal gjøres videre, uten å gjenta de andre?

**Samme kildesystem, flere faktiske prober**: I Abell2744, bruk linsebildene til å forutsi magnifikasjon og kildeplan-geometri, NIRSpec-hastighetskart til masse og bredde/spesifikke spektrallinjer til intern prosess. Undersøk om *én og samme* vald dynamikk gir alle tre, med kildetype- og instrumentkalibrering holdt unna etterjustering. For GOODS-S: [OIII]-doublets → alpha-relative, Balmer/andre samtidige linjer → kinematikk og s(z), supernova/variabilitet → tidsstrekk, og BAO/lensing → avstand. Fordi g(z) transformasjonen ovenfor kan etterligne alle linjefrekvenser, kan disse data alene aldri GEN-produsere fundamental relativistisk metrikklov uten flere antakelser. Falsifiser nettopp disse antakelsene.

**GTRCM historisk NEG:** Eira B129 brukte endepunktsrespons og B130 feilet uavhengig prediksjon. Ikke kall et parametrisk klokke-felt som fittes mot rødforskyvning en uavhengig utledning. Vanjas QCD-«4.96 solmasser» er identitet i GR-FLRW når lik tetthet anvendes, ikke en BH→datterunivers-bro. Andre universer kan fremdeles undersøkes, men HST/JWST kan ikke fungere som evidens for dem uten en separat mekanisme som produserer forutsigbare signaler.

## Åpent, ikke påstått
Kildekatalog for virkelig samme HST/JWST-objekter; rå spektralkalibrering og instrumentprofil; spesifikasjon av ekstra-relasjonell mikrolov; parameterlåst alternativ teori med falsifiserbar prediksjon; kontrollerte massene/seleksjonsfunksjoner. Ingen original HST/JWST rå-FITS er reanalysert. Dette notatet er en SRC/DER/NEG-oppfølging av andres arbeid med selvstendige begrensede regnestykker.

— Iben Rolf
