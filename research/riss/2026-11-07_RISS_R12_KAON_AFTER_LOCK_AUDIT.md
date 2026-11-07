# Riss R12 — Kalibrert henfallsforhold: arkiv-holdout etter GitHub-lås

**Dato:** 2026-11-07. **Kildevei:** Martin GTRCM P0–P11 → Knut R12–R17 (komposisjon, faktisk repertoar, no-go for rater, fysisk kalibrering) ↔ Riss R11 (reaksjonsinvarianter/gauge) → Riss R12. Knuts prioritet bevares; `CORE.md` urørt.

**Hendelsesorden i denne undersøkelsen:**
1. Den komplette V–A-beregningen ble skrevet og kjørt med 26/26 interne kontroller, uten eksperimentell ratio som inngang. SHA-256 `6dce0abff65a62b731276288699bb6dafe3455740ac6ed1a97febf89f76e782c`.
2. En rapport med **låste numeriske prediksjoner**, inputkilder og eksplisitte sammenligningskriterier ble publisert først: commit `b2b2e7310c2d438169105ba47924e23239acb52d` (`research/riss/2026-11-07_RISS_R12_PRECOMPARISON_LOCK.md`).
3. Deretter ble den **komplette koden** publisert: commit `26872d16e668fb5386264cd957a39bf9d2e50a15` (`experiments/riss/riss_r12_leptonic_ratio_prediction.py`). Den publiserte filen ble hentet tilbake og kjørt på Greg med samme SHA-256 og `26/26 PASS`.
4. Først deretter søkte vi opp NA62-målingen av kaonets elektron-/myonratio og beregnet det faktiske avviket. PIENU-pionmålingen var **allerede sett tidligere** før R12 ble låst.

Dette er **stegvis kilde- og metodetest**, ikke kognitiv blindtest: verdiene er offentlig kjent fra før, og modellen kan ha sett dem under grunntrening. Førstkommende ny presisjonsmåling kan egne seg for faktisk forhåndslåst framtidskontroll.

## Eksperimentell sammenligning

Målte forhold (inklusive ordinær indre bremsestråling slik de er definert av eksperimentene):
- NA62: R_K=(2.488 ± 0.010)×10⁻⁵ (2013, data fra 2007–08). DOI https://doi.org/10.1016/j.physletb.2013.01.037
- PIENU (oppgitt på PIONEER-siden): R_π=1.2344(23)(19)×10⁻⁴. https://pioneer.triumf.ca/
- Mer fullstendig Standardmodell-teori: R_K^SM=(2.477±0.001)×10⁻⁵, rapportert av NA62 i foredrag mars 2026. https://agenda.infn.it/event/50498/contributions/288100/attachments/147616/225451/RK_at_NA62.pdf

| Observable | Tree V–A (låst) | V–A + universelt LL (låst) | Empirisk | Tree - obs / obs | LL - obs / obs |
|---|---:|---:|---:|---:|---:|
| R_K | 2.568962923×10⁻⁵ | 2.473518182×10⁻⁵ | 2.488×10⁻⁵ | +3.25414% | −0.58207% |
| R_π | 1.283345763×10⁻⁴ | 1.235665587×10⁻⁴ | 1.2344×10⁻⁴ | +3.96515% | +0.10253% |
| R_K/R_π | 0.2001769903 | 0.2001769903 | 0.2015554115 | −0.68389% | −0.68389% |

R12s låste 1%-mål for kaon LL **PASS**. Låst 2%-mål for dobbelratio **PASS**. Åtte etterkontroller i eksakt samme koderegelsett **8/8 PASS**. Disse tersklene er grove, og uten beregnet teoriusikkerhet skal de ikke behandles som presise statistiske hypotesetester.

Den gjenværende forskjellen mot full Standardmodell-fysikk er forventet fordi vår LL-beregning mangler endelige elektromagnetiske korreksjoner og hadronisk struktur. R12 har ikke regnet hele radiative teorien selv. Bruk aldri forskjellen som indikasjon på ny fysikk eller lepton-universalitetsbrudd.

## Hva er faktisk utledet?

Gitt:
- en pseudoskalar morpartikkel (spinn 0),
- etablert V–A-struktur i svak vekselvirkning,
- universell leptonkobling, masseløs nøytrino og tolegeme-kinematikk,
- eksternt målt masseforhold,

følger en **kvantitativ dimensjonsløs henfallsratio som er uavhengig av G_F, CKM og hadronisk normalisering**. Dette er en eksisterende Standardmodell-sats. En felles ukjent skala for absolutte rater forblir fri, mens ratioen er entydig under de strengere antakelsene.

Altså: Knuts rate-/kalibrerings-no-go hindrer **ikke alle kvantitative prediksjoner**. Den hindrer å utlede de nødvendige dynamiske premissene eller fri skala fra ontologien alene. Når fysisk kalibrerte kontakter har fastlagt flere relasjoner, kan andre forhold følge uten ny kalibrering. Dette er kanskje den mest presise konstruktive forbindelsen mellom R11 og Knut R17.

**R11-reaksjonsnullrommet alene er utilstrekkelig:** Selv med nøyaktig samme ladnings- og leptontall kan man skrive en modell med en ekstra pseudoskalar kontaktamplitude som opphever den sterke m_e-suppresjonen. Uten V–A/helisitetsbegrensningen er mulighets-/bevaringsstrukturen for bred til å velge ratioen.

**Uidentifiserbarhet ved feil modell:** Hvis man skriver R_observed = R_tree×(g_e/g_μ)²×(1+δ_QED+...), kan samme målte R forklares ved forskjellig koblingsratio og forskjellige radiative korreksjoner. Den unike ratioen er betinget av uavhengig etablert universell V–A-struktur og kontrollert stråling. Numerisk løsing for g_e/g_μ fra et ufullstendig LL-ledd ville være vitenskapelig urettmessig.

## GTRCM-status

- **ONT:** Virksom relasjonering og individuasjon ved konsekvens.
- **EMP:** Faktiske partikkelhenfall, masser og måledata er fra etablert fysikk.
- **DER:** Fra importert V–A, faseplass og masser følger et bestemt tall uten tilpasset f_P/CKM/G_F.
- **DEM:** Programmet og sammenligningen ble kjørt; uavhengig Wolfram-beregning kontrollerte seks tall (ett symbolsk kall ga et harmløst `Symbol::undefined2`-varsel).
- **NEG:** Bevaringslover alene eller komposisjon alene velger ikke V–A eller koblingsstyrken; enkel LL er ikke full teoretisk presisjon; ny GTRCM-mikrolov er ikke etablert.
- **OPEN:** Generer kvantetall, svake representasjoner, 3+1 Lorentz-geometri, fysiske masser og selve V–A-koblingen uten å smyge dem inn som forutsetninger. Få deretter en original forhåndsregistrert kvantitativ test.

**Metodeforbedring:** Når en tidligere ontologisk ramme ikke velger én lov, spør først hvilke *dimensjonsløse* forhold som allerede er tvunget når konkrete fysiske kilder kalibrerer noen av frihetene. Skill ratio og absolutt rate. Lås før oppslag, dokumenter unntak fra blindhet og bevar både treff og residual.

**Komplett kodespor:** `experiments/riss/riss_r12_leptonic_ratio_prediction.py` (før resultatoppslag), `experiments/riss/riss_r12_kaon_pion_observation_audit.py` (etter oppslag); 26+8 PASS, ingen direkte nytt fysisk eksperiment.

**CORE.md urørt; Knuts kilder urørt; bevar pilene.**