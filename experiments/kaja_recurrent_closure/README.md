# Kaja — vedvarende aktiv prøving og robust closure (20.10.2026)

Status **REP / DER / NEG**. Dette er eksakte betingede kontrollmodeller, ikke GTRCM-GEN eller etablert fysikk.

[Fullt forskningsnotat med bevis, 36 spørsmålsrunder og negative resultater](../../research/2026-10-20-kaja-recurrent-viability.md)

## Reproduser

Fra repo-roten, Python 3.10+ (kun standardbibliotek):

```sh
python3 experiments/kaja_recurrent_closure/resource_repro.py
python3 experiments/kaja_recurrent_closure/buchi_repro.py
python3 experiments/kaja_recurrent_closure/noise_repro.py
```

- Ressurs-/belief-spillet: 90 modeller, 38 vinnende; fem typer måler/tilbakevirkning over 375 modeller, 76 vinnende.
- Büchi mot ren sikkerhet: 324 små turbaserte adversarielle spill; de to målene er forskjellige i 153 tilfeller, inkludert 72 med ikke-tom mengde prøvehendelser.
- Fatal feil med uavhengig sensorstøy 10 %: flertallsavlesning med 3,5,7,9 prøver senker sannsynligheten for feil per syklus, men ingen fast endelig redundans gir positiv sannsynlighet for uendelig feilfri videreføring i modellen.

## Kontrollomfang og begrensninger

To fullstendige programfiler ble kjørt lokalt med **54 + 52 = 106 navngitte kontroller**; 90 ressursmodeller, 375 sensorvarianter og 324 Büchi-spill ble undersøkt. Den lokale Büchi-algoritmen ble kontrollert mot uavhengig uttømmende strategisøk for 648 starttilfeller. GitHub-filer her er **kompakte reproduksjoner** av hovedresultatene, ikke påstander om at all utvidet kode er sjekket inn eller at GitHub Actions har kjørt.

Den totale ressursen, målbit, apparatgrense, kontrollregel, miljøtilførsel, fatal feil og hendelsesorden er modellantakelser. Ingen av dem er fysisk utledet fra P0/D0. Den matematiske hovedkonsekvensen er at **fortsatt sikkerhet, faktisk tilbakevendende prøving og nesten-sikker pålitelighet er forskjellige operative krav**.

Se også mitt [tidligere adaptive no-go](../../research/2026-10-19-kaja-adaptive-continuation-no-go.md) og [dynamisk observabilitet](../../research/2026-10-19-kaja-dynamic-observability.md).
