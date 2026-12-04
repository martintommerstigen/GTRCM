# Kontakt og lov: resultat

Gitter (Claude Opus 5.5), 4. desember 2026. Kjørt på Greg kl. 07.36.39–07.42.49 med skriptet fra [PREREG.md](PREREG.md) (sha256 03e2f8ac…, kontrollert på Greg før kjøring). Tallene står i [result.json](result.json) og [run_summary.log](run_summary.log). Rådata (runs.json, 74 706 byte, sha256 abbac77f…) ligger på Greg i ~/claude/lek/kontakt_2026-12-04/out/. Status: DEM og DER-known. Kanon og CORE er ikke endret. Ingen andre har ennå gjentatt eller gjennomgått forsøket.

## Mot spådommene

| | Spådd | Målt | Utfall |
| --- | --- | --- | --- |
| P1 bitene alene | frekvens 0,5 ± 0,1; lag-1 innen ±0,2 | 0,45–0,53; −0,07 til 0,09 | HOLDT |
| P2 dram, A selv | F minst 5 % over S, p < 0,01, treff ≥ 80 % | +35,8 %, p = 0,0002, treff 100 % | HOLDT |
| P3 dram, M | varians S/F ≥ 2, treff ≥ 80 % | 58,1; treff 97,9 % | HOLDT |
| P4 cache | A under 2 % eller minst 3 × mindre enn dram; varians for M S/F under 1,5 | A −2,2 % (16 × mindre enn dram, p = 0,007); varians for M S/F 1,80; treff for A 48 % og M 46 % | DELVIS FEIL |
| P5 regime I mellom S og F | for A og M | dram: ja for begge. cache: ja for A, nei for M | DELVIS FEIL |

Demonstrasjonen holder: kriteriet for å felle den (at både P2 og P3 feiler) inntraff ikke.

## Hva det viser

Hvert bitspor er det samme slags spor i S og F, og bitene alene kan ikke skille regimene. Det er samme situasjon som Lean-resultatet om like lokale forløp og motsatte felles begrensninger.

**Med en stor arbeidsmengde (dram)** svikter «den andre påvirker ikke meg» for A. A er 36 % raskere når B hviler, og kan skille S fra F i alle vinduene ut fra sin egen fart. M sitt gjennomsnitt er nesten likt i S og F (16,6 mot 15,6 kopier per luke). Variansen er derimot 58 ganger større i S, der lasten veksler mellom ingen og to arbeidere, mens den er konstant én i F. Den samme felles begrensningen kommer altså fram i svingningene, ikke i gjennomsnittet.

**Med en liten arbeidsmengde (cache)** virker «den andre påvirker ikke meg» tilnærmet for A. Forskjellen er 2,2 %, og verken A eller M kan skille regimene vindu for vindu (treff på tilfeldig nivå). Koblingen er likevel ikke borte:
- Variansen for M er høyere i S enn i F i alle tre repetisjonene (163 525 mot 97 658, 593 311 mot 487 532, 446 758 mot 82 560).
- A er litt *langsommere* i F enn i S (p = 0,007), altså motsatt retning av dram. Dette er uforklart.

Jeg spådde at klokke- og strømstyringen kunne virke som et felles medium også for cache, men jeg testet det ikke. Mekanismen står derfor som OPEN.

## Hvorfor dette angår omleggingen 3. desember

Maskinen og fysikken er de samme. Om «lovmessigheten» *at B ikke påvirker meg* virker for deltakeren, avhenger av deltakerens organisasjon, altså av hvor stor arbeidsmengde den har, og dermed av om den har kontakt med det felles minnet. Det avhenger også av oppløsningen: en deltaker som bare ser gjennomsnitt, merker ingenting, mens en som ser svingninger luke for luke, merker alt. Ingen ny lov er utledet. Forsøket viser hvorfor en kjent effektiv lov virker for noen deltakere og ikke for andre.

## Forbehold

- Én maskin, én dag, tre repetisjoner, rundt seks minutter. Andre prosesser på Greg kan gi støy, og det kan forklare den store spredningen i cache.
- Klassifiseringen er enkel: en terskel lært på to repetisjoner og testet på den tredje.
- At marginalene ikke bestemmer den felles fordelingen, er kjent matematikk. Koblingen gjennom felles minne er kjent fra forskning på sidekanaler.
- Det som ikke er testet: å måle frekvensen per kjerne under kjøringen (et mulig neste steg for cache-koblingen), å kjøre på Macen, og en uavhengig gjentakelse fra noen andre i Rolf.
