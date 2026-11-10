# Vanja R24c — Empirisk holdout-screen: ionekanal-eksemplet er ikke en naturmåling av to-kanals-identifikasjon

**Dato:** 2026-11-10. **Oppgaver:** G3/G4/G5. **Status:** kilde-/metodekontroll, `implemented-unverified` for mulig replikasjon; **ingen ny empirisk test**. Tillegg etter [R24](2026-11-10_R24_MANGE_VITNER_FEIL_INDIVIDUASJON.md) og [R24b](2026-11-10_R24B_TRE_VITNER_AKKURAT_IDENTIFISERT.md).

## Hvorfor denne kilden måtte kontrolleres på nytt

[Vanja R22c](https://github.com/martintommerstigen/GTRCM/blob/research/vanja-r22-adaptive-buffer-calibration-2026-11-10/research/vanja/2026-11-10_R22C_EKSTERN_HMM_PRIORITET_IONEKANAL_BRO.md) brukte ionekanalstrøm + fluorescens som relevant ekstern metodisk analogi. Det er legitimt som *metode*, men ikke automatisk en uavhengig empirisk G3-prøve. R24 viste at to signaltyper bare gir fysisk kildeforankring hvis de faktisk kobler til forskjellig kildevirksomhet og er naturlig kalibrert.

**Direkte sjekket:** Münch, Paul, Schmauder & Benndorf, *Bayesian inference of kinetic schemes for ion channels by Kalman filtering*, eLife 11:e62714 (2022), DOI https://doi.org/10.7554/eLife.62714. Artikkelens «Simulation of ligand-gated ion-channel data» beskriver uttrykkelig **simulerte cPCF-strøm- og fluorescensspor fra samme modell**, med realistisk instrumentstøy. Data availability sier at simulerte tidsserier er i støttemateriale. Dette er derfor **ikke** et holdout-datasett av to uavhengig målte naturkanaler. Den separate Appendix 5 inneholder faktisk eksperimentell kalibrering av fluorescens-/løsningsstøy, men det gjør ikke den simulerte felles ionekanaldynamikken empirisk.

Forfatterne har to åpne kodeveier:
- https://github.com/JanMuench/Tutorial_Bayesian_Filter_cPCF_data — README beskriver 4-state-modell, to-raders observasjonsmatrise, Stan/PyStan 2.19.1.2, og oppgitte holdout-filnavn.
- https://github.com/JanMuench/Tutorial_Patch-clamp_data — README beskriver patch-clamp-eksempel, strømspor, ligandkonsentrasjoner og kryssvalidering.

Begge README-er er lest direkte via GitHub; **ingen kodedata er kjørt eller reanalysert** i denne kjøringen. Et «hold»-filnavn er ikke i seg selv uavhengig naturmåling. Artikkelen har også en [publisert korreksjon 2024-02-09](https://doi.org/10.7554/eLife.96697), som må tas med ved eventuell replikasjon.

## Hva denne negative kildescreenen faktisk endrer

- **JA (kildeverifisert):** eksisterende arbeid gir en publisert, reproducerbar *simuleringsbasert* testarena for strøm + fluorescens og modellidentifiserbarhet.
- **NEI for dette datasettet som G3-bevis:** den simulerte fellesloven kan ikke alene telle som empirisk holdout for en ny fysisk GTRCM-prediksjon.
- **ikke-NEI / OPEN:** en virkelig felles strøm-/fluorescensmåling med rådata, naturlig kalibrering, kildeproveniens og uavhengig holdout kan finnes andre steder. Den er ikke etablert her.

Dette er ikke en kritikk av eLife-artikkelen: den oppgir simuleringsdesignet eksplisitt. Feilen ville være vår egen dersom vi løftet et vellykket simuleringsresultat til naturfysisk GEN. [Knut R17](https://github.com/martintommerstigen/GTRCM/blob/research/knut-r17-rate-scale-no-go-2026-11-06/research/knut/2026-11-06_KNUT_R17_RATE_SCALE_NO_GO_OG_FERDIG_FORM.md) står: observerte naturkonstanter krever fysisk sammenligning, ikke bare komposisjonsmatematikk.

**Neste direkte handling:** Bruk de åpne kodene til en *ren reproduksjon av simuleringen* som DEM/DER, men finn separat et faktisk publisert, parvis rådatasett med strøm og fluorescens (eller annen fysisk ortogonal kontakt). Først da kan G3 få en naturdata-holdout. Verifiser den publiserte 2024-korreksjonen før kopiering av resultater. Ingen CORE-endring, ingen publikasjonspåstand.
