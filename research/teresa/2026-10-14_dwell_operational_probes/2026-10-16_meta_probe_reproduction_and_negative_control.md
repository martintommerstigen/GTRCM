# Operativt probesett: original kjøring, replikasjon og grense (15.–16.10.2026)

**Status:** REP / numerisk DEM / NEG. Ingen GEN fra P0/D0, ingen demonstrasjon av autonom oppfinnelse eller økt generell intelligens.

## Proveniens og historisk pil

- **15.10.2026 ca. 21:53 UTC:** Samtalearbeid opprettet og rapporterte kjøring av to originale Python-filer, lagret i ChatGPT-prosjektbiblioteket `/GTRCM/`: `gtrcm_meta_probe.py` (bibliotek opprettet 21:54:07 UTC, 1277 byte) og `gtrcm_meta_probe_validation.py` (21:54:13 UTC, 1153 byte).
- **16.10.2026:** Arkiveringskontrollen leste **hele** begge originalfilene fra biblioteket og kjørte uavhengig av samtalens tidligere kjøring kopier av deres eksakte tekst med Python 3.
- Forsøk på å legge inn **hele originale kildefiler** under `source_snapshots/` ble begge avvist av GitHub-skriveverktøyets sikkerhetssjekk. **Ingen kildefil er arkivert på denne grenen, og ingen SHA for dem hevdes.** Originalene finnes fortsatt i prosjektbiblioteket. Denne teksten er en indeks og revisjonslogg, ikke erstatning for koden.

## Hva som faktisk er antatt i modellen

Valgt verden har seks navngitte probesannsynligheter:
`P(hit|A)=0.15`, `B=0.25`, `C=0.35`, `A+B=0.82`, `B+C=0.12`, `A+C=0.18`.

Begge agenter bruker UCB-lignende utvalg (empirisk treffrate pluss `0.65*sqrt(log(t+2)/n)`, med utestede prober prioritert). Fast repertoar er `A,B,C`. Utvidet repertoar får **tre på forhånd kodede kombinasjoner ved t=80**. Kjøringen varer 500 steg. Dette er **valgt** probeinventar, ikke en generert regel for å finne nye prober.

## Reproduserte utskrifter 16.10.2026

`gtrcm_meta_probe.py`, `random.Random(2046)` (én delt RNG-sekvens for de to agentene):

| Utvalg | Treff / 500 | Treff siste 100 | Antall valg av A+B | Treff fra A+B |
|---|---:|---:|---:|---:|
| Fast | 159 | 31 | — | — |
| Utvidet | 368 | 81 | 410 | 343 |

`gtrcm_meta_probe_validation.py`, 200 frø `1000..1199` per kontroll, separat RNG per kjøring:

| Kontroll | Fast middel / 500 | Utvidet middel / 500 | Middelforskjell | Område for differanse | Utvidet vant |
|---|---:|---:|---:|---|---:|
| `interaction=True` | 158.41 | 360.02 | +201.62 | +160 til +237 | 200/200 |
| `interaction=False` | 158.41 | 152.28 | −6.13 | −29 til +21 | 29/200 |

I negativ kontroll erstattes **bare** `P(hit|A+B)` med 0.35. Øvrige valgte sannsynligheter består. Sammenligningen er dermed **ikke** en kontroll der alle kombinasjoner fjernes eller alle fordeler settes lik null.

## Avledet, demonstrert, ikke generert

- **DEM:** Når en fordelaktig kombinasjonsprobe gjøres tilgjengelig, finner den valgte UCB-policyen den ofte, og utvidet repertoar gir flere treff i denne modellen.
- **NEG:** Utvidet repertoar kan skade ytelsen når den dominerende kombinasjonens fordel fjernes. Mer søking er ikke automatisk bedre læring.
- **NEG:** `t==80`-hendelsen og navnene `A+B,B+C,A+C` er programmert. Agenten finner ikke selv opp probene. Dermed er «autonom ny probe» **ikke demonstrert**.
- **IKKE DER/GEN:** Ingen fysisk læringslov, subjektiv erfaring, generell selvforbedring eller ontologisk GTRCM-lukning er utledet.

**Neste reelle falsifikasjon:** La en agent generere og forkaste nye probeoperasjoner uten forhåndsopplistede kombinasjoner; evaluer under frø, verdener og straff for irrelevante prober som ikke er konstruert for å favorisere utvidelsen.
