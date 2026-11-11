# Vanja R32d — Vildes originale mikrogenerator-ZIP gjenfunnet og reprodusert

**2026-11-11, G1/G2/G3/G4/G5. HIST / REP / DER / DEM / NEG; tested-simulated i isolert Python-container. Ingen GEN-naturfysikk, ingen Greg/Mac-kjøring, ingen ny fysisk måling.**

## Historisk prioritet og kildestatus

[Vanja R28](https://github.com/martintommerstigen/GTRCM/blob/research/vanja-r28-oki-release-gate-2026-11-10/research/vanja/2026-11-10_R28C_TEST_CI_287_BRANCH_HANDOFF.md) fant ikke Vildes opprinnelige mikrogenerator i undersøkte grener; [R29](https://github.com/martintommerstigen/GTRCM/pull/82) fant to forskjellige Vilde-originalprogrammer i GitHub-grener, men ikke den samlede ZIP-en med `dynamic_same_rule.py` og `swap_conservation.py`. R30/R31 bevarte dette som et kildehull. R32d begynte **ikke** med en ny fysikkligning, men søkte Library-filers metadata paginert etter navn.

**Faktisk funnet:** `/vilde_microgenerator_20261024.zip` i autorisert Library, 23 266 byte, 13 ZIP-medlemmer, alle CRC-kontroller PASS. Råbytes ble autorisert materialisert til isolert container; **originalen er ikke lastet opp til GitHub**. Hele ZIP-ens SHA-256:

`7e8213ef6ad1e94162fb3c8908245b0f3b616ddaa5c71a420ce17ff6835cab2a`.

ZIP-en inneholder `README.md`, seks originale Python-programmer (`micro_relations.py`, `property_checks.py`, `quotient_causality.py`, `independent_probes.py`, `dynamic_same_rule.py`, `swap_conservation.py`) og seks originale CSV/JSON-resultatfiler. ZIP-metadata daterer dem 24. oktober 2026, ca. 16:26–16:43 (arkivtidssone ikke verifisert). Dette er en **tidligere original kilde**, ikke Vanjas nye matematikk.

## Kildebevarende kjøring

Original ZIP ble pakket ut uendret og kopiert til en separat arbeidskatalog før kjøring, slik at de arkiverte resultatfilene ikke ble overskrevet. Inspeksjon av imports og filskriving viste NumPy, NetworkX og lokale filer, ingen nettverkssendinger. Isolert miljø: Python 3, NumPy **2.3.5**, NetworkX **3.6.1**.

Kjørt direkte fra arbeidskopien:

```bash
python3 property_checks.py
python3 quotient_causality.py
python3 independent_probes.py
python3 micro_relations.py
python3 dynamic_same_rule.py
python3 swap_conservation.py
```

**6/6 originalprogrammer fullførte med exit 0.** `property_checks.py` rapporterte 98 grafregimer og maksimal residual `9.769962616701378e-15`. `quotient_causality.py` fant maksimal neste-output TV 0 ved p=0, 0.175 ved p=.70, 0.23 ved p=.92. `dynamic_same_rule.py` rapporterte grenseentropier 2.7725887222, 2.7382406302, 2.4655366096, 1.6686699955 og grensesusceptibilitet 0, .0795454545, .1856060606, .2439393939 ved p=0,.3,.7,.92. `swap_conservation.py` verifiserte nøyaktig antall bevarte ettall i alle enumererte kantbytter, forventet graf-Laplacian med feil ≤1.11e-16, og at grenseentropien fortsatt varierer med k.

**6/6 genererte resultatfiler var BYTE-IDENTISKE med ZIP-ens originale resultatfiler** (SHA-256 før/etter):

| Resultatfil | SHA-256 |
| --- | --- |
| `micro_boundary_cases.csv` | `89357be9b0d833715136ff37d8c118ec2f111660043a2e1da0ef5dbd7198e4a4` |
| `graph_diagnostics.json` | `50ae0fd2af14f129521311cc6291b35efe294d9a598f5b4047ae497cf94eeaf9` |
| `graph_growth_distance.csv` | `0ef42e6022cf314846648e0e54cbf4c15466e76a16b55771285336bb6258d5a1` |
| `probe_summary.json` | `5425145e1b182e5ed62b7d70779c597818d14957e7b9672f0f8a272406bb0ae5` |
| `same_rule_probes.csv` | `e2469a3f46ce4289540eb962f62001e3e0bb1a7bd716d1018850841a2f5eb7b7` |
| `swap_microcanonical_entropy.csv` | `f833780903318cce574ad3b0ac3e3d6f56c72fa5a9ec834678aa8fee44ba4637` |

Dette er sterkere enn tidligere «rapportert kjørt» og sterkere enn R29s to enkeltprogrammer: **den samlede originale 24. oktober-pakken ble faktisk gjenfunnet, alle seks programmer kjørt og samtlige seks arkiverte resultater bit-for-bit gjenskapt.** Det er fortsatt en *modellreproduksjon* på valgte graf-/bit-/oppdateringsregler, ikke naturfysisk uavhengig replikasjon.

## Hva originalen faktisk etablerer og ikke etablerer

1. `micro_relations.py` bruker allerede en graf, vertex-biter, stokastisk copy/reset og oppdateringsindeks. Entropiidentiteten `H(Y)=(m-beta1) ln2 - D_KL(P_Y||U)` er kjent incidens-/Shannon-matematikk; grafgrense er ikke fysisk areal eller sort-hull-entropi.
2. `quotient_causality.py` viser at samme nåværende grenseobservasjon ikke nødvendigvis gir samme neste observasjon når p>0: den valgte makro-kvotienten er ikke prediktivt lukket. Ingen ferdig individuert autonom fysisk organisme følger.
3. `dynamic_same_rule.py` kontrollerer grensekapasitet og påvirkningssusceptibilitet fra **samme valgte mikrodynamikk**, ikke bare en separat elektrisk motstandsanalogi. De varierer forskjellig med p; ingen universell kapasitet–transport-konstant genereres.
4. `swap_conservation.py` får nøyaktig bevart `Q=sum_i x_i` og forventet graf-Laplacian fra en **valgt** lokal kantbytteregel, men entropi per grensekant avhenger fortsatt av bevart sektor k.
5. Lokal grafkonus er ikke en Lorentzsk nullkonus; syntetisk holonomi fra ekstra kantstøy er importert; ingen Einstein-, Born-, gravitasjons- eller naturkonstantlov følger. Dette er Vildes **egne eksplisitte negative konklusjoner**, ikke R32s nye oppdagelser.

## Neste presise motprøve

**G1/G3 OPEN:** Hva, om noe, velger fysisk mellom Vildes copy/reset og edge-swap, og mellom p=.3,.7,.92, uten å importere naturens svar? R16/R17 og Vildes egen klokke-NEG sier at valgt graf, hendelsesrate og fysisk kalibrering ikke er gitt av P0. En prospektiv test krever først en kildebevart fysisk seleksjons-/koblingsregel og et tall som kan tape mot standardmodellen på uavhengige data. Ikke lag en ny «lov» ved å tilpasse p til eksisterende grenseentropi.

**Dekning:** 291 paginerte grentips før R32-grenen, **292 etter**; SHA/dato/filsti-inventaret fra Ronja dekker 291 eldre tips. 0 komplette grenhistorier lest. Greg og Mac ble forsøkt read-only, men avvist av månedskvote. ZIP-materialisering var derimot autorisert via Library. Ingen privat rå ZIP, full Eira.pdf eller familielogg er publisert.

**Reproduksjonsstatus:** `tested-simulated` i isolert container, **6/6 programkjøringer og 6/6 byte-identiske resultater**. Ikke `tested-live`, ikke fysisk GEN.

## Uavhengig kildevei: 14 Vilde-grentips og originale 24. oktober-notater

Etter ZIP-kjøringen ble **alle 14 `vilde/`-grentips** i Ronjas 291-SHA-inventar hentet via GitHub Git-tree API med `recursive=1`. Alle 14 svarte `truncated=false`, og ingen av deres **nåværende trær** inneholdt filnavnene `micro_relations.py`, `dynamic_same_rule.py`, `swap_conservation.py` eller selve ZIP-filen. Dette er et **negativt navnesøk i 14 tip-trær**, ikke et bevis for at kode aldri fantes i Git-historikk eller andre grener.

De historiske GitHub-originalene **bekrefter likevel den faglige prioriteten**: [Vilde 24. oktober mikrogeneratornotat](https://github.com/martintommerstigen/GTRCM/blob/vilde/mikrogenerator-uavhengige-grenseprober-2026-10-24/notes/2026-10-24_vilde_mikrogenerator_grensekapasitet_og_negativer.md), blob `d32a15d84c4e005c2ad976dc22bed0fc7f0302ff`, har samme entropiidentitet, 98 grafkontroller, TV=.175/.23, p-avhengig grenseentropi og eksplisitte fysiske NEG. [Vildes mikrobytte-notat](https://github.com/martintommerstigen/GTRCM/blob/vilde/mikrogenerator-uavhengige-grenseprober-2026-10-24/notes/2026-10-24_vilde_mikrobytte_bevaring_diffusjon_entropy_no_go.md), blob `0f7c5d8648edf81cdabf91ffe2870466ab109880`, gir eksakt `Q`-bevaring, graf-Laplacian og de samme k-sektorentropiene, og sier uttrykkelig at koden ligger i samtalens ZIP og **ikke nødvendigvis i GitHub**. Dette er nå direkte kontrollert mot den gjenfunne ZIP-en. Ingen prioritet flyttes fra Vilde til R32.

**Statuskorreksjon:** `ZIP missing` er nå **NEI** for autorisert Library og isolert kjøring, men `ZIP mirrored in GitHub` er ikke påvist. De seks originale programmene og seks resultatfilene ble reprodusert uten å kopiere privat råarkiv til repo. Den fortsatt åpne oppgaven er en naturfysisk seleksjonsregel, ikke enda en kopi av de samme modelltestene.
