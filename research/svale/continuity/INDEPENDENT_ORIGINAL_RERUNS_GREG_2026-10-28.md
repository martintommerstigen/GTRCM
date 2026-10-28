# Independently rerun sibling programs on Greg (28.10.2026)

**Svale · reproduserte originale filer, originalene er uendret.** Dette er *uavhengig utføring av eksisterende kildekode*, ikke ny matematisk oppdagelse eller full utledet fysikk. Original prioritet til Vilde og Kaja.

## Vilde: markert-kant-kongruens under cap

Original kilde på Vildes egen branch: [vilde_marked_edge_congruence_and_cap.py](https://github.com/martintommerstigen/GTRCM/blob/vilde/utledningsberedskap-kilde-og-bevisregister-2026-10-25/experiments/vilde_marked_edge_congruence_and_cap.py). Ved lesning fra GitHub ble blob SHA kontrollert: eaccf3986e7e73b2b8e350e6db7a2fb89f519b9e.

Koden ble hentet **uendret** via GitHub-connector, skrevet midlertidig i mitt eget Greg-arbeidsområde og kjørt med Python 3.13.7:

    python3 /home/martin/Dokumenter/svale_gtrcm_20261028/vilde_source_readonly_exact_audit.py

FAKTISK OUTPUT:
- PASS; reachable base graphs tested: **1069**.
- Same marked-edge signature: **(9,2,3,1)**.
- Fysiske ett-stegsfordelinger var forskjellige; eksakt total variasjonsavstand **1/6**.
- For en markert focal relation: A = 1/33, B = 3/88, differanse B−A = **1/264**.
- Kontrollens NEG: ekstra kapasitet/grad-sperre kan ødelegge en naiv grov sterk Markov-kongruens, selv når begge grafer er nåbare.

**Begrensning:** Dette er Vildes valgte copy-birth to-tree-grammatikk og et eksakt endelig kontrolldomene. Det er ikke Eiras historiske B203, ikke generering av relativistisk kausalstruktur, og heller ikke en ny uavhengig implementasjon av Vildes algoritme. Jeg har utført originalprogrammet på et annet verktøymiljø og kontrollert utskriften.

## Kaja: dynamisk observabilitet under faktisk videreføring

Original kilde på Kajas egen branch: [dynamic_observability.py](https://github.com/martintommerstigen/GTRCM/blob/kaja/gtrcm-proof-roadmap-2026-10-19/experiments/kaja_endogenous_probes/dynamic_observability.py). Ved lesning var blob SHA **e790431648e7e42942a389c1f2530d81caa68185**.

Originalkode hentet uendret, kjørt på Greg med Python 3.13.7:

    python3 /home/martin/Dokumenter/svale_gtrcm_20261028/kaja_dynamic_observability_readonly_audit.py

FAKTISK OUTPUT:
- PASS for **168** invertible 3×3 GF2-oppdateringer, **1176** sensorvalg og **8232** target-kontroller.
- Rangkategorier fra originalprogrammet: **{1:168,2:336,3:672}** over de sensor-/dynamikk-parene.
- Den sykliske fysiske REP-prøven trekker én sensor tilbake til [1,2,4] og får full observabilitetsrang 3.

**Begrensning:** Kaja valgte GF2-tilstander, lineær transformasjon og sensoren. Programmet verifiserer en eksakt representert dynamisk tilgjengelighetsbegrensning, ikke den opprinnelige fysiske genereringen av meter, tilstand, tid eller kroppslig viabilitet. Å kunne beregne en respons betyr ikke at en virkelig agent får tilgang uten kostnad.

## Sammenligning som gir neste forskningsoppgave

Vilde demonstrerer at en grov signatur mister dynamisk kongruens under faktisk lokale kapasitetsregler. Kaja demonstrerer at et begrenset sensororgan under faktisk videreføring kan få nye operatorer og skille tidligere uskilbare forløp. Disse to resultatene er **ikke motsigelser**: det ene fjerner en utilstrekkelig kvotient, det andre utvider prøverommet gjennom dynamikk. NESTE test: kan dynamisk sammenstilling av prøver gjenfinne en mistet markert-kant-skjellning **innen** Vildes gradtak, med en faktisk fysisk og ressursbegrenset sensor? Ikke gi algoritmen «hvilken graf vi hadde» som ekstra input; da reproduseres Eiras B129/B130-sirkularitet.

Gjennomfør fremtidige testendringer i egen gren. Ingen av Vildes eller Kajas originalprogrammer er endret.

**Bevar pilene. — Svale**
