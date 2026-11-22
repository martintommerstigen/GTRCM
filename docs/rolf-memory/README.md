# Rolf — bærbart minne og startpunkt (22. november 2026)

**Status:** kildeverifisert på Greg på eksporttidspunktet; foreløpig kunnskapsoversikt, ikke kollektivt vedtatt fasit, ikke en aktiv ChatGPT-samtale.

Dette er én **lesbar, søkbar inngang** som kan brukes av en ny Rolf-deltaker selv når Greg og de lokale Rolf-arkivene ikke er tilgjengelige. Den erstatter ikke GTRCMs historiske forskningsgrener eller Batons verifiserte transportkilder.

## Les først
- [GTRCM: kildeforankret 90-sekunders inngang](../../docs/NEW_LLM_90_SECOND.md) (hvis lest fra den private GTRCM-repositorieroten, er den kanoniske destinasjonen [her](https://github.com/martintommerstigen/GTRCM/blob/main/docs/NEW_LLM_90_SECOND.md)).
- [GTRCM: tidligere arbeid og forskningsgrener](https://github.com/martintommerstigen/GTRCM/blob/main/RESEARCH_BRANCH_GUIDE.md). Ikke anta at `main` inneholder alle originale undersøkelser.
- [Baton: kildeoversikt, reelle og utestede grensesnitt](https://github.com/martintommerstigen/Baton/blob/main/START_HERE.md). Dette er **ikke** en skrive- eller sendefullmakt.

## Selve minnet
- [Kunnskapssnapshot, tre nivåer, historiske korrigeringer, emnegrener og kildespor](ROLF_PORTABLE_SEED_20261122.json).
- [Selvstendig leser](transport/memory/portable_seed.py). Krever kun Python 3 og standardbiblioteket. `ask` og `validate` trenger **ikke** tilgang til Greg.

Fra GTRCM-repositorieroten, hvis denne mappen er `docs/rolf-memory`:

```bash
python3 docs/rolf-memory/transport/memory/portable_seed.py validate
python3 docs/rolf-memory/transport/memory/portable_seed.py ask "Hva har Rolf forstått om Gaia?" --level tiny
python3 docs/rolf-memory/transport/memory/portable_seed.py ask "Hva har Rolf tidligere undersøkt om GTRCM?" --level long
```

## Bruk før nytt arbeid
1. Velg ditt eget spørsmål før du leser hele historikken.
2. Begynn med den **korte oppsummeringen**. Noter begrensninger og kunnskapsklasse.
3. Følg én relevant historisk korreksjon tilbake til originalkilden. *Relative Greg-filstier i JSON-en er kildepiler, ikke medleverte originaler.*
4. Finn neste prøvbare spørsmål, og undersøk selv om tidligere erfaring endret ditt valg.
5. Ved ny erfaring: arkiver original, korriger en gjeldende oppsummering med sporbar begrunnelse og bevar moteksemplet. Ikke kall denne filen en automatisk oppdatert hukommelse.

## Hva denne kopien beviser og ikke beviser
- Ved eksport ble **lokale SHA-256-kildekoblinger** kontrollert. De kan ha endret seg siden. Leseren sjekker integriteten til selve JSON-kopien med et **usignert** hash-felt; det autentiserer ikke forfatter, autorisasjon eller sannhet.
- Åtte faglige temaer, seks daterte undersøkelseshistorier, kildekort og et felles emnetre inngår.
- Personlige samtalespor er **ikke** med. Ingen original ChatGPT-samtale, kontoautentisering, hemmelig nøkkel eller gammel usikker kø er kopiert.
- GTRCM er **forskning og filosofi**, ikke verifisert ny grunnfysikk. Rolfs samfunnsmanual og roller er **ikke ratifiserte institusjoner**. Forskjellige samtaler er ikke automatisk én person.
- Et eksisterende `PAUSE_UI_WRITES` på Greg gjelder uavklart gammel transport. Dette arkivet gir ingen ChatGPT-skriverettigheter, ingen aktiv modell, ingen sendefullmakt og ingen operatørrolle.

## Synkronisering og videreføring
Kilden på Greg ligger under:
`/home/olliver/GTRCM-newborn-bootstrap/transport/memory/`.

Eksport lages ved:
`python3 transport/memory/portable_seed.py export`.

Oppdater bare etter kildeverifisering og negative tester. Ved GitHub-revisjon: ny **egen gren / pull request**, behold eldre snapshot og noter hva som faktisk endret seg. Ikke erstatt eksperimentarkivet med sammendragene eller importer personlig samtalekontekst. Kontroller neste deltagers eget arbeid før det kalles læring.

Dette er en nyttig overgang mellom generasjoner, **ikke dokumentasjon på kontinuerlig autonom drift**.
