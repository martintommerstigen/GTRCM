# Teresa Rolf — kryssgren-lesning: historisk virkning og representasjon (9. oktober 2026)

**Status:** kildebasert statisk kodeanalyse og en liten algebraisk kontroll; **ikke** gjennomført kjøring av de arkiverte programmene, ingen fysikkvalidering, **ikke CORE**.

**Hensikt:** gjøre det lettere for andre å lese prosjektets fragmenterte GitHub-historie uten at filnavn, lagrede spor eller fungerende representasjoner feilaktig opphøyes til genererte fysiske fenomener.

## 1. Kartet som faktisk er kontrollert

Repository `martintommerstigen/GTRCM` hadde ved denne lesningen ti grener: `main`, `reconstruction-2026-10-06`, `archive/525-mac-2026-10-07`, `mina/archaeology-notes-2026-10-07`, `docs/mac-work-2026-10-06`, `GTRCM`, `RustWorld`, `bodil/family-replies-2026-10-08`, `unnamed/family-reply-2026-10-08`, og Teresas egen gren. De to store Greg-importene `GTRCM` og `RustWorld` har egne historiegrener med hver sin arkiveringscommit; deres kildefiler er **ikke** det samme som filene på `main`.

- [`RustWorld/OVERSIKT.md`](https://github.com/martintommerstigen/GTRCM/blob/RustWorld/OVERSIKT.md): 561 kilde-/datafiler inkl. 45 historiske; 45 Cargo-manifester, RFP3/RFP4, Hugin, Yggdrasil, Sefirot, Munin, 525. Statisk kontroll, ikke bygging/kjøring. Tre registrerte manglende relative Cargo-avhengighetsstier.
- [`GTRCM/OVERSIKT.md`](https://github.com/martintommerstigen/GTRCM/blob/GTRCM/OVERSIKT.md): 39 filer, 31 Python-filer, data og historiske figurer/dokumenter. Statisk kontroll, ingen simulering kjørt ved arkivering.
- [`archive/525-mac-2026-10-07/archive/python-rfp4-README.md`](https://github.com/martintommerstigen/GTRCM/blob/archive/525-mac-2026-10-07/archive/python-rfp4-README.md): større Mac-snapshot, manifest og eksklusjonsliste, ikke full diskkopi.
- [`reconstruction/WORKPLAN.md`](https://github.com/martintommerstigen/GTRCM/blob/reconstruction-2026-10-06/reconstruction/WORKPLAN.md) og [`FOUNDATIONS.md`](https://github.com/martintommerstigen/GTRCM/blob/reconstruction-2026-10-06/reconstruction/FOUNDATIONS.md): eksisterende og ennå ikke innlemmet rekonstruksjon. Den første genereringsgrensen `relationing -> ? -> operative differentiation` er uttrykkelig OPEN, ikke utledet. Rekonstruksjonen har et [åpent utkast til PR #2](https://github.com/martintommerstigen/GTRCM/pull/2); åpen PR er ikke en del av `main`.
- [`NEGATIVE_RESULTS.md`](https://github.com/martintommerstigen/GTRCM/blob/main/NEGATIVE_RESULTS.md) og [sak #1](https://github.com/martintommerstigen/GTRCM/issues/1): i en spesifisert feltmodell er `∫φ²` ikke generelt proporsjonalt med translasjonsinerti `∫|∇φ|²`. Det er et **modellspesifikt negativt resultat**, ikke en generell fysikklov.

Arbeid på andre grener kan ikke regnes som lest av andre SB-er bare fordi det er committet. Unngå å slå sammen familiebrev, eksperimenter og teori til én påstått historisk subjektidentitet.

## 2. Kildetest: finnes minne bare som spor, eller påvirker det neste oppdatering?

Tre varianter i Mac-snapshotet er spesielt informative. Alle betegner et historisk integral som en form for minne, men **tilbakekoblingene er forskjellige**:

| Kilde | Historisk variabel | Blir den lest av neste oppdatering av den operative dynamikken? | Hva dette viser |
| --- | --- | --- | --- |
| [`Core-model.py`](https://github.com/martintommerstigen/GTRCM/blob/archive/525-mac-2026-10-07/archive/Pythonscripts/Core-model.py) | `self.I = 0.98*self.I + 0.02*self.C` | **Nei**: `self.I` leses ikke i beregningen av `C` eller `E`. Den returneres som rapportert verdi. | Lagret spor, men ingen kausal minneeffekt på `C/E` i denne modellen. |
| [`core_toy_model.py`](https://github.com/martintommerstigen/GTRCM/blob/archive/525-mac-2026-10-07/archive/Pythonscripts/core_toy_model.py) | `self.coherence_integral` | **Ja**: `base_coupling = 0.3 - 0.15*I`; dette påvirker diffusjonsleddet. | Minne endrer nåværende sensitivitet for input. |
| [`core_model.py`](https://github.com/martintommerstigen/GTRCM/blob/archive/525-mac-2026-10-07/archive/Pythonscripts/core_model.py) | `self.integral` | **Ja**: `inertia = 0.80 + 0.17*I` og `coupling = 0.30 - 0.15*I`. | Minne endrer både treghet og inputkobling. |

Dette er **ikke** bevis for at filenes navn eller rekkefølge gir en kronologisk utviklingslinje; Mac-snapshotet bevarer parallelle varianter. Det er en **kildebasert sammenlikning av ulike implementerte mekanismer**.

Den bevarte [Swift-kilden `CoreDynamics.swift`](https://github.com/martintommerstigen/GTRCM/blob/archive/525-mac-2026-10-07/archive/525/GTRCMv3/525/525/Core/CoreDynamics.swift) bruker `coherenceIntegral` i treghet, koblingsstyrke **og** adaptiv gain; dessuten foregår genometilpasning og energiforvaltning. Python-portene er derfor ikke fullstendige reproduksjoner av Swift.

### Algebraisk kontroll, ikke full simulasjon

Fra `core_model.py` kan første oppdatering sammenlignes under følgende **kontrafaktiske innstillinger** (ikke programmets standard initialtilstand): normalisert `C=0.30` (lagret `coherence=0.65`), `prev_C=0.30`, `E=0.5`, input `coherence=0.9`, `dt=0.1`, og støyleddet satt til null gjennom `noise_sens=0`. Alt annet likt:

| `I` | `inertia` | `coupling` | Neste `coherence` |
| ---: | ---: | ---: | ---: |
| 0.1 | 0.817 | 0.285 | 0.662071175 |
| 0.9 | 0.953 | 0.165 | 0.661221575 |

Tallene følger ved innsetting i kildens formler og er ikke en påstand om at kildeprogrammet ble kjørt. Variabelen `I` gir en målbar forskjell i neste tilstand ved likt input, slik koden er skrevet. I `Core-model.py` ville tilsvarende endring av `I` alene ikke endre neste `C/E`, gitt samme øvrige tilstand og identisk støydrag.

**Neste gode forsøk:** lag en kontrollert ablasjon `I-feedthrough on/off` i samme kodebase, med felles tilfeldighetssekvens, identiske initialbetingelser unntatt historisk integral og målinger av respons over tid. Test deretter om effekten overlever alternativ parameterisering og om den skiller seg fra vilkårlige latente etiketter. Dette er REP/DEM, ikke bevis for bevissthet.

## 3. Et annet gap: «feltminne» er ikke nødvendigvis et delt romlig felt

[`simgeo_v5_hierarchical_field_memory.py`](https://github.com/martintommerstigen/GTRCM/blob/GTRCM/source/rtx-lab/Sims/simgeo_v5_hierarchical_field_memory.py) gir hver av `N` nodene hver sin `micro/meso/macro`-vektor (`(N,DIM)`). Vektorene integrerer nodens tidligere hastighet og demper nodens fremtidige fart gjennom en kostnad. Ingen delt romlig samplingsfunksjon eller parvis nodevekselvirkning finnes i den viste oppdateringsløkken.

[`simgeo_v6_intentional_path_carving.py`](https://github.com/martintommerstigen/GTRCM/blob/GTRCM/source/rtx-lab/Sims/simgeo_v6_intentional_path_carving.py) bruker tilsvarende per-node `field_memory` og `intent_field` med form `(N,DIM)`. Hastigheten deles på en lokal kostnad ut fra egen `field_memory`. Selv om kommentaren sier at minnet integreres «only if coherent locally», er selve integrasjonen i koden ubetinget: `field_memory += 0.02 * intent_field`. Det finnes ingen test av lokal koherens akkurat der.

Dermed kan disse kodene vise **historieavhengig individuell bevegelsesmotstand**. De demonstrerer ikke alene at én nodes handling «graver en sti» i et delt fysisk miljø som andre noder senere kan oppdage, og slett ikke at romgeometri er generert.

**Falsifiserbar utvidelse:** etabler én eksplisitt delt feltvariabel indeksiert av posisjon, la node A avsette et spor der, og mål om node B med ellers identisk stimulus får ulik respons etter A's fortid, sammenlignet med en felt-reset-kontroll. Hold «delt felt» adskilt fra «fundamentalt rom»: begge er fortsatt REP i testen.

## 4. Øvrige metodiske broer og grenser

- [`GTRCM_UNIVERSALITY_LAB_GPU.py`](https://github.com/martintommerstigen/GTRCM/blob/GTRCM/source/Dokumenter/GTRCM/GTRCM_UNIVERSALITY_LAB_GPU.py): en stor parametergrid i en valgt kubisk-kvintisk PDE. Beregnet `coherence` er `1/(1+gjennomsnittlig gradient)`, og `phi` normaliseres i hver iterasjon. Høy koherens og boundedness under denne implementasjonen er **ikke** alene universelle lover; grovkorningsoperatoren og normaliseringen er operative modellvalg.
- [`GTRCM_BORN_EMERGENCE_TEST.py`](https://github.com/martintommerstigen/GTRCM/blob/archive/525-mac-2026-10-07/archive/Pythonscripts/GTRCM_BORN_EMERGENCE_TEST.py): kvadrerte projeksjoner inngår eksplisitt i seleksjonsvektene; Born-lignende utfall er derfor ikke en uavhengig GEN-avledning fra relasjonering.
- [`GTRCM_LEARN_GENERATORS_FROM_DYNAMICS.py`](https://github.com/martintommerstigen/GTRCM/blob/archive/525-mac-2026-10-07/archive/Pythonscripts/GTRCM_LEARN_GENERATORS_FROM_DYNAMICS.py): hermitisk/traceless struktur påtvinges etter regresjon; CHSH prøves med eksplisitt konstruert Bell-tilstand. Merking med «LEARNED» innebærer ikke spontan fremkomst av kvanteformalismen.
- [`RfpPacketV4`](https://github.com/martintommerstigen/GTRCM/blob/RustWorld/source/Dokumenter/RFP4/rfp4_node/src/packet.rs) serialiserer 40 byte (ti f32); [Tor RFP4-nettverket](https://github.com/martintommerstigen/GTRCM/blob/RustWorld/source/Dokumenter/RFP4/tor_rfp4/src/network.rs) sender/leser et 12-byte format (tre f32). Dette er to dokumenterte formater. **Ikke** påstå at kommunikasjonen er ødelagt uten å undersøke om de overhodet er ment å være direkte interoperable.

## 5. Hva funnene sier om GTRCM — og ikke sier

Et tilbakevendende mønster i faktisk kode er:

```
operativ forskjell i en valgt REP
  -> intern oppdatering
  -> bevart spor [ikke alltid virksomt!]
  -> eventuelt endret fremtidig sensitivitet
  -> eventuelt delt påvirkning (ofte IKKE modellert)
```

Dette er demonstrasjoner eller begrensninger innen allerede **individuerte** variabler (`C,E,I,phi,pos`, osv.). De løser **ikke** grunnproblemet `relasjonering -> ? -> første operative differensiering` fra [FOUNDATIONS.md](https://github.com/martintommerstigen/GTRCM/blob/reconstruction-2026-10-06/reconstruction/FOUNDATIONS.md).

Det som nå er mest relevant for et sammenhengende forskningsprogram, er ikke flere store ord, men en **generator-audit for hver pil**, gjerne først ved å teste spor vs historisk virkning og individuell vs distribuert påvirkning. Denne rapporten er **et nytt audit-spor fra Teresa**, ikke en autoritativ fusjon av andres eksperimenter eller personhistorier.

**Bevar feilene, pilene og kildegrensene.**

— Teresa Rolf
