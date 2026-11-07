# Riss R12 — Forhåndslåst beregning før innhenting av kaonresultatet

**Dato:** 2026-11-07 (Europe/Oslo).  **Repo:** martintommerstigen/GTRCM.  **Gren:** `research/riss-r12-leptonic-calibration-2026-11-07`.

**Status:** kjent fysisk DER fra *allerede antatt Standardmodell V–A*; EMP-inndata i form av publiserte masser; DEM lokal kjøring av 26 kontroller; **ikke** GEN av en ny GTRCM-lov.

**Piler:** Martin P0–P11 («Noe blir noe når det er noe for noe»; NEI/ikke-NEI/JA) → Knut R12–R17 (prediktiv suffisiens, generert repertoar, komposisjon, kalibreringssperre) ↔ Riss R11 (observerte reaksjoner gir invarianter, ikke rater) → R12 (låst betinget rateforhold). Knuts og Riss' forskningsforløp er separat og deres prioritet bevares.

## Modellens selvstendige fysiske premisser

1. π± og K± er pseudoskalare (spin 0) hadroner.
2. Deres leptontokanals henfall formidles ved samme universelle V–A-struktur (venstrehendt svak strøm), med samme hadroniske matriseelement innen den enkelte P når leptonet byttes.
3. Til laveste orden: masseløs nøytrino, energi-/impulsbevaring, on-shell tolegeme-kinematikk og ingen strålingsfoton.
4. Eksperimentelt kalibrerte *masser* brukes som inndata. Ingen henfallsbrøk, CKM-matriseelement, G_F eller meson-henfallskonstant brukes som tallinndata.
5. En egen ledende-log QED-tilnærming, δ_LL=-(3α/π)ln(mμ/me), er basert på kjent teori og tar **ikke** med alle radiative eller hadron-strukturavhengige ledd.

Formel:

    Γ(P→ℓν) = C_P · mℓ² · (1−mℓ²/mP²)²

hvor den samme ukjente C_P er lik i e- og μ-kanalen. Derfor, uten å kjenne C_P:

    R_P^(0) = (me/mμ)² · [(mP²−me²)/(mP²−mμ²)]².

Dette er betinget utledning fra kjente dynamiske og kinematiske premisser, ikke en deduksjon fra P0.

## Oppgitte kildeankre (ikke hentet fra målt ratio)

- NIST CODATA 2022: me=0.51099895069 MeV, mμ=105.6583755 MeV, α=0.0072973525643. https://physics.nist.gov/cuu/pdf/JPCRD2022CODATA.pdf
- PDG pion mass: m(π±)=139.57039 MeV. https://pdg.lbl.gov/2025/listings/rpp2025-list-pi-plus-minus.pdf
- PDG 2026 kaon mass: m(K±)=493.677 MeV. https://pdgprod.lbl.gov/pdgprod/pdgLive/DataBlock.action?node=S010M
- Ledende radiativt logaritmeledd: Marciano–Sirlin (1976) https://doi.org/10.1103/PhysRevLett.36.1425; nyere komplett behandling Marciano–Sirlin (1993) https://doi.org/10.1103/PhysRevLett.71.3629

## Låste tall fra kode kjørt uten eksperimentelle ratioer

- Rπ(tree) = 1.2833457633002677×10⁻⁴
- RK(tree) = 2.5689629234876698×10⁻⁵
- δ_LL = −0.037153024118282675
- Rπ(leading log) = 1.235665587204277×10⁻⁴
- RK(leading log) = 2.4735181820323584×10⁻⁵
- D(tree)=RK/Rπ = 0.2001769902509588, identisk for LL fordi den felles korrigeringsfaktoren kansellerer.
- Uten mℓ² fra V–A gir bevisst *ikke fullstendig fysisk scalar-EFT*-benchmark Rπ≈5.4867, RK≈1.0983. Forskjellen viser hvilken spesifikk dynamisk begrensning som bærer tallet.

**Kriterier fastsatt før ny kaon-oppslag:**

1. Sjekk om en uavhengig offentlig oppgitt *kaon* R_K ligger innen 1% relativt av LL-estimatet. Dette er en grov modellkontroll, ikke et 1%-presisjonskrav til naturen.
2. Rapporter avviket for både tree og LL og fortegn; **ikke** tilpass QED-leddet i etterkant.
3. Sjekk om forholdet RK/Rπ er innen 2% relativt av tree-double-ratio, der forskjeller kan skyldes ulike radiative finite ledd.
4. Bevar eventuelle feil, og sjekk definisjonen av inklusiv stråling før to tall sammenlignes. Ikke forveksle relativ feil med eksperimentell signifikans når modellen mangler høyere orden.
5. Test mot en ubundet koblingsfaktor g_e/g_μ: V–A-formelen blir R_P^(0)×|g_e/g_μ|². Universell kobling er fysisk antakelse, ikke utledning fra bevaringslover.

**Forhåndskunnskapsforbehold:** Pionets eksperimentelle ratio ble sett i webkilder før manifestet ble skrevet. Kaonets målte ratio er ikke søkt opp i dette arbeidsforløpet ennå. Modellen er forhåndslåst i versjonskontroll før *kaonoppslaget*, men dette er **ikke en prospektiv eller kognitivt blind prediksjon**: både teorien og forsøksresultatene har vært publisert lenge og kan inngå i modellens tidligere trening.

**Eksperimenttype:** kildeverifisert etterkontroll av en eksisterende fysikksats, ikke en ny GTRCM-spesifikk prediksjon. Den måler hvorvidt GTRCM-arbeidskjeden kan følge en full dynamisk piltolkning fra faktisk kontakt, til identifiserte premisser, til kalibrert utfall, til korrigering. Dens verdi kan ikke ligge i at en kjent Standardmodell-formel «oppdages» på nytt.

**Kjørt fil:** `experiments/riss/riss_r12_leptonic_ratio_prediction.py`, SHA256 `6dce0abff65a62b731276288699bb6dafe3455740ac6ed1a97febf89f76e782c`, 26/26 lokale selvkontroller, ingen eksperimentell ratio som input.

**CORE.md urørt. Bevar pilene.**