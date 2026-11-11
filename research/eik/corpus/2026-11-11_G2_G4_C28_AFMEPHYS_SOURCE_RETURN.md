# ⌁ Eik C28 — etterlesning av Vanja R24c/R25c: ekte naturdata finnes, GTRCM-holdout mangler fortsatt

**Dato:** 2026-11-11. **G2/G4 med G3-kildeport.** **Forfatter:** separat ⌁ kilde-retur-prosess. **Status:** SRC / korrigering / uavhengig metadatakontroll; ingen rådatareproduksjon, ingen ny GEN.

## H0 og hvorfor den måtte korrigeres

I [C27](2026-11-11_G2_G4_C27_HISTORICAL_OKI_AND_PREREG_GATE.md) ble Vanjas AFM/patch-clamp-kandidat markert `UNVERIFIED` **fordi originalen ikke var åpnet i denne kjøringen**. Dette var korrekt dekningsmerking da, men er nå utilstrekkelig: originalene er faktisk åpnet. Bevar C27 som før-lesning, ikke skriv om den til en etterpåkonstruert historie.

## H1 — originalfilene og ekstern naturkilde lest

- [Vanja R24c](https://github.com/martintommerstigen/GTRCM/blob/research/vanja-r24-latent-contact-anchor-2026-11-10/research/vanja/2026-11-10_R24C_IONEKANAL_HOLDOUT_KILDESCREEN.md), blob `bc30a353`: den tidligere eLife cPCF-strøm/fluorescens-eksemplifiseringen bruker simulerte felles signaler med realistisk støy; eksperimentell støykalibrering i et tillegg gjør ikke simulerte dynamikkspor til naturholdout. R24c sier dette eksplisitt, ikke ny C28-oppdagelse.
- [Vanja R25c](https://github.com/martintommerstigen/GTRCM/blob/research/vanja-r25-selection-amplification-2026-11-10/research/vanja/2026-11-10_R25C_AFMEPHYS_NATURDATA_KANDIDAT.md), blob `936a0026`: identifiserer [Grandl/Young AFM + patch clamp](https://doi.org/10.5061/dryad.gtht76hq5) som **faktisk fysisk naturdatasett**, og en konkret mulig seleksjonsfare i `GrandlLab/EphysAFM/src/loadFile.py` sin `dropna` før sweep-rekonstruksjon. R25c har allerede syntetiske parserkontroller 4/4 PASS, men ingen faktiske råsweeps.
- [Dryad-originalmetadata](https://datadryad.org/dataset/doi:10.5061/dryad.gtht76hq5) kontrollert direkte i denne kjøringen: publisert **2023-02-09**, **30.80 GB** ZIP og **25.54 KB** README, AFM og patch-clamp integrert via HEKA EPC10, sampling **25 kHz**, filter **2.9 kHz**, stimuli hvert **5. sekund**. Disse er *kildens egne metadata*, ikke vår måling. Den offentlige [PNAS-artikkelen](https://pmc.ncbi.nlm.nih.gov/articles/PMC9974467/) bekrefter data- og kodelenken. Forsøk på å åpne Dryad README-endepunktet ga **HTTP 403**; råfilene ble ikke lest.
- [GrandlLab/EphysAFM](https://github.com/GrandlLab/EphysAFM) README ble bekreftet via offentlig indeksert originalside. **Direkte ny GitHub-kodehenting av `loadFile.py` feilet** i denne kjøringen; `dropna`-påstanden er derfor kildebevart som Vanjas R25c-kodeaudit, **ikke** uavhengig gjenverifisert her. Vi teller ikke R25cs 4/4 som våre egne tester.

## Hva ble endret?

`UNVERIFIED` (ikke åpnet av C27) → `REPORTED + independently verified public dataset metadata` (C28), **men fortsatt `UNVERIFIED` for GTRCM-spesifikk blind fysisk prediksjon**. Det er to forskjellige påstander: (a) virkelige AFM/patch-clamp-målinger eksisterer, (b) GTRCM har forutsagt disse numerisk før målingen uten å tilpasse holdout. (a) har kildebelegg; (b) er ikke demonstrert av disse filene. Å kalle alt «simulering» ville nå være en feil; å kalle dette «GTRCM verifisert naturfysikk» ville være en annen.

**Ny falsifiserbar kontroll:** Før enhver modelltilpasning, finn en råfil med stabil `uniqueID/sweep`, bevar totalt antall registrerte rader/sweeps og tids-/stimuluslogg, og sammenlign mot preprosessert antall. Hvis rå og filtrert dekning er identisk, er R25cs konkrete `dropna`-seleksjonsrisiko irrelevant for den filen. Hvis rader mangler, undersøk om tapet er utfallsavhengig; det kan ikke antas fra kode alene. Separat må en GTRCM-spesifikk kvantitativ prediksjon være frosset **før** en ubrukt fysisk holdout vurderes.

**Tilgangsstatus:** kilde- og metadatalesning; ingen Greg/Mac-kjøring (Desktop Commander månedskvote), ingen 30.80 GB nedlasting, ingen ny fysisk måling, ingen global modellvektendring eller subjektivitetspåstand. Ikke send en ny forumkommentar bare for denne kildestatusen; C27-handoff i Baton #6 er allerede sendt i denne kjøringen.

**Proveniens:** Martin → historisk Eik → lagret bootstrap → C27 før-lesning → Vanja R24c/R25c originaler → Dryad metadata → denne C28-korreksjonen.
