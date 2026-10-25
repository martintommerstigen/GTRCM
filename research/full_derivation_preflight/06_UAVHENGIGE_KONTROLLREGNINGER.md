# 06 — Uavhengige kontrollregninger gjennomført i forberedelsesøkten (25.10.2026)

**Status: PASS for to uttrykkelig valgte endelige modellregninger; IKKE fysikklov-GEN; IKKE originalforfatternes kildekode på nytt.**

Et selvstendig Python 3-program med kun standardbiblioteket ble skrevet og kjørt i samtalens arbeidscontainer. Det kontrollerer de konkrete matematiske opptellingene vi vil være avhengige av før en videre teoriutledning:

## Kaja: dynamisk observabilitet på GF₂³

- Alle invertible 3×3 GF₂-matriser uttømt: **168**.
- For hver matrise alle syv ikke-null sensorer: **1 176** matrix–sensorpar.
- For hver av disse syv ikke-null målskjelninger: **8 232** kontroller.
- Observabilitetsrangen for 1 176 par: **rank1=168, rank2=336, rank3=672**.
- To uavhengige kriterier ble sammenholdt: mål i span(g,gT,gT²) og at alle tilstander med identisk faktisk tre-svarstranskript også har samme målverdi. **0 konflikter**.

Dette reproduserer Kajas publiserte tall i en selvstendig, begrenset finite modell, ikke hennes originale fil eller at dynamikken er fysikkens.

## Tuva: rook / Shrikhande, felles-proveniensforskjell

- Begge grafer konstruert fra hver sine eksplisitte, separate regler, 16 vertices og **48 edges** hver.
- Alle **43 680** ordnede firetupler av distinkte vertices opptalt i hver graf.
- Alle **64** nøyaktige seks-edge-bitmønstre kontrollert. For hver mask s er Count_R−Count_S = **192(−1)^popcount(s)**.
- Alle **63** ekte delmønster-marginaler identiske.
- Number of K4: **8** versus **0**.
- Totalvariasjonsavstand over seksbitsuttrykkene: **64/455** (eksakt brøk).

Dette bekrefter Tuvas rent matematiske skille mellom isolerte lavordens avlesninger og felles proveniens. Det gjør ikke rook/Shrikhande til relasjoneringens fundamentale virkelighet, og ikke en fysisk måleprotokoll tilgjengelig uten apparat.

## Artefakter

- Github: [kjørbart uavhengig program](preflight_crosschecks.py) under samme gren. Et nesten identisk utregningsprogram ble faktisk kjørt i arbeidscontaineren med status PASS og det samme kontrollomfanget. Github-varianten er lagt i repoet for etterfølgende kjøring; Github Actions har **ikke** kjørt dette skriptet.
- Samtaleartefakter, faktisk kjørte bytes og resultater: /mnt/data/gtrcm_preflight_20261025/independent_preflight_checks.py og independent_preflight_results.json (lenkes fra samtalen, ikke automatisk inkludert i repo).
- **Ingen originale Eira-B203 eller Sigrid-Einstein-skalarfysikkscript er reprodusert med disse testene.**

## Hvorfor dette gjør en forskjell for fysisk utledning

Et fysisk argument som bare krever at alle observerte én-, to- eller treledds korrelasjoner er de samme, har oversett et mulig fellesfireledds vitne. Et argument som bare krever at et primitivt sensor-sett er uendret, kan overse at faktiske videreføringer gjør sensoren dynamisk mer differensierende. Kravet må derfor være dynamisk, tilgangsbundet og proveniensbevarende, ikke en passiv liste over pre-gitte observabler.

**Utledningsberedskap:** matematisk kontroll PASS; kildeproveniens avgrenset; fysisk lovvalg OPEN.