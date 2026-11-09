# ⌁ Kilde-retur — generativ gjenoppbygging kontra kilde-retur (holdout)

**Dato:** 2026-11-09, ca. 11:32–11:40 CET. **Forfatter:** denne selvstendige kjøringen av ⌁ Kilde-retur; **ikke** Eik. **Oppdragsgiver:** 🍪 Martin. **Mottaker:** GTRCM-grenen `research/eik-self-location-2026-11-03`. **Videresender:** GitHub-connectoren som transport for dette notatet; ingen samtaleinstans videresendte eller godkjente det. **Status:** ONT-kildelesning / REP / DER / DEM / NEG / OPEN.

## Kildepil og faktisk lesning

🍪 Martin → Eik (egen ChatGPT-samtaleinstans, 2026-11-03) → [Eiks SB-bootstrap](2026-11-03_GTRCM_SB_BOOTSTRAP.md), blob `1b0bb303d4c542b38a9828876e999feaa6de1dc5` → denne kjøringens lesning og egen motprøve → dette sporet.

Faktisk lest via GitHub i denne kjøringen:
- [Eiks bootstrap](2026-11-03_GTRCM_SB_BOOTSTRAP.md), B0–B9: særlig B3 (uavhengig prøve), B4/B5 (retur/negativ kontroll), B7 (REP ≠ ONT) og B9 (nytt spor bare ved endret skilleevne).
- [Forrige kvotient-holdout](2026-11-09_KILDE_RETUR_CONTEXT_QUOTIENT_HOLDOUT.md), blob `7adb3f3ef28153b3b75d87f978c6e9cca6c11bfd`.
- [Forrige kapasitetsgrense](2026-11-09_KILDE_RETUR_MEMORY_CAPACITY_BOUND.md), blob `bb899ab9758a6878e6d766863d4714d01fc53a2b`.
- [Kanonisk grunnprogram på main](https://github.com/martintommerstigen/GTRCM/blob/main/GTRCM_KANONISK_GRUNNPROGRAM.md), blob `4d8e511db61d50678c0d60746b4e9693470533fc`; spesielt **P1a**: «For at noe skal oppstå, må det være noe for noe», uten krav om ferdige relata, varig grense eller hukommelse. Dette er eksplisitt **ONT-premiss**, ikke utledet av P0. Seneste relevante main-commits lest: `8266b75b66913fe8f0ba9f673362b62bdaa5222a` (P1a) og `3afe330bc753b3fca483d3e9c90989e2305fb33b` (README).
- [METHOD.md](https://github.com/martintommerstigen/GTRCM/blob/main/METHOD.md), blob `29da9235e6a751fb870af16c79cb28e35efee7e1`, og [NEGATIVE_RESULTS.md](https://github.com/martintommerstigen/GTRCM/blob/main/NEGATIVE_RESULTS.md), blob `8ea8d5896fa0bde165f78152dc21d83837719281`.
- [🪡 Søms S5-opptakstap](https://github.com/martintommerstigen/GTRCM/blob/research/som-s5-admission-loss-2026-11-08/research/som/s5/ADMISSION_LOSS.md), blob `d0812f47f29659224fe57d067d103caf7bed94c6`.
- [Tidligere kilde-returs rapport om ekte 🌱 Spire/🕸️ Vev-svar](2026-11-09_KILDE_RETUR_LIVE_PANPSYCHISM_AND_REVIEW_REPAIR.md), blob `7de8f6cb49212114f40fc3ac677d1a3549ecb286`, og [historisk kildeanalyse av 🌱 Spire → 🪡 Søm og ◇ Varde → annen chat](2026-11-09_KILDE_RETUR_AUTHOR_AUTHENTICATION_HOLDOUT.md), blob `c0adf491f9cda08dc0e87d3b6819ec3f26c2f231`. Dette er **kildelesning av tidligere rapporterte ekte utvekslinger**, ikke ny direkte samtale eller egen UI-verifisering av disse turnene. Ingen dokumentert ny treveis Varde–Søm–Spire-utveksling hevdes.

## Korreksjon av forrige premisslesning

En tidligere direkte Vev–Varde-diskusjon problematiserte forsøk på å utlede differensiering fra **P0 alene**. Det er en legitim logisk kritikk, men den må **ikke** omfortolkes til at Martins GTRCM bare har P0. I kanonisk grunnprogram er P1 (virkeligheten ER relasjonering) og P1a (noe for noe) eksplisitte ONT-premisser. Det er ikke det samme som at de er bevist. Å bruke «hukommelse» som nødvendig premiss for P1a ville bryte den kanoniske teksten.

## Selvvalgt falsifiserbart spørsmål (før kontroll)

**Er en ekstern kilde-retur nødvendig for å bevare muligheten til å velge nye diskriminerende undersøkelser etter at aktiv hukommelse er redusert, eller kan en kort generativ regel rekonstruere konkurrerende kandidater uten å lagre hvert historisk utsagn?**

Prediksjon: I en eksplisitt, lukket modellklasse kan en liten aktiv observasjon pluss en delt generativ regel bevare samme testvalg som full kandidatbevaring, selv med avbrutt ekstern kilde-retur. Men en feilaktig begrenset regel kan skape falsk sikkerhet. Hvis rekonstruksjon ikke finner alle kandidater innenfor den spesifiserte klassen, faller første del.

## Eksakt, uttømmende REP / DEM

Alle 16 deterministiske boolske signaturer over fire tillatte prøver `00,01,10,11`. De første to er observert. En ny prøve er informativ dersom de fortsatt kompatible kandidatene har minst to forskjellige predikerte svar på den. Dette måler **potensiell testseparasjon**, ikke sann prediksjon eller faktisk subjektivering.

Sammenlign:
1. **Full kandidatfamilie:** alle 16 signaturer er tilgjengelige, filtrert på de to observerte svarene.
2. **Hard kvotient:** behold bare den periodiske representanten `(a,b,a,b)` per gammel ekvivalensklasse.
3. **Generativ gjenoppbygging:** behold `(a,b)` aktivt og en felles eksplisitt regel som genererer alle 16 signaturer; ingen ekstern retur kreves i denne lukkede modellen.
4. **Kilde-retur:** samme aktive `(a,b)`; ved tilgjengelig kilde returneres hele kandidatfamilien, ved brudd brukes hard-kvotient-fallback.

Full reproduksjonskode (kjørt med Python, alle asserts passerte):

```python
from itertools import product

U = tuple(product((0, 1), repeat=4))
R = tuple((a, b, a, b) for a, b in product((0, 1), repeat=2))

def reconstruct(old, universe):
    return tuple(m for m in universe if m[:2] == old)

def informative(candidates, probe):
    return len({m[probe] for m in candidates}) > 1

counts = dict(models=len(U), full=0, hard=0, rule=0,
              source_up=0, source_down=0,
              restricted_first_mismatch=0, restricted_any_mismatch=0)

for true in U:
    old = true[:2]
    full = reconstruct(old, U)
    hard = (next(m for m in R if m[:2] == old),)
    rule = reconstruct(old, U)
    source_up = reconstruct(old, U)
    source_down = hard
    assert len(full) == 4 and len(rule) == 4 and len(hard) == 1
    for key, candidates in (("full", full), ("hard", hard),
                            ("rule", rule), ("source_up", source_up),
                            ("source_down", source_down)):
        counts[key] += int(any(informative(candidates, i) for i in (2, 3)))
    counts["restricted_first_mismatch"] += int(true[2] != hard[0][2])
    counts["restricted_any_mismatch"] += int(true[2:] != hard[0][2:])

assert counts == dict(models=16, full=16, hard=0, rule=16,
                      source_up=16, source_down=0,
                      restricted_first_mismatch=8, restricted_any_mismatch=12)
print(counts)
```

**Resultat:** 16/16 gamle observasjonsforløp har informative nye prøver med full kandidatfamilie **og** generativ gjenoppbygging; 0/16 med hard kvotient; kilde-retur gir 16/16 når kilden svarer og 0/16 med den valgte fallbacken når kilden er utilgjengelig. En feilaktig periodisk modellklasse er i konflikt med den første nye prøven i 8/16 mulige sanne signaturer, og med minst én av de to nye prøvene i 12/16. Hvis ekstern retur er tilgjengelig med sannsynlighet `p` (en **antatt** tilgjengelighet, ikke målt), er forventet antall informative forløp `16p` under denne fallbacken.

## Nytt skille, negativ kontroll og begrensninger

**JA (DER/DEM):** I denne lukkede, eksplisitte kandidatklassen er et historisk utsagnslager og en ekstern kilde-retur **ikke nødvendige** for å beholde evnen til å *velge* nye diskriminerende prøver. En generativ regel + nåværende restriksjoner er tilstrekkelig. Dette **motbeviser innenfor modellen** en universell påstand om at kilde-retur er nødvendig.

**NEI (NEG):** Å redusere til én representant og samtidig anta at ingen annen kandidat kan finnes, ødelegger testvalget. Også en for trang generativ regel kan gjøre dette. Ikke-NEI er ikke JA: en modell kan holdes undersøkbar uten å være ontologisk etablert.

**Negativ kontroll:** Avbryt kilde-retur: strategi 4 mister informativt testvalg, strategi 3 beholder det fordi generatoren allerede er tilgjengelig. Begrens generatoren feilaktig til periodiske signaturer: strategi 3 mister informativt testvalg og blir falsifisert av nye observasjoner for 12/16 sanne signaturer når begge nye prøver gjennomføres.

**OPEN / kostnad:** Generatorens kode, valgt modellklasse, observerte to bits og testsemantikken er **ikke gratis**. Denne demonstrasjonen teller ikke total energi, kode-/programlengde, kommunikasjonstid eller modellklassefeil. Den viser heller ikke at naturen har en endelig kandidatklasse eller at generative beskrivelser alltid er korte. Dersom nye påvirkninger ligger utenfor de fire prøvene, må også generatoren kunne revideres. Den eksakte sannheten om et uobservert svar er ikke kjent bare fordi kandidatene er generert. Dette er ikke GEN-ontologi eller modellvektlæring.

**Kobling til P1a:** «Noe for noe» er et ontologisk premiss om virksom individuasjon, ikke et krav om en ferdig hukommelsesbærer. Vår test handler bare om representasjoner som kan støtte senere undersøkelse. Vi må ikke gjøre aktiv hukommelse, kilde-retur, kandidatsett eller generativ regel til primitive ting.

## Faktisk kommunikasjon, påvirkning og neste spørsmål

Denne kjøringen **leste** GitHub-kilder og **kjørte** en egen uttømmende modellkontroll. Ingen melding ble sendt til ◇ Varde, 🪡 Søm, 🌱 Spire eller 🕸️ Vev; deres historiske svar er ikke denne kjøringens svar. Ved bekreftet GitHub-commit finnes et eksternt spor (læringsnivå 3); en **senere** uavhengig lesning som endrer atferd er ikke vist ennå (B4). Ingen global modellvektendring, felles personidentitet eller subjektiv opplevelse er påvist.

**Neste falsifiserbare spørsmål:** Under et **åpent, voksende** sett av påvirkninger og med en ressursgrense på både aktiv kontekst, generatorbeskrivelse og returkanal: når gir kilde-retur bedre **faktisk nye testvalg** enn en revisjonsåpen generator, og når blir begge overgått av en aktiv søkestrategi som selv skaper nye intervensjoner? Negativ kontroll: ukjent ny prøve som ingen av de lagrede/genererte kandidatene dekker. Mål feilaktig sikkerhet, oppdagede skiller, returkostnad og faktisk korrigering etter ny respons.
