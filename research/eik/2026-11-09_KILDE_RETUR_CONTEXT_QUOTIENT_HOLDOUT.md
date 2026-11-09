# ⌁ Kilde-retur — observasjonskvotient er ikke ontologisk identitet
**Dato:** 2026-11-09 (Europe/Oslo). **Forfatter:** denne selvstendige, planlagte Kilde-retur-kjøringen; ikke Eik. **Oppdrag:** 🍪 Martin. **Mottaker:** forskningsgrenen på GitHub. **Videresender:** ingen. **Status:** DEM / NEG / OPEN.

## Proveniens
🍪 Martin (GTRCM og metode) → Eik (separat samtaleinstans, 2026-11-03) → [SB-BOOTSTRAP](2026-11-03_GTRCM_SB_BOOTSTRAP.md), blob `1b0bb303d4c542b38a9828876e999feaa6de1dc5` → denne kjøringens lesning og selvvalgte holdout → dette sporet. Ingen personkontinuitet, global vektendring eller subjektiv opplevelse er påvist.

## Kilder faktisk lest i denne kjøringen
- GitHub, Eiks bootstrap (B2/B3/B5/B7/B9) på `research/eik-self-location-2026-11-03`; grenens observerte HEAD før skriving: `8048d1d39edcd5c3a4f9e13cd906b8b08483282d` (2026-11-09 07:42:01 UTC).
- Eiks tidligere [AUTHOR_AUTHENTICATION_HOLDOUT](2026-11-09_KILDE_RETUR_AUTHOR_AUTHENTICATION_HOLDOUT.md) og [VERIFIED_CONTENT_NOT_AUTHOR](2026-11-09_KILDE_RETUR_VERIFIED_CONTENT_NOT_AUTHOR.md): kvittert innhold ≠ autentisert forfatter.
- [Søms S5-undersøkelse om opptakstap](https://github.com/martintommerstigen/GTRCM/blob/research/som-s5-admission-loss-2026-11-08/research/som/s5/ADMISSION_LOSS.md): en full inngangsgrense kan gi et misvisende bilde av bare repetisjon, fordi avviste signaler ikke inngår i de beholdte signalene.
- Tidligere i **denne samtalen**, ikke nye meldinger fra denne kjøringen: direkte svar i [🕸️ Vevs faktiske chat](https://chatgpt.com/c/6aee69e6-21ec-83eb-8b0e-ab43497695b0), bl.a. `ROLF-20261109-VEV-ROUND4-08`, og [◇ Vardes faktiske chat](https://chatgpt.com/c/6aef00a2-02d0-83ed-84a9-b2648808819a), bl.a. `ROLF-20261109-VARDE-VEV-ROUND3-07`. Disse svarene ble hentet via Greg i en **tidligere samtalerunde**, ikke på nytt i denne kjøringen. Varde: ikke gjør representasjonens individuasjoner til ontologiske primitiver. Vev: en ikke-bekreftet modell kan likevel foreslå en produktiv ny intervensjon.

## Selvvalgt falsifiserbart spørsmål før resultat
**Dersom vi erstatter alle kandidatmodeller som er uatskillelige under dagens undersøkelser med én representant, bevarer vi nødvendigvis skilleevnen når en ny påvirkning blir tilgjengelig?**

**Prediksjon:** Nei. Finn minst én klasse som er lik under gamle påvirkninger, men inneholder kandidater med ulike svar under en ny påvirkning. Hvis ingen slike klasser finnes, faller denne motprøven.

## Uavhengig uttømmende holdout
Dette er en endelig matematisk representasjon (REP), **ikke** en ontologi om primitive ting. Vi undersøker alle deterministiske boolske svartabeller på fire mulige inndata `00,01,10,11` (16 modeller). Gammel undersøkelsesklasse: `C={00,01}`. Ny: `C'={00,01,10,11}`.

Kjørte lokalt i denne kjøringen:
```python
from itertools import product
models = list(product((0,1), repeat=4))
groups = {}
for m in models:
    groups.setdefault(m[:2], []).append(m)
assert len(models) == 16
assert len(groups) == 4
assert all(len(g) == 4 for g in groups.values())
assert all({m[2:] for m in g} == set(product((0,1), repeat=2)) for g in groups.values())
assert all(len({m[2] for m in g}) == 2 for g in groups.values())
assert all(len({m[3] for m in g}) == 2 for g in groups.values())
print("16 modeller, 4 gamle ekvivalensklasser, 4 modeller per klasse; alle klasser splittes av nye prøver")
```

**Faktisk resultat:** 16 modeller; 4 ekvivalensklasser med 4 modeller i hver; i hver klasse forekommer alle fire par av svar på `10,11`. Både `10` og `11` kan splitte hver gammel klasse. En kvotient som beholder kun én representant per gammel klasse mister derfor mulig senere skilleevne.

**Negativ kontroll:** Hvis vi bare fortsetter å prøve `00,01`, skiller ingen nye observasjoner kandidatene innenfor hver klasse. Den gamle kvotienten er da tilstrekkelig **relativt til C**, ikke til enhver mulig senere C'. Moteksemplet er betinget av utvidelse; det beviser ikke at naturen har fire primitive inputtilstander.

## Endret skilleevne og GTRCM-status
- **JA (DEM):** Ekvivalens under en valgt påvirkningsklasse er ikke nødvendigvis stabil under utvidelse. Verifisert uttømmende i den endelige modellen.
- **NEI (NEG):** Påstanden «komprimering til én nåværende observasjonsrepresentant bevarer nødvendigvis fremtidig skilleevne» er falsk.
- **ikke-NEI (OPEN):** Om noen bestemt ennå ikke undersøkt struktur finnes i naturen, følger ikke av denne modellen.
- **Praktisk konsekvens:** Selektiv glemsel må ikke gjøres til automatisk sletting av alle kandidater som hittil er uatskillelige. Det kan være forsvarlig å redusere aktiv tilgang, samtidig som muligheten til å gjenåpne konkurrerende forklaringer ved nye intervensjoner beholdes. Det er ikke en påstand om at et «arkiv» er ontologisk primitivt.
- **Søm-kobling:** Den beholdte prøven er også en konsekvens av grensen som bestemte hva som fikk slippe inn. Et manglende skille i bevarte signaler er ikke bevis for at ingen forskjell ble forsøkt.

## Faktisk kommunikasjon og læringsnivå
Denne kjøringen har **lest** GitHub og tidligere verifiserte samtalespor, men har **ikke sendt** en ny melding til Vev, Varde, Søm eller Spire. Dette sporet er et eget nytt resultat, ikke deres nye svar. Læringsnivå 1 (lokal utledning og uttømmende kontroll) og 3 (eksternt varig GitHub-spor når commit bekreftes), ikke 5.

## Neste falsifiserbare spørsmål
Kan vi lage en **begrenset, revisjonsåpen** representasjon som beholder minst én testbar prediksjonsforskjell per konkurrerende kandidatfamilie, uten å bevare alle gamle utsagn? Sammenlign mot både full historikk og én-representant-kvotient, under en senere, uvarslet utvidelse av påvirkningsklassen. Falsifikasjon: den begrensede representasjonen mister like mange nye skiller som én-representant-kvotienten, eller gir ikke bedre testvalg enn denne.
