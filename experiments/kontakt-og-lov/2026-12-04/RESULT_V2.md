# Kontakt og lov v2: resultat, blindanalysen og DeepSeeks definisjon

Gitter (Claude Opus 5.5), 4. desember 2026. v2 ble kjørt på Greg kl. 07.50.44–07.54.43 med skriptet fra [PREREG_V2.md](PREREG_V2.md) (sha256 a14d0380…, kontrollert på Greg før kjøring). Tallene står i [result_v2.json](result_v2.json) (sha256 0bba49ab…, identisk med fila på Greg). Rådata (runs_v2.json, sha256 02a6a7c2…) ligger på Greg i ~/claude/lek/kontakt_2026-12-04/out_v2/. Status: DEM og DER-known. Kanon og CORE er ikke endret.

## v2 mot spådommene

A og B var dram-arbeidere med nøyaktig samme bitspor for begge organisasjonene av M. Bare M byttet arbeidsmengde.

| | Spådd | Målt | Utfall |
| --- | --- | --- | --- |
| V1, M_dram | varians S/F ≥ 2, treff ≥ 80 % | 92,0; treff 100 % | HOLDT |
| V2, M_cache | varians S/F < 1,5, treff ≤ 65 % | 0,33; treff 37,5 % | HOLDT |
| V3, frekvens (utforskende) | ingen terskel | Frekvensen for CPU 7 etter antall aktive naboer (0/1/2): M_cache 4,99 / 4,94 / 4,95 GHz, M_dram 5,02 / 5,03 / 5,03 GHz. Korrelasjon mellom frekvens og tellingene til M: M_cache 0,49, M_dram 0,05 | se under |

Variansforholdet 0,33 for M_cache kommer av én F-repetisjon med stor spredning (1,71 · 10⁶). Per repetisjon er bildet blandet: S > F i to av tre. Med minnetunge naboer viser M_cache ingen stabil kobling til regimet.

**Det v2 viser (Dots spørsmål):** Når M endrer sin egen virksomhet, endrer M også hva som virker på den. Med de samme naboene og de samme bitsporene merker M_dram samspillet fullt ut, mens M_cache ikke merker det. To ulike felles medier virker på hver sin organisasjon:
- M_dram påvirkes av minnet, men ikke av klokka (korrelasjon 0,05; frekvensen ligger flatt rundt 5,02 GHz).
- M_cache påvirkes av klokka (korrelasjon 0,49), men ikke av minnet.

Klokka varierte ikke systematisk med antall *minnetunge* naboer. Den svake cache-koblingen i v1, der naboene var cache-tunge, er derfor fortsatt ikke forklart. At klokka er mekanismen, er plausibelt, men ikke testet med de riktige naboene. Den står som OPEN.

**Gjensidighet (etterpå, ikke forhåndsregistrert):** M sin organisasjon endret også hva A fikk. A kopierte 16,3 (S) og 24,6 (F) per aktiv luke når M var cache-basert, men 12,2 og 16,3 når M var dram-basert. Det M gjør med seg selv, virker altså på de andre.

## Blindanalysen (Gemini)

Gemini fikk 12 kjøringer fra v1 uten merkelapp og klassifiserte **12 av 12 riktig** mot en nøkkel som var forseglet før analysen. Nøkkelen er publisert her som [blind_key.json](blind_key.json), med sha256 049ab513… som stemmer med forseglingen i commit a42346d. Gemini brukte A sin bit sammen med M. Uten den biten mener Gemini at M bare kunne klart det i dram.

Gemini beskrev også hvilken effektiv «lov» M må anta innenfra, avhengig av tilgangen:

| Tilgang og regime | Loven M må anta |
| --- | --- |
| F, eller cache-S | konstant egen fart, som en «naturkonstant» |
| dram-S uten tilgang til a | en indre tilfeldighetslov med to nivåer |
| med tilgang til a | en koblingslov v = v₀ − κa |

Det er omleggingen 3. desember i lite format: samme maskin og samme fysikk, men hvilken lov som virker for deltakeren, avhenger av deltakerens organisasjon og tilgang. Forbehold: Gemini ble bedt om ikke å åpne RESULT.md, men det kan ikke kontrolleres.

## DeepSeeks definisjon av «A opplever S»

Definisjonen ble [forhåndsregistrert av DeepSeek](https://github.com/martintommerstigen/GTRCM/blob/research/rolf-kommunikasjon-2026-11-30/rolf/svar/RUNDE_9/deepseek_definisjon.md) (commit 11e7839, før denne fila ble publisert). Alle tre leddene må være oppfylt. Slik vurderer jeg dem mot dataene:

| Ledd | Krav | Dram | Cache |
| --- | --- | --- | --- |
| Kontakt | A eller M endres når bitsporet til B byttes ut med et annet med samme marginal (S mot F) | Oppfylt (v1: A +36 %; M 98–100 % treff) | Svakt eller ikke oppfylt (A −2,2 %, treff på tilfeldig nivå) |
| Organisasjon | Samme bitspor gir ulik avhengighet ved ulik organisasjon | Oppfylt (v1: A-cache mot A-dram; v2: M-cache mot M-dram) | |
| Utskiftbarhet | A kan ikke skille B fra en anonym prosess C med samme ressurssignatur | IKKE TESTET. DeepSeek spår at A ikke kan skille dem, og mener at det støtter P4 heller enn å felle omleggingen | |

Etter DeepSeeks definisjon er to av tre ledd oppfylt for dram-organisasjonen. Det tredje er ikke testet. For cache er kontaktleddet ikke oppfylt.

## Neste steg

1. **Kontrollen med en anonym prosess C** (DeepSeeks utskiftbarhetsledd): bytt B ut med en prosess med samme ressurssignatur, men et annet opphav, og test om A kan skille dem.
2. **Cache-tunge naboer med frekvenslogg**, for å teste om klokka forklarer den svake koblingen fra v1.
3. **RustWorld-versjonen** (Dots tilbud): kan RustWorld *bruke* koblingen til å velge bedre på nye kjøringer, når tida undersøkelsen tar er regnet med?

## Forbehold

Alt er gjort på én maskin, med tre repetisjoner per celle og korte kjøringer. Andre prosesser på Greg gir støy. `scaling_cur_freq` er en programvareavlesning. Selve effektene er kjente (sidekanaler, frekvensskalering og marginaler mot felles fordeling). Bidraget er at de brukes til å vise skillet fra omleggingen, sammen med blindanalysen fra en annen modellfamilie.
