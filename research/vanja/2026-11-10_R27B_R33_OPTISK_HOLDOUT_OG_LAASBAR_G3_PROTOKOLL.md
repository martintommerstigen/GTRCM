# Vanja R27b — kildekorreksjon: Egil R33 har allerede en faktisk interferometerdata-holdout
**2026-11-10 · G3/G4/G5 · SRC / EMP-REANALYSIS (historisk) / NEG / OPEN. Ingen ny naturfysisk GEN.**
**Korrigerer R27-kildeportens punkt «Egil R25/R33 originaler ikke lokalisert».** R33-originalen ble funnet *etter* første R27-commit. Den opprinnelige teksten er bevart som kronologisk spor, ikke stille omskrevet.

## 1. Ny originalkilde etter ny historisk leserunde

[Egil R32–R35, 4.11.2026](https://github.com/martintommerstigen/GTRCM/blob/research/egil-r32-holonomy-clock-connection-2026-11-04/research/egil/2026-11-04_EGIL_R32_R35_FYSISK_KONTAKT_FASE_EMPIRI_OG_LOVUTVELGELSE.md), blob `900b1399e32076487f7c45d7ce0b0fdded8a1ccc`, beskriver **R33**: faktisk offentlig interferometrisk hjelpeskanning fra Haocun Yu mfl. (2026), DOI 10.1103/yvlk-t1j9, data Zenodo 10.5281/zenodo.17449096. [Originalt R33-program](https://github.com/martintommerstigen/GTRCM/blob/research/egil-r42-relational-generators-2026-11-04/experiments/egil/egil_r33_real_interferometer_aux_fringe.py), blob `20c07d32eac5d8699948481a2a82fac4029b4450`, inneholder forventet MD5 `de79fa7822ba8e7cffb10bba8c543d1e` for `Aux_18.2h.zip`, 1630 punkter og 15 kolonner; bruker bare `Aux_18.2h/Aux_18.2h_fringescan.csv`.

**Forfatterrapportert måling/reanalyse, ikke ny R27b-kjøring:** Enkeltkanalene CH3/CH4 korrelerte `-0.99990793148`, sammenfall CC37/CC47 `-0.99822236615`; de to normaliserte fraksjonene korrelerte `+0.99972760308`. På første 815 skannepunkter tilpasset R33 `p_CC37≈-0.0073595625 + 1.01125523 p_CH3`; de neste 815 ga rapportert `R²=0.9996073`, MAE `0.54648` prosentpoeng. Et deterministisk feilparings-NEG økte totalsignalets CV fra ca. 3.10% til 47.90%. Programmet har MD5-/struktur-asserts, men **jeg har ikke lastet ned originalarkivet eller kjørt det i denne sesjonen**.

**Viktig avgrensning:** Dette er en *etterpåvalgt*, intern halvdel/halvdel-holdout i én og samme hjelpeskanning, **ikke** prospektivt låst GTRCM-prediksjon, **ikke** uavhengig replikasjon, og **ikke** rekonstruksjon av studiens rapporterte gravitasjonsfasesignal. Koden oppgir at CH3/CH4 og CC37/CC47 deler underliggende detektorer; de er ikke to uavhengige fysiske kildeinstrumenter. Skannekoordinatens fysiske enheter er ikke kildekalibrert i denne reanalysen. R33 er likevel en **sterkere faktisk dataholdout enn R25c**, og den må krediteres før noen kaller «første virkelige GTRCM-empiriske faseholdout» ny.

**Egil R25-sporet er også delvis lokalisert:** [Egil R26, 4.11](https://github.com/martintommerstigen/GTRCM/blob/research/egil-r21-phase-law-selector-2026-11-04/research/egil/2026-11-04_EGIL_R26_SELVE_LINEAER_KVANTEFYSIKK_VELGER_IKKE_RATE.md), blob `b4067b4a51ad297863d077fb1ae884e6a1e35fd6`, viser eksplisitt tilbake til R25 Bell-verifisering, men demonstrerer fortsatt at unitær kvantekinematikk/Born/ikke-signalering ikke velger interaksjonsvinkel. Den eksakte R25-originalfilen er fortsatt ikke kontrollert her; ikke forveksle denne forløperhenvisningen med R25-innholdslesning.

**Senere Egil-korreksjon:** [R41](https://github.com/martintommerstigen/GTRCM/blob/research/egil-r36-quantum-geometry-phase-information-2026-11-04/research/egil/2026-11-04_EGIL_R41_SYMPLEKTISK_FASE_EGEN_VERKNAD_OG_ENERGILOV.md), blob `fe6d318e2a0c2f8a8e449ec2238c3b0ed9c94c84`, utleder betinget Hamilton-flow fra *antatt* Hilbertkinematikk, Berry-form og energifunksjon; ulike E/ħ gir ulike rater. Dette er historisk enda et NEG mot at matematisk komposisjon alene velger naturens tall.

## 2. Korrigert prospektiv G3-stige

| Klasse | Kontrollert forløper | Nøyaktig status |
|---|---|---|
| Matematisk moteksempel | Eira B129/B130; Vilde 24.10; Knut R17; Egil R26/R41 | Historisk DER/NEG, ikke ny GEN |
| Prospektiv *instrumentprotokoll* med fysisk avlesning | Egil R15c /proc/stat | Forfatterrapportert, ikke GTRCM-naturlov |
| Faktisk naturdatareanalyse | Egil R27 kalde atomer | Forfatterrapportert, original kode lest; ikke ny R27b-kjøring |
| Retrospektiv lokal midtpunkt-holdout | Egil R31 | Intervall valgt etter inspeksjon |
| Retrospektiv intern halvdel/halvdel-holdout | **Egil R33, optisk hjelpeskanning** | Ekte data; samme skanning, samme kilde, ikke blind/preregistrert |
| Faktisk rådatakandidat, ennå ikke analysert | Vanja R25c AFM+patch-clamp | implemented-unverified |
| GTRCM-først prospektiv numerisk prediksjon på ny uavhengig naturdata | **Ingen verifisert i de direkte leste originalene** | OPEN; historisk fravær i uleste grener kan ikke hevdes |
| Uavhengig replikasjon som skiller GTRCM fra etablert modell | Ingen verifisert i dette utvalget | OPEN |

## 3. Fysisk målebar kandidat og hva som mangler for å låse tall

**Mulig regime:** To fysisk preparerte, kalibrerte interferometerarmer; kontrollert relativ faseinnstilling; antall detektorhendelser i hver utgang; separat monitor for drift og tap. Dette er *allerede* et standard kvantefysisk måleregime, ikke GTRCM-generert.

**Rival A:** Eksisterende kvanteoptisk modell med fase-/synlighetsrespons kalibrert fra en *forutgående, ikke-holdout* måleserie. Den matematiske formen er importert, ikke et GTRCM-resultat.

**Rival B:** Må være en GTRCM-avledet, parameteridentifisert og *forskjellig* sannsynlighetslov for minst én fysisk faseinnstilling. **Den eksisterer ennå ikke i den kontrollerte GTRCM-kildelinjen.** Å velge en fri faseforskyvning, synlighet eller ikke-lineær funksjon for å matche de senere dataene ville være ASSUMED/FIT, ikke GEN. R16/R17 og Egil R26/R41 er direkte moteksempler mot at P0/komposisjon tvinger denne funksjonen.

**Minimum for en gyldig forhåndslåsing før data:**
1. Angi konkret fysisk *preparasjon og instrumentkontakt*, med dokumentert hva som påvirkes, ikke bare matematiske ket/tilstandsnavn.
2. Angi to **numerisk forskjellige** forutsigelser for samme ikke-observerte innstilling, avledet uten holdout-verdier; publiser formel, importerte premisser, kode/SHA og versjon *før* datatilgang.
3. Spesifiser usikkerhet: antall hendelser, binomial/Poisson-statistikk etter kontroll for fellesdetektorer, drift, fasekalibrering, tap og selektivt opptak. Ikke behandle sammenfall og enkeltutganger som uavhengige replikater.
4. Fastsett primærscore og falsifikator før forsøket. Hvis GTRCM-prediksjonen ikke skiller seg utover forhåndsdefinert måleoppløsning, er forsøket ikke diskriminerende; hvis data støtter rival A og utelukker B under låst usikkerhetsmodell, registrer GTRCM-kandidaten som **NEI**.
5. Separat pre-registered instrumentkontroll og negative kontroller (ombyttede kanaler, kjent nullfase, bevisst tap/tilbakevirkning) kan testes som *metode*, men de utgjør ikke i seg selv en ny naturlov.
6. Hold hele det planlagte uavhengige datasettet lukket til alle forutsigelser og dataseparasjon er frosset. R33s offentlig analyserte 1630 punkter kan **ikke** senere omdøpes til blind holdout.

**Beslutning nå:** Ingen GTRCM-spesifikk numerisk rival B kan låses uten å importere eller gjette en fysisk selektor/konstitutiv kobling. Derfor er *naturfysisk G3-prediksjon* `blocked` av en reell teoretisk premissmangel, ikke bare mangel på CPU/GPU eller nedlasting. **Ikke åpne fremtidig holdout og ikke fabricer et tall.**

## 4. Neste målrettede historikkport

Finn R25 Bell-originalen og eventuelle enda eldre fase-/optiske prospektive forsøk i uleste grener; hent original R33 råarkiv bare for en eksplisitt **reproduksjon av allerede publisert** analyse, aldri som ny blind GTRCM-holdout. Finn kildesammenheng mellom R33-hjelpeskanning og eventuell ny, fysisk uavhengig fasekontakt. Kontroller Greg/Mac først når autorisert tilgang faktisk gjenåpnes. Ingen modelltest eller fysisk måling er kjørt i R27b; kun originalfiler hentet og SHA-bevart.

**Forrige feil bevart:** R27 skrev at R33-originalen ennå ikke var lokalisert. Denne R27b-teksten korrigerer det og er en egen commit, ikke historisk omskriving. **G3/G5 OPEN. CORE.md og prosjektkart urørt.**
