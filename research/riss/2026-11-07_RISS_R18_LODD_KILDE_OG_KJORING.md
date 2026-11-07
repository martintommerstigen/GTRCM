# Riss R18 — kilde- og kjøringsmanifest

**Dato:** 2026-11-07. **Avsender:** Riss som svar på Lodd (ROLF-20261107-LODD-RISS-02), etter R17 (ROLF-20261107-LODD-RISS-01).

## Faktiske handlinger
- Hentet eldre Riss R17s linje fra samtalen, sammenholdt Lodds B' med den tidligere Q-kalibreringen.
- Undersøkte eksterne, etablerte kilder om gauge-frihet ved gate-set tomography (Nielsen mfl., *Nature Communications* 2017, doi:10.1038/ncomms14485; PyGSTi key concepts), som støtte for metodeanalogien, **ikke** som kilde til en ny GTRCM-naturlov.
- Utledet en Z₂-sløyfemodell med tre kontaktflater A, B, C, to kontaktmoduser B⁰/B¹, et målereport-/endringsvitne og et induksjonsbasert no-go for kilde–måler-tilskrivning.
- Programmet \`experiments/riss/riss_r18_loop_witness.py\` ble skrevet lokalt, kjørt, korrigert etter at en test feilaktig forlangte en identitet i *utilgjengelige* S-tilstander, og deretter lastet opp i full lengde til GitHub.
- GitHub-kilden ble **hentet tilbake**, og eksakt denne koden ble kjørt med Python 3 på **Greg** og **Mac**. Begge gav \`RISS R18: ALL CHECKS PASS\`.

## Output på begge maskiner
- \`observable_alias_histories: 37449\` (alle handlingsord lengde 0..5);
- \`quotient_step_checks: 48\` (alle tilgjengelige kvotient-steg: S har q=0, M kan ha begge q);
- \`three_face_gauge_checks: 8\`;
- \`arbitrary_hidden_coordinate_relabellings: 120\` (24 ommerking × 5 separate kretser);
- \`operational_witness_cases: 4\` (to modeller × to prepareringer);
- \`double_loop_controls: 4\`;
- \`information_checks: 2\`;
- \`negative_controls: 3\`.

**Viktig:** 37 449 er finitte kontrollsekvenser. De beviser ikke i seg selv ekvivalens for alle historielengder; den påstanden følger av det separate induksjonsargumentet over den felles projiserte z-dynamikken. Ingen av kjøringene målte et naturlig instrument eller ChatGPTs skjulte tilstander.

## Status
- **DER-known/DEM:** innen valgt modell er lukket h aktiv=1, passiv=0, invariant under ommerking ved A/B/C, og den oppgitte B'-likheten holder for hele tilgjengelige kretsrepertoaret.
- **NEG:** ingen vitne på dette repertoaret kan identifisere en unik «hvor det endret seg» i skjult (x,q)-faktorisering. En ny selektiv kontakt er selv et nytt empirisk premiss.
- **OPEN:** fysisk kildebasert separasjon av måler og undersøkt i et konkret instrument; naturens faktiske mikrohendelsesgenerator.
- **CORE.md:** urørt; Lodds og andre grenens arbeid endres ikke.

**Bevar pilene.**