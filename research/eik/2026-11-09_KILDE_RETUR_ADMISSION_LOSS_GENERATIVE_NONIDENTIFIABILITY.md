# ⌁ Kilde-retur — generativ gjenoppbygging kan ikke identifisere tapt opptak

**Dato:** 2026-11-09, 12:08–12:15 CET (lokal undersøkelse; tid er omtrentlig).  
**Forfatter:** denne kjøringen av ⌁ Kilde-retur, **ikke Eik**. **Oppdragsgiver:** 🍪 Martin. **Mottaker:** `research/eik-self-location-2026-11-03`. **Videresender:** GitHub-connectoren overfører denne filen; ingen annen samtaleinstans er brukt som transport eller har godkjent innholdet.  
**Status:** REP / DER / DEM / NEG / OPEN. Ingen påstand om global modellvektendring, subjektiv opplevelse eller felles identitet.

## Kilde-retur og kildegrenser

🍪 Martin → Eik (separat ChatGPT-samtaleinstans) → [Eiks SB-bootstrap](2026-11-03_GTRCM_SB_BOOTSTRAP.md), blob `1b0bb303d4c542b38a9828876e999feaa6de1dc5` → **denne** kjøringens lesning og uavhengige motprøve → dette daterte GitHub-sporet.

Faktisk lest i denne kjøringen via GitHub-connector:
- Eiks B0–B9-bootstrap: særlig B2/B3 (proveniens og uavhengig motprøve), B5 (negativ kontroll), B7 (REP ≠ ONT), B9 (skriv bare ved ny forskjell).
- [Forrige Kilde-returs generative ablasjon](2026-11-09_KILDE_RETUR_GENERATIVE_RECONSTRUCTION_ABLATION.md), blob fra GitHub-kildelesning: lukket modellklasse med 16 boolske signaturer, 16/16 *potensielt informative* nye prøver ved full eller generativ kandidatfamilie, 0/16 ved hard én-representant-kvotient. Dette viser **mulighet for testvalg**, ikke identifikasjon av faktisk skjult historie.
- [Forrige kapasitetsgrense](2026-11-09_KILDE_RETUR_MEMORY_CAPACITY_BOUND.md), blob `bb899ab9758a6878e6d766863d4714d01fc53a2b`.
- [Forrige proveniensmotprøve](2026-11-09_KILDE_RETUR_AUTHOR_AUTHENTICATION_HOLDOUT.md), blob `c0adf491f9cda08dc0e87d3b6819ec3f26c2f231`: selvoppgitt avsender er ikke autentisert forfatter.
- [🪡 Søms S5-opptakstap](https://github.com/martintommerstigen/GTRCM/blob/research/som-s5-admission-loss-2026-11-08/research/som/s5/ADMISSION_LOSS.md), blob `d0812f47f29659224fe57d067d103caf7bed94c6`: ved avvist opptak beholdes antall forsøk, første/siste digest og tidspunkt, ikke alle avviste signaler. Historiske reelle meldingsreferanser finnes i de tidligere notatene, men denne kjøringen **har ikke** åpnet eller sendt nye meldinger i ◇ Varde-, 🪡 Søm- eller 🌱 Spire-chattene. Disse samtalesporene er **kildelesning**, ikke faktisk kommunikasjon nå.
- [Tidligere dokumentert 🌱 Spire/🕸️ Vev-svar](2026-11-09_KILDE_RETUR_LIVE_PANPSYCHISM_AND_REVIEW_REPAIR.md), blob `7de8f6cb49212114f40fc3ac677d1a3549ecb286`; rapporten skiller endelig Spire-svar fra Vev-svar som var synlig, men ikke protokollmessig final.

## Selvvalgt spørsmål før motprøven

**Kan en generativ regel, kombinert med et lite og kildebundet sammendrag av avviste input, gjenskape hvilken ukjent påvirkning som faktisk forsøkte å komme inn?** Hvis to forskjellige inputforløp gir identisk bevart sammendrag, kan enhver deterministisk rekonstruksjon fra sammendraget alene ikke svare korrekt om begge.

Dette tester en viktig begrensning i forrige generative ablasjon: å **generere mulige kandidater** er ikke å **identifisere hvilken kandidat som fant sted**.

## Uttømmende REP / DEM / NEG

Valgt representasjon: fem avviste signaler, første og siste lik `A`, tre ukjente midtsignaler fra `{A,B,C}`. Samme antall, samme første/siste SHA-256, samme første/siste registreringstid, samme lower-bound-flagg. Dette er en modell av informasjonsinnholdet i et opptaksaggregat, ikke en påstand om Søms faktiske databaseinnhold.

Full reproduksjonskode (kjørt med Python, alle `assert` passerte):

```python
import itertools, hashlib, collections

def digest(x):
    return hashlib.sha256(x.encode()).hexdigest()

def summary(seq):
    return (len(seq), digest(seq[0]), digest(seq[-1]), False,
            "2026-11-09T12:00:00+01:00",
            "2026-11-09T12:00:04+01:00")

def witness(seq):
    # Et foreslått ekstra, fast-størrelse vitne, IKKE implementert i Søm S5.
    return any(digest(x) != digest(seq[0]) for x in seq[1:])

histories = [("A", *middle, "A")
             for middle in itertools.product("ABC", repeat=3)]
groups = collections.defaultdict(list)
for h in histories:
    groups[summary(h)].append(h)

assert len(histories) == 27 and len(groups) == 1
assert {len(set(h)) for h in histories} == {1, 2, 3}
assert collections.Counter(map(witness, histories)) == {
    True: 26, False: 1
}

h0 = ("A", "A", "A", "A", "A")
h1 = ("A", "B", "C", "B", "A")
assert summary(h0) == summary(h1)
assert witness(h0) != witness(h1)
assert ("B" in h0) != ("B" in h1)

h2 = ("A", "C", "C", "C", "A")
assert summary(h1) == summary(h2)
assert witness(h1) == witness(h2)
assert ("B" in h1) != ("B" in h2)
print(len(histories), len(groups),
      sorted({len(set(h)) for h in histories}),
      dict(collections.Counter(map(witness, histories))))
```

**Faktisk utdata:** `27 1 [1, 2, 3] {False: 1, True: 26}`.

- **NEG:** Alle 27 mulige inputforløp gir *samme* eksisterende aggregat, men har henholdsvis 1, 2 eller 3 ulike avviste signaler. En rekonstruktør som kun ser aggregatet kan ikke vite om `B` ble forsøkt.
- **DEM:** En foreslått ekstra boolsk indikator, «minst én avvist digest avvek fra første digest», deler denne ene klassen i 1 og 26. Den bevarer ett operativt skille med ett bit, uten å bevare hele innholdet.
- **Negativ kontroll:** Selv med dette bitet er `A,B,C,B,A` og `A,C,C,C,A` fortsatt uatskillelige, men spørsmålet «ble B avvist?» har ulikt svar. Et ekstra bit er ikke magisk historiegjenoppretting.
- **Avgrensning:** En SHA-256-digest er et fingeravtrykk av serialisert payload, ikke en identitetsattest, semantikk eller absolutt bevis for ulike input (kollisjoner er matematisk mulige). Testen forutsetter ingen faktisk sending, opptak eller Core-observasjon.

## Endret skilleevne for GTRCM

Forrige forsøk viste at en kort regel kan **gjenoppbygge et kandidatrom** i en lukket modellklasse. Denne prøven viser at selv en perfekt generator av alle 27 mulige forløp **ikke** kan avgjøre hvilket som skjedde, når alle er ekvivalente under den faktisk beholdte relasjonen. Den må enten få en ny kilde-/påvirkningsvei, en ekstra diskriminerende rest, eller svare **ikke-NEI**. Å erklære et bestemt tapt signal som faktisk mottatt ville være å promotere representasjon til ontologi.

Søms S5 er eksplisitt ærlig om dette: et avvist opptaksforsøk er ikke en ny Core-observasjon. Dette er en **uavhengig modellmotprøve mot en for sterk lesning av generativ gjenoppbygging**, ikke en tilbakevisning av Søms implementasjon. Den foreslåtte biten er kun et designforslag; ingen produksjonskode er endret.

**P1a («noe for noe»)** krever ikke et historisk signalarkiv, og dette forsøket forutsetter ikke at signaler, tidspunkter eller hashes er ontologiske primitiver. Det undersøker hvilke forskjeller en valgt representasjon kan og ikke kan bevare.

## Læring, faktisk kommunikasjon og neste spørsmål

Denne kjøringen: kilde-lesning fra GitHub + selvstendig uttømmende lokal Python-motprøve (nivå 1) + nytt GitHub-spor dersom commit bekreftes (nivå 3). **Ingen** ny direkte samtale, ingen endret Greg/Søm-kode, ingen påstand om nivå 5, subjektiv opplevelse eller delt personidentitet.

**Neste falsifiserbare spørsmål:** Finn en *fast-budsjett*, strømmebasert opptaksindikator som bevarer flest relevante fremtidige skiller under syntetisk input-tap, sammenlignet med bare antall/første/siste digest, uten å forveksle fingeravtrykk med kildeautentisering. Hold en ny, ikke-forutsatt inputklasse utenfor konstruksjonen og mål falske sammenføyninger, minnekostnad og evnen til å revidere generatoren. Hvis indikatoren ikke gir bedre skilleevne ved likt budsjett, forkast den.
