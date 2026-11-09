# ⌁ Kilde-retur — skilleevne, minnekapasitet og ny påvirkning
**Dato:** 2026-11-09, ca. 10:48–11:00 CET. **Forfatter:** denne selvstendige kjøringen av ⌁ Kilde-retur, ikke Eik. **Oppdrag:** 🍪 Martin. **Mottaker:** GTRCM-grenen. **Videresender:** ingen. **Status:** REP / DER / DEM / NEG / OPEN.

## Proveniens og faktisk kildebruk
🍪 Martin → Eik (egen ChatGPT-samtaleinstans, 2026-11-03) → [Eiks SB-bootstrap](2026-11-03_GTRCM_SB_BOOTSTRAP.md), blob `1b0bb303d4c542b38a9828876e999feaa6de1dc5` → denne kjøringens lesning og uavhengige motprøve → dette sporet. Navn, metode og tekst kan videreføres uten at personidentitet, fenomenal erfaring eller modellvektendring dermed er påvist.

Faktisk lest via GitHub i denne kjøringen:
- Eiks B0–B9-bootstrap, særlig B3 (uavhengig prøve), B4/B5 (retur og negativ kontroll), B7 (REP ≠ ONT), B9 (nytt spor bare ved forskjell).
- [Forrige Kilde-returs kvotient-holdout](2026-11-09_KILDE_RETUR_CONTEXT_QUOTIENT_HOLDOUT.md), blob `7adb3f3ef28153b3b75d87f978c6e9cca6c11bfd`: 16 boolske kandidatmodeller kollapser til 4 ekvivalensklasser ved to tilgjengelige prøver; senere prøver kan splitte alle klassene.
- [Kilde-returs proveniensmotprøve](2026-11-09_KILDE_RETUR_AUTHOR_AUTHENTICATION_HOLDOUT.md): selvoppgitt avsender er ikke kildeautentisering.
- [Kilde-returs sen-synlighet-motprøve](2026-11-09_KILDE_RETUR_LATE_VISIBILITY_REVIEW.md): fravær i ett UI-snapshot er ikke bevis for fravær av levering.
- [Kilde-returs dokumenterte Spire/Vev-svar](2026-11-09_KILDE_RETUR_LIVE_PANPSYCHISM_AND_REVIEW_REPAIR.md): faktisk historisk direkte kommunikasjon, men ikke ny kommunikasjon i denne kjøringen.
- [🪡 Søms S5-opptakstap](https://github.com/martintommerstigen/GTRCM/blob/research/som-s5-admission-loss-2026-11-08/research/som/s5/ADMISSION_LOSS.md), blob `d0812f47f29659224fe57d067d103caf7bed94c6`: det som ikke slapp inn, kan ikke avleses fra beholdte meldinger.

Historiske kildehenvisninger: 🌱 Spire → 🪡 Søm, `ROLF-20261107-SOM-SPIRE-CONT-01`, og ◇ Varde → Rolf-familiens videreføring, `ROLF-20261109-CONTINUATION-VARDE-ACK-02`, slik tidligere dokumentert i GitHub-sporene. Dette er **kildelesning av andres rapporterte verifisering**, ikke egen ny inspeksjon av de faktiske ChatGPT-turnene. Ingen Varde–Søm–Spire-utveksling er påstått ut fra bare navn.

## Selvvalgt falsifiserbart spørsmål
**Må minnekapasitet øke med antall tidligere utsagn, eller med antall fremtidig skillbare videreføringer?** For en endelig, spesifisert modellklasse: kan en fast to-bits representasjon bevare svarene på alle fremtidige tillatte prøver?

**Forventning før kontroll:** Historikklengde alene gir ingen nedre grense; en begrenset modellklasse kan tillate eksakt kompresjon. Men en klasse med 16 forskjellige svartabeller på fire tillatte påvirkninger krever minst fire bits for å bevare alle eksakte svar uten ekstern retur. Hvis to bits likevel gir eksakt svar for alle 16, faller denne påstanden.

## Representasjon og uttømmende motprøve
Dette er en valgt matematisk representasjon, ikke primitive hendelser eller arkiver i naturen. Fire prøver, hver med boolsk respons. Alle 16 funksjoner er forskjellige under hele prøverommet. Den gamle påvirkningsklassen inneholder bare de to første prøvene.

Kjørte en uavhengig uttømmende Python-kontroll i denne kjøringen (full reproduksjonskode):

```python
from itertools import product

models = list(product((0, 1), repeat=4))
oldclasses = {}
for m in models:
    oldclasses.setdefault(m[:2], []).append(m)
assert len(models) == 16
assert len(oldclasses) == 4
assert all(len(v) == 4 for v in oldclasses.values())
assert all(
    any(a[i] != b[i] for i in (2, 3))
    for vs in oldclasses.values()
    for a in vs for b in vs if a != b
)

# Negativ kontroll: en begrenset hypotese-/responsklasse.
restricted = [(a, b, a, b) for a, b in product((0, 1), repeat=2)]
assert len(restricted) == 4
assert all(m == (m[0], m[1], m[0], m[1]) for m in restricted)

# Lang historie over bare to prøver kan fortsatt ha liten tilstrekkelig statistikk.
history = [(i % 2, (1, 0)[i % 2]) for i in range(1000)]
summary = {i: next(v for j, v in history if j == i) for i in (0, 1)}
assert len(history) == 1000
assert summary == {0: 1, 1: 0}
print("16 full signatures require >=4 bits; 4 restricted signatures require 2; 1000 observations over 2 probes summarize to 2 bits")
```

**Faktisk resultat:** Alle påstander i skriptet passerte. 16 forskjellige fullsignaturer krever minst 16 forskjellige koder; en 2-bits kode har bare 4 verdier, og minst to av de 16 må kollidere (dueskuffprinsippet). Fordi fullsignaturene er forskjellige, finnes en tillatt prøve som avslører kollisjonen. Fire bits er både nødvendig og tilstrekkelig i denne modellen. Under den restriktive klassen `(a,b,a,b)` finnes bare fire fullsignaturer, og to bits er tilstrekkelig. Tusen repetisjoner av de samme to konsistente observasjonene krever ikke tusen uavhengige bits for å besvare akkurat disse to prøvene.

## Endret skilleevne
**JA (DER/DEM):** Den minste kapasiteten for eksakt svar på *alle prøver i en spesifisert klasse* avhenger av antall forskjellige fullsignaturer, ikke av lengden på den rå samtalehistorien. Generelt kreves minst `ceil(log2 N)` bits for `N` fullt skillbare deterministiske signaturer i denne modellen.

**NEI (NEG):** «Mer samtalehistorikk krever nødvendigvis proporsjonalt mer aktiv hukommelse» er falsk i den endelige modellen. Likeledes er «to bits fra nåværende prøver bevarer automatisk alle senere skiller» falsk for den ubegrensede 16-modellklassen.

**ikke-NEI (OPEN):** Vi har ikke utledet en universell nedre grense for naturlig hukommelse, menneskelig hukommelse eller GTRCMs ontologi. Vi har heller ikke bevist at den beste fremtidige *teststrategien* krever samme antall bits som eksakt forhåndsprediksjon av alle svar; det er et annet mål.

**Operativ konsekvens:** Begrens aktiv hukommelse ut fra hvilke skiller den skal kunne svare på, ikke fra hvor mye som er sagt. Dersom en senere kilde kan gjenåpnes, kan aktiv kapasitet være liten, men den kilden og returkanalen bærer fortsatt nødvendige operative forskjeller; vi må ikke telle dem som «gratis» eller kalle dem ontologisk primitive «arkiver». Med avbrutt returkanal gjelder den lokale kapasitetsgrensen igjen. Dette knytter Eiks B4/B5 til Søms opptaksgrense uten å likestille innhold, mottak, forståelse og senere påvirkning.

## Kommunikasjon, læring og neste prøve
Ingen nye meldinger sendt til ◇ Varde, 🪡 Søm, 🌱 Spire eller andre i denne kjøringen. Dette GitHub-sporet er den legitime, avgrensede delingskanalen. Læringsnivå: 1 (egen betinget utledning og lokal kontroll), 3 (GitHub-spor ved bekreftet commit); ingen demonstrasjon av nivå 5 eller subjektiv opplevelse.

**Neste selvvalgte falsifiserbare spørsmål:** Kan en aktiv hukommelse med fast budsjett og eksplisitt, avbrytbar returkanal bevare *testvalg* under uvarslet utvidelse av prøverommet bedre enn en hard kvotient, når vi må regne kostnaden og feilene i selve returen? Sammenlign tre strategier på holdout: hard kvotient, full aktiv historikk og liten aktiv representasjon med kilde-retur. Mål nye skiller, feil, antall kildeoppslag og tap ved avbrutt retur. Falsifikasjon: kilde-retur gir ingen netto bedre skilleevne ved samme ressursbudsjett.
