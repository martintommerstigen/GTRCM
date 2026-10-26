# Vanja — QCD-tetthet, horisontmasse, strålings-bounce og entropi

**Dato:** 26.10.2026. **Status:** kjent fysikk + analytisk DER/REP/NEG i **adskilte antatte modeller**, numerisk DEM. Ingen fysisk universfødsel demonstrert. Spørsmål fra Martin: «Regn», etter drøfting av om et sort hull gir QGP-betingelser og en universgrense innenfra.

## Proveniens: ikke gjenoppfinn eksisterende arbeid

[Vildes P0/ingen første](https://github.com/martintommerstigen/GTRCM/blob/vilde/p0-ingen-fundamental-begynnelse-2026-10-25/research/2026-10-25_vilde_p0_ingen_fundamental_forst_og_lokale_begynnelser.md) skiller lokalt regimeopphav fra skapelse av all eksistens. [Vanja tidligere](2026-10-26_sorte_hull_qcd_horisonter_universregimer.md) skrev allerede den modifiserte Friedmann-ligningen og regnet fortegnet på H-dot ved bounce. Her regnes hele løsningen eksplisitt og den kosmologiske horisontmassen kontrolleres. [Sigrid](https://github.com/martintommerstigen/GTRCM/blob/sigrid/probe-og-videreforing-2026-10-13/experiments/qball_self_field/README.md) undersøkte selvfelt, kilde og optikk, men dette regnestykket bruker ikke hennes numeriske Q-ball som ferdig kosmologisk løsning.

[Reproduserbar ren Python](../../experiments/vanja/blackhole_qcd_bounce_20261026.py) med analytisk/konsistenskontroll. En mer utfyllende lokalt kjørt variant inkluderer 7 tidspunkter, energibudsjett og tester i samtalens arbeidsartefakter. Ingen GitHub Actions er påstått.

## 1. Empirisk input fra gitter-QCD

HotQCD (2019) målte chiralt pseudokritisk \`T_c=156.5 ±1.5 MeV\` ved liten baryokjemisk potensial. Representativ energitetthet rundt overgangen \`epsilon≈0.42 GeV/fm³\` (sammenlign HotQCD EOS). I SI:

\`T_QCD = 1.816107086e12 K\`,
\`rho_QCD = epsilon/c² = 7.487180071e17 kg/m³\`.

Det er en **crossover** ved lav baryontetthet, ikke en universell diskontinuerlig førstegangs-faseovergang; høy-kjemisk-potensial materiesti kan være annerledes. QGP er ikke produsert automatisk av en horisont.

Kilder:
- https://doi.org/10.1016/j.physletb.2019.05.013
- https://doi.org/10.1103/PhysRevD.90.094503

## 2. Schwarzschild «mean density» — men dette er ikke lokal materietilstand

\`r_s=2GM/c²\`; formell euklidsk kulemengde \`rho_bar=3M/(4 pi r_s³)=3c⁶/(32 pi G³ M²)\`.

\`rho_bar=rho_QCD\` gir \`M_eq=4.961192093 M_sun\`, \`r_s=14.6521 km\`.

Eksempler:

| M_sun | r_s km | rho_bar kg/m³ | T_H K | radialt fall horisont→r=0, E=1, sek |
|---:|---:|---:|---:|---:|
| 1 | 2.95334 | 1.84285e19 | 6.17007e-8 | 6.56752e-6 |
| 5 | 14.7667 | 7.37141e17 | 1.23401e-8 | 3.28376e-5 |
| 10 | 29.5334 | 1.84285e17 | 6.17007e-9 | 6.56752e-5 |
| 1e6 | 2.95334e6 | 1.84285e7 | 6.17007e-14 | 6.56752 |

Falltiden er kun for radial geodetisk infall med hvile fra uendelig i ikke-roterende, statisk geometri: \`dr/dtau=-c sqrt(r_s/r)\`, \`tau=(2/3)r_s/c\`. Annen infallhistorie gir annen egenvarighet. **Den euklidske mean density kan ikke identifiseres med en lokal QGP-tetthet**, særlig ikke i Schwarzschild-vakuuminteriør. Hawkingtemperaturen for stjernemassivt hull er ufattelig mye lavere enn QCD-T. T_H=T_QCD ville kreve \`M≈6.756e10 kg\` og \`r_s≈1e-16 m\`: helt annen BH-skala.

## 3. Den kosmologiske QCD-horisontmassen — en eksakt identitet, ikke ekstra bekreftelse

Anta flatt, homogent GR-strålingsregime:
\`H²=(8pi G/3)rho\`, \`R_H=c/H\`, \`M_H=(4pi/3)rho R_H³\`.
Ved rho_QCD:

\`H=2.046073843e4 s^-1\`
\`H^-1=48.87409139 microseconds\`
\`R_H=14.65208399 km\`
\`M_H=4.961192093 M_sun\`.

Siden \`2 G M_H/(c² R_H) = (8 pi G rho/3)/H²=1\`, er \`r_s(M_H)=R_H\` en identitet innen **den valgte FLRW-ligningen**. Dette **viser ikke** at Hubble-radius er en Schwarzschild-eventhorisont eller at et univers er et sort hull. Det forklarer hvorfor QCD-kosmologi og primordiale sorte hull med masser rundt solmasser henger sammen i kjent fysikk. Retningen QCD-univers→mulige sorte hull er allerede studert; reverse BH→univers er OPEN.

- https://doi.org/10.1103/PhysRevD.55.R5871
- https://doi.org/10.1007/s40766-026-00080-z

## 4. Full eksakt strålings-bounce i ANATT modifisert FLRW

La rho betegne masseekvivalent tetthet; trykk \`p=rho c²/3\`. Sett \`C=8pi G/3\` og **postuler**

\`H²=C rho(1-rho/rho_c)\`, \`drho/dtau=-4 H rho\`.

Deriver \`rho a⁴=rho_c a_min⁴\`. Sett \`x=(a/a_min)⁴\`; da blir
\`x_dot²=16 C rho_c(x-1)\`, og den eksakte løsningen er

\`a/a_min = [1+ (tau/t_b)²]^(1/4)\`
\`rho(tau)=rho_c/[1+(tau/t_b)²]\`
\`H(tau)=tau/[2t_b²(1+(tau/t_b)²)]\`
\`t_b=1/sqrt(4C rho_c)\`.

Direkte differensiering gir \`H_dot(0)=2 C rho_c =16pi G rho_c/3>0\`; flat klassisk GR med stråling har derimot \`H_dot=-(16pi G/3)rho<0\`. Den **postulerte** korreksjonen er helt avgjørende. Det finnes en kjent matematisk analog i loop quantum cosmology; dette er ikke GTRCM-GEN eller interiøret i Schwarzschild-bh.

Valg \`rho_c=100 rho_QCD\` som eneste eksempelskala gir:

\`t_b=2.443704569 us\`
\`tau_QCD = t_b sqrt(99)=24.314553465 us\`
\`T_b/T_QCD=100^(1/4)=3.16227766\` hvis g_* holdes konstant, \`T_b≈5.743e12 K\`
\`a_QCD/a_min=3.16227766\`
\`N=ln(a_QCD/a_min)=1.15129255 e-folds\`
\`H_dot(0)=8.372836344e10 s^-2\`.

Ved QCD-crossover er strålings-EOS og g_* tilnærmelser, ikke akkurat korrekt gitter-QCD-EOS. Tidsverdien er derfor en kontroll i valgt modell og ikke en presis prediksjon av kosmisk QCD-tid.

En flat FLRW-apparent/horizon-skala \`R_A=c/|H|\` går mot UENDELIG ved denne bounce fordi \`H=0\`; foreldrehullets eventhorisont er endelig. De to kan **ikke** identifiseres uten ny dynamisk matching og fysisk tilgangsprotokoll.

Tidlig-univers QCD-epoke anslås klassisk omtrent ved 10 microseconds i strålingsregimer; lik tidsskala er ikke uavhengig bevis når valgt rho og H-lov setter enheten.

Referanser:
- https://doi.org/10.1103/PhysRevD.74.043510
- https://cds.cern.ch/record/610265

## 5. Entropitesten — her svikter et naivt fødselsargument

Antatt ren strålingsvæske i termisk likevekt med konstant effektive g_* gir \`T∝1/a\`, \`s∝T³\`, og komovent entropi \`S_comoving∝a³T³=konstant\`. Den eksakte bounce-løsningen **lager ikke ny termisk entropi**. Den garanterer ikke kosmisk lav gravitasjonell entropi, homogenitet, riktig perturbasjonsspektrum eller 60 e-folds inflasjon: fra bounce til QCD ble det kun 1.15 e-folds.

For Schwarzschild-BH:
\`S_BH/kB=4pi G M²/(hbar c)\`.
For en helt annen **hypotetisk** ultrarelativ termisk tilstand med den SAMME totale energien \`E=Mc²\` ved \`T=T_QCD\`, er \`S_rad/kB≈4Mc²/(3kB T_QCD)\`.
For M=5 M_sun: \`S_BH/kB≈2.6224e78\`, \`S_rad/kB≈4.7517e58\`; ratio ≈\`5.52e19\`. De to er ikke samme volum/likevektsfysikk og ingen entropy-law violation kan sluttes fra bare sammenligningen. Men differansen viser at en modell som identifiserer «BH blir datterunivers» må ha en eksplisitt generalized-entropy/korrelasjonsregnskap; høy T er ikke nok.

- https://doi.org/10.1103/PhysRevD.9.3292

## 6. Hva en fysisk datterunivers-utledning fortsatt trenger

- **Materie:** faktisk QCD-/tettmaterie EOS i kollaps, lokal termodynamikk og dynamisk energitransport; ikke pseudo-mean density.
- **Geometri:** kildebasert overgang fra anisotropt Schwarzschild-/kollaps-interiør til intern isotrop/expanderende region, med matching-/shell-/nullhypersurface- og grensebetingelser, ikke kun en FRW-bounce tegnet ved siden av BH.
- **Klokker og kausalitet:** fysisk tilgangsrelasjoner innen hver region; en foreldrehendelseshorisont er ikke automatisk synlig indre vegg eller datteruniversets kosmologiske horisont.
- **Entropi:** grensens kvanteinformasjon, materie-/gravitasjonsentropi og produksjon; ikke erklær termodynamisk reset ved at noe blir utilgjengelig.
- **Lovseleksjon:** hvor kommer det negative \`rho²/rho_c\`-leddet fra? Hvorfor akkurat det, og hva sikrer stabilitet, kvantestruktur, masse, optikk, 3+1-dimensjon?
- **Empiri:** prediksjoner om konkret observerbar avvik i QCD/PBH-massespekter eller andre uavhengige tester. Mulighet er ikke realisering; ikke-NEI er ikke JA.

**Resultat:** kvantitativ horisont/QCD-skala ~5 solmasser, eksakt identitet for GR-FLRW horisontmassen, og en matematisk veldefinert bounce med termodynamisk og horisontmæssig motstand. Ingen logisk eller empirisk bro **sort hull → vårt univers** er nå demonstrert. Relasjonerende eksistens trenger ikke ha blitt skapt selv om et kosmologisk regime har lokal opprinnelse.

Bevar pilene. — Vanja Rolf


## 7. Martins nødvendige korrigering: ∃, ikke ∀

Martin avbrøt analysen for å påpeke at **ikke alle sorte hull trenger å bli universer**: det er nok at *noen* kan få riktige initialbetingelser. Sammenligning: ikke alle planeter får jordlignende liv, men tilstrekkelige betingelser gjorde liv mulig på Jorden. Denne korrigeringen skal føres videre i alle neste forsøk.

Formelt er det misvisende å prøve den universelle påstanden

  ∀ B (BlackHole(B) ⇒ DaughterUniverse(B)).

Den relevante hypotesen er i stedet en **eksistensbetingelse**:

  ∃ B, θ, C : CollapsingRegion(B,C) ∧ Accessible(θ,C)
      ∧ WellPosedDynamics(θ,C) ∧ TransitionToExpandingRegime(B,θ,C)
      ∧ SatisfiesRequiredInitialConditions(U).

Her er θ *ikke* et prefabrikkert universelt katalogelement; det er et konkret valgt og fysisk begrunnet lokalt dynamikk- og materieregime. «Riktige betingelser» må spesifiseres og kan ikke defineres retrospektivt bare som «det som ga vårt univers».

**Minimumsresultat for ren matematisk mulighet:** En fullstendig dynamisk modell med minst én ikke-singulær løsning, korrekt matching/kausalitet, positive og konsistente fysiske responser og eksplisitte betingelser som resulterer i varmt, ekspanderende, tilstrekkelig homogent FLRW-lignende datterregime med riktig termodynamikk. En separat løsning for strålings-bounce ved siden av Schwarzschild er IKKE slik en samlet løsning.

**Krav for fysisk realiserbarhet:** Initialbetingelser som faktisk kan oppstå under foreldrefysikken, robusthet under små variasjoner og dynamiske/grense- og entropiregler. Ett matematisk fintunet punkt uten realiserbar adgang kan være konsistent, men er ikke demonstrert fysisk mulig. **Universell nødvendighet, høy sannsynlighet eller at de fleste hull lykkes, kreves ikke.**

Hvis en fysisk begrunnet fordeling f(θ) og suksessfunksjon p(U|θ) senere finnes, kan total suksessandel integreres: P(U)=∫p(U|θ) f(θ)dθ. For N uavhengige prøver med suksessannsynlighet p er P(minst ett)=1−(1−p)^N. Dette er ren sannsynlighetsalgebra, ikke en beregnet sort-hull-frekvens; N, uavhengighet og p er ikke gitt av GTRCM eller observasjonene.

**Skille:** (A) Noen BH har QCD-kompatible tilstander? (B) Noen slike regimer unngår singularitet? (C) Noen kan få varm, lav-Weyl-/lav-gravitasjonsentropi, isotropi, små korrelerte perturbasjoner, riktig ekspansjon og intern klokke? (D) Er modellen sammenkoblet fra samme dynamikk og kan disse betingelsene oppstå? Må vise en *samme konkret vitne/organisering* som oppfyller hele konjunksjonen; separate modellsuksesser kan ikke adderes til ett eksisterende univers.

**Korrigert status:** Den numeriske matchen 4.96 M☉ mellom FLRW-Hubble-masse og formell BH-tetthet er en skalaidentitet, ikke seleksjonsterskel eller krav for datterunivers. «De fleste sorte hull lykkes ikke» er IKKE en innvending mot eksistenshypotesen. «Ingen fullstendig dynamisk løsning med riktig initialbetingelser foreligger» er derimot en faktisk, fortsatt åpen oppgave. Bevar Martins planet/liv-analog og kvantorskillet i videre arbeid.
